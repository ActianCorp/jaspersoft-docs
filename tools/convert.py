#!/usr/bin/env python3
"""Convert MadCap Flare WebHelp output (Jaspersoft 10.0.0 guides) to Markdown for Zensical.

Usage:  python -I tools/convert.py <source_root> <site_dir>

* Reads each guide's Flare TOC (Data/Tocs/*.js) to build the navigation.
* Converts every TOC topic (plus any topic that a converted topic links to) to Markdown.
* Copies referenced images/assets, rewrites links, writes docs/ and zensical.toml.
* Never modifies <source_root>. Re-runnable: docs/ and zensical.toml are regenerated.
"""
import json
import os
import posixpath
import re
import shutil
import sys
import collections
from urllib.parse import unquote

from bs4 import BeautifulSoup, NavigableString, Tag

SRC = os.path.abspath(sys.argv[1])
SITE = os.path.abspath(sys.argv[2])
DOCS = os.path.join(SITE, "docs")

# (category, [(source folder, display title)]) -- order mirrors the documentation landing page layout.
CATALOG = [
    ("JasperReports® Server", [
        ("JasperReports® Server Installation v10.0.0", "JasperReports® Server Installation Guide"),
        ("JasperReports® Server Upgrade Guide v10.0.0", "JasperReports® Server Upgrade Guide"),
        ("JasperReports® Server Administrator Guide v10.0.0", "JasperReports® Server Administrator Guide"),
        ("JasperReports® Server User Guide v10.0.0", "JasperReports® Server User Guide"),
        ("JasperReports® Server Security Guide v10.0.0", "JasperReports® Server Security Guide"),
        ("JasperReports® Server Authentication Cookbook v10.0.0", "JasperReports® Server Authentication Cookbook"),
        ("JasperReports® Server Domains Guide v10.0.0", "JasperReports® Server Domains Guide"),
        ("JasperReports® Server OLAP User Guide v10.0.0", "JasperReports® Server OLAP User Guide"),
        ("JasperReports® Server OLAP Ultimate Guide v10.0.0", "JasperReports® Server OLAP Ultimate Guide"),
        ("JasperReports® Server Ultimate Guide v10.0.0", "JasperReports® Server Ultimate Guide"),
        ("JasperReports® Server Visualize.js Guide v10.0.0", "JasperReports® Server Visualize.js Guide"),
        ("JasperReports® Server REST API Reference v10.0.0", "JasperReports® Server REST API Reference"),
        ("JasperReports® Server Platform Support Guide v10.0.0_13Nov", "JasperReports® Server Platform Support Guide"),
        ("JasperReports® Server Source Build Guide v10.0.0", "JasperReports® Server Source Build Guide"),
        ("JasperReports® Server Telemetry Data Collection Program v10.0.0", "JasperReports® Server Telemetry Data Collection Program"),
    ]),
    ("Jaspersoft® Studio", [
        # The _13Nov2025 folder is the newer revision of the same guide (6 topics differ); the older copy is skipped.
        ("Jaspersoft® Studio User Guide v10.0.0_13Nov2025", "Jaspersoft® Studio User Guide"),
        ("Jaspersoft® Studio Source Build Guide v10.0.0", "Jaspersoft® Studio Source Build Guide"),
    ]),
    ("JasperReports® IO", [
        ("JasperReports® IO Professional Edition User Guide v10.0.0", "JasperReports® IO Professional Edition User Guide"),
        ("JasperReports® IO At-Scale User Guide v10.0.0", "JasperReports® IO At-Scale User Guide"),
    ]),
    ("JasperReports® Web Studio", [
        ("JasperReports® Web Studio User Guide v10.0.0", "JasperReports® Web Studio User Guide"),
    ]),
    ("Jaspersoft for AWS (9.x)", [
        ("Jaspersoft-for-AWS-User-Guide-9.0.1-HTML5", "Jaspersoft for AWS User Guide (9.0.1)"),
        ("js-jrs_9.0.0_aws-user-guide", "Jaspersoft for AWS User Guide (9.0.0)"),
        ("relnotes-AWS-HTML-9.0.1", "Jaspersoft for AWS Release Notes (9.0.1)"),
    ]),
]

SKIP_DIRS = {"_globalpages"}
INFRA_DIRS = {"Skins", "Data", "Resources", "MicroContent"}  # Flare runtime dirs (only matter when content root == guide root)  # Flare-generated TOC/index/title pages, not real content


def slug(s, maxlen=70):
    s = s.replace("®", "").lower()
    s = re.sub(r"[^a-z0-9._-]+", "-", s).strip("-._")
    return (s or "x")[:maxlen]


def nk(p):  # normalised key for a filesystem path
    return os.path.normcase(os.path.normpath(p))


def read(p):
    with open(p, encoding="utf-8", errors="replace") as f:
        return f.read()


# --------------------------------------------------------------------------------------
# Flare TOC parsing (JS object literal -> python)
# --------------------------------------------------------------------------------------
def js_to_py(text):
    m = re.search(r"define\((.*)\)\s*;?\s*$", text, re.S)
    s = m.group(1)
    out, i, n = [], 0, len(s)
    while i < n:
        c = s[i]
        if c == "'":
            j, buf = i + 1, []
            while s[j] != "'":
                if s[j] == "\\":
                    buf.append(s[j:j + 2]); j += 2
                else:
                    buf.append(s[j]); j += 1
            raw = "".join(buf)
            raw = re.sub(r"\\(['\"\\/])", r"\1", raw)
            out.append(json.dumps(raw))
            i = j + 1
        elif c.isalpha() or c == "_":
            j = i
            while j < n and (s[j].isalnum() or s[j] == "_"):
                j += 1
            ident = s[i:j]
            out.append('"%s"' % ident if j < n and s[j] == ":" else ident)
            i = j
        else:
            out.append(c); i += 1
    return json.loads("".join(out))


class Guide:
    def __init__(self, category, folder, title):
        self.category, self.folder, self.title = category, folder, title
        self.slug = slug(title)
        top = os.path.join(SRC, folder)
        self.root = None
        for dp, dn, fn in os.walk(top):
            if dp[len(top):].count(os.sep) > 2:
                dn[:] = []
                continue
            if "Default.htm" in fn and ("Content" in dn or "Data" in dn):
                self.root = dp
                break
        if not self.root:
            raise SystemExit("No Flare root in " + top)
        self.content = os.path.join(self.root, "Content")
        if not os.path.isdir(self.content):  # some guides were built without a Content folder
            self.content = self.root
        self.toc_tree, self.entries = self.load_toc()
        self.pages = {}  # nk(src abs) -> md path (abs)
        self.nav_files = []  # ordered topic source paths from TOC

    def load_toc(self):
        d = os.path.join(self.root, "Data", "Tocs")
        main = [f for f in os.listdir(d) if not re.search(r"_Chunk\d+\.js$", f)][0]
        meta = js_to_py(read(os.path.join(d, main)))
        entries = {}
        for c in range(meta["numchunks"]):
            chunk = js_to_py(read(os.path.join(d, "%s%d.js" % (meta["prefix"], c))))
            for fpath, v in chunk.items():
                for idx, t, b in zip(v["i"], v["t"], v["b"]):
                    entries[idx] = (fpath, t, b)
        return meta["tree"]["n"], entries

    def md_path(self, src_abs):
        rel = os.path.relpath(src_abs, self.content)
        parts = [slug(p) for p in rel.replace("\\", "/").split("/")]
        stem, _ = os.path.splitext(parts[-1])
        parts[-1] = stem
        return os.path.join(DOCS, self.slug, *parts) + ".md"


GUIDES = []
for cat, items in CATALOG:
    for folder, title in items:
        GUIDES.append(Guide(cat, folder, title))

# Path-collision guard
_seen = {}
for g in GUIDES:
    for dp, dn, fn in os.walk(g.content):
        dn[:] = [d for d in dn if d not in SKIP_DIRS and not (g.content == g.root and d in INFRA_DIRS)]
        for f in fn:
            if f.lower().endswith((".htm", ".html")):
                p = g.md_path(os.path.join(dp, f))
                if p in _seen and _seen[p] != nk(os.path.join(dp, f)):
                    # disambiguate .htm/.html twin names by keeping extension in the slug
                    pass
                _seen[p] = nk(os.path.join(dp, f))


def guide_for(path):
    k = nk(path)
    for g in GUIDES:
        if k.startswith(nk(g.root) + os.sep):
            return g
    return None


# --------------------------------------------------------------------------------------
# Pre-scan: which (page, #anchor) pairs are link targets anywhere?
# --------------------------------------------------------------------------------------
REFERENCED = set()
HREF_RE = re.compile(r'href\s*=\s*"([^"#][^"]*)#([^"]+)"|href\s*=\s*"#([^"]+)"', re.I)
for g in GUIDES:
    for dp, dn, fn in os.walk(g.content):
        dn[:] = [d for d in dn if not (g.content == g.root and d in INFRA_DIRS)]
        for f in fn:
            if not f.lower().endswith((".htm", ".html")):
                continue
            p = os.path.join(dp, f)
            for m in HREF_RE.finditer(read(p)):
                if m.group(3):
                    REFERENCED.add((nk(p), unquote(m.group(3))))
                else:
                    tgt = nk(os.path.join(dp, unquote(m.group(1))))
                    REFERENCED.add((tgt, unquote(m.group(2))))

# --------------------------------------------------------------------------------------
# HTML -> Markdown
# --------------------------------------------------------------------------------------
BLOCK_TAGS = {"p", "div", "ul", "ol", "table", "pre", "h1", "h2", "h3", "h4", "h5", "h6", "blockquote", "hr", "dl", "li",
              "figure", "section", "article", "caption", "thead", "tbody", "tfoot", "tr", "td", "th"}
BOLD_CLS = {"UI", "uicontrol", "Forceful", "Strong", "Bold", "Emphasis_Bold", "Menu", "Button", "ButtonText", "Label", "GUI_Label"}
ITAL_CLS = {"Italics", "Italic", "Emphasis", "Variable", "cite", "Citation"}
CODE_CLS = {"Code", "Literal", "Path", "Command", "Cmd", "Filename", "FileName", "Code_Inline", "Keyword", "SQL", "Parameter",
            "Directory", "Environment_Variable", "Property", "Value", "Syntax", "Monospace", "Fixed"}
NOTE_KIND = {"note": "note", "tip": "tip", "warning": "warning", "caution": "warning", "important": "important",
             "danger": "danger", "notewarning": "warning", "noteimportant": "important", "notecaution": "warning",
             "noterestriction": "warning", "notetip": "tip", "notenote": "note", "attention": "warning", "recommendation": "tip", "best-practice": "tip"}

ESC_START = re.compile(r"^(\s*)([#>+\-]|\d+[.)])(\s|$)")
UNKNOWN = collections.Counter()
STATS = collections.Counter()
UNRESOLVED = []
ASSETS = {}  # nk(src) -> dest abs


def esc(s):
    s = s.replace("\xa0", " ").replace("​", "")
    s = re.sub(r"\s+", " ", s)
    s = s.replace("\\", "\\\\").replace("*", "\\*").replace("`", "\\`").replace("&", "&amp;").replace("<", "&lt;")
    s = re.sub(r"(?<![A-Za-z0-9])_|_(?![A-Za-z0-9])", r"\\_", s)
    s = s.replace("[", "\\[").replace("]", "\\]")
    s = re.sub(r"\{(?=[:#.])", r"\\{", s)
    return s


def indent(text, n=4):
    pad = " " * n
    return "\n".join((pad + l) if l.strip() else "" for l in text.split("\n"))


class Converter:
    def __init__(self, guide, src_abs, md_abs):
        self.g, self.src, self.md = guide, src_abs, md_abs
        self.key = nk(src_abs)
        self.in_cell = 0
        self.shift = 0  # heading-level shift so the topic's top heading becomes H1

    # ---------- links & assets ----------
    def rel(self, target_abs):
        return posixpath.relpath(target_abs.replace("\\", "/"), posixpath.dirname(self.md.replace("\\", "/")))

    def resolve_href(self, href):
        href = href.strip()
        if not href or href.lower().startswith("javascript:"):
            return None
        if re.match(r"^[a-z][a-z0-9+.-]*:", href, re.I):
            return href
        if href.startswith("#"):
            return href
        path, _, frag = href.partition("#")
        if frag.lower() == "top":  # Flare "top of page" convention; page tops need no anchor
            frag = ""
        tgt = os.path.normpath(os.path.join(os.path.dirname(self.src), unquote(path)))
        g = guide_for(tgt)
        if path.lower().endswith((".htm", ".html")):
            if os.path.basename(tgt).lower().startswith("default") or not g or not os.path.isfile(tgt):
                UNRESOLVED.append((self.src, href)); return None
            if SKIP_DIRS & set(os.path.relpath(tgt, g.content).replace("\\", "/").split("/")):
                UNRESOLVED.append((self.src, href)); return None
            md = g.md_path(tgt)
            QUEUE.append((g, tgt))
            return self.rel(md) + ("#" + frag if frag else "")
        if g and os.path.isfile(tgt):
            return self.rel(self.asset(g, tgt)) + ("#" + frag if frag else "")
        UNRESOLVED.append((self.src, href))
        return None

    def asset(self, g, src_abs):
        k = nk(src_abs)
        if k not in ASSETS:
            rel = os.path.relpath(src_abs, g.root).replace("\\", "/")
            parts = [slug(p, 80) if i < len(rel.split("/")) - 1 else p for i, p in enumerate(rel.split("/"))]
            name = re.sub(r"[^A-Za-z0-9._-]+", "-", parts[-1])
            ASSETS[k] = os.path.join(DOCS, g.slug, "assets", *parts[:-1], name)
            os.makedirs(os.path.dirname(ASSETS[k]), exist_ok=True)
            shutil.copyfile(src_abs, ASSETS[k])
            STATS["assets"] += 1
        return ASSETS[k]

    def anchor(self, el):
        out = ""
        ids = [el.get("id")] if el.get("id") and el.get("id") != "mc-main-content" else []
        if el.name == "a" and el.get("name"):
            ids.append(el["name"])
        for i in ids:
            if (self.key, i) in REFERENCED:
                out += '<a id="%s"></a>' % i
        return out

    # ---------- inline ----------
    def wrap(self, mark, inner):
        if not inner.strip():
            return inner
        lead = inner[: len(inner) - len(inner.lstrip())]
        trail = inner[len(inner.rstrip()):]
        return "%s%s%s%s%s" % (lead, mark, inner.strip(), mark, trail)

    def inline(self, node, caption=False):
        if isinstance(node, NavigableString):
            if node.__class__.__name__ in ("Comment", "Doctype", "ProcessingInstruction", "Declaration"):
                return ""
            return esc(str(node))
        if not isinstance(node, Tag):
            return ""
        n = node.name
        cls = set(node.get("class", []))
        kids = lambda: "".join(self.inline(c, caption) for c in node.children)
        if n in ("script", "style", "madcap:indexproxy", "head"):
            return ""
        if n == "br":
            return "<br>" if self.in_cell else "  \n"
        if n == "img":
            return self.img(node)
        if n in ("b", "strong") or cls & BOLD_CLS:
            return self.wrap("**", kids())
        if n in ("i", "em", "cite") or cls & ITAL_CLS:
            return self.wrap("*", kids())
        if n in ("code", "tt", "kbd", "samp") or cls & CODE_CLS:
            t = re.sub(r"\s+", " ", node.get_text()).strip()
            if not t:
                return ""
            fence = "``" if "`" in t else "`"
            sp = " " if t.startswith("`") or t.endswith("`") else ""
            return "%s%s%s%s%s" % (fence, sp, t, sp, fence)
        if n in ("sup", "sub"):
            return "<%s>%s</%s>" % (n, kids(), n)
        if n == "span" and "autonumber" in cls:
            return kids() if caption else ""
        if n == "a":
            return self.link(node, caption)
        if n == "madcap:xref":
            return kids()
        if n == "q":
            return "\u201c" + kids() + "\u201d"
        if n in BLOCK_TAGS:  # block nested in inline context: flatten
            return " " + kids() + " "
        if n not in ("span", "madcap:conditionaltext", "madcap:snippettext", "madcap:snippetblock", "font", "u", "small", "big",
                     "abbr", "bdo", "madcap:variable", "mark", "s", "strike", "del", "ins", "label", "wbr"):
            UNKNOWN[("inline", n)] += 1
        return kids()

    def img(self, node):
        src = node.get("src", "")
        if not src or src.startswith("data:") or "transparent.gif" in src:
            return ""
        tgt = os.path.normpath(os.path.join(os.path.dirname(self.src), unquote(src)))
        g = guide_for(tgt)
        if not g or not os.path.isfile(tgt):
            UNRESOLVED.append((self.src, src)); return ""
        alt = esc(node.get("alt", "") or "")
        return "![%s](%s)" % (alt, self.rel(self.asset(g, tgt)))

    def link(self, node, caption):
        inner = "".join(self.inline(c, caption) for c in node.children)
        anc = self.anchor(node)
        href = node.get("href")
        if href is None:
            return anc + inner
        tgt = self.resolve_href(href)
        if not tgt or not inner.strip():
            return anc + inner
        lead = inner[: len(inner) - len(inner.lstrip())]
        trail = inner[len(inner.rstrip()):]
        return "%s%s[%s](%s)%s" % (anc, lead, inner.strip(), tgt.replace(" ", "%20"), trail)

    # ---------- blocks ----------
    def blocks(self, node):
        """Return list of (kind, text); kind in {'p','li','x'}."""
        out, run = [], []

        def flush():
            t = "".join(run).strip()
            run.clear()
            if t:
                out.append(("p", self.para(t)))

        for c in node.children:
            if isinstance(c, NavigableString):
                run.append(self.inline(c))
            elif isinstance(c, Tag) and (c.name in BLOCK_TAGS or c.name.startswith("madcap:") and c.name in ("madcap:dropdown",)):
                flush()
                out.extend(self.block(c))
            else:
                run.append(self.inline(c))
        flush()
        return out

    def para(self, t):
        t = re.sub(r"^\s*(?:<br>|\s)+", "", t)
        if ESC_START.match(t):
            t = ESC_START.sub(lambda m: m.group(1) + "\\" + m.group(2) + m.group(3), t, count=1)
        return t

    def join(self, blks):
        res, prev = [], None
        for kind, text in blks:
            if not text.strip():
                continue
            if res:
                res.append("\n" if (kind == "li" and prev == "li") else "\n\n")
            res.append(text)
            prev = kind
        return "".join(res)

    def block(self, el):
        n, cls = el.name, set(el.get("class", []))
        anc = self.anchor(el)
        if n in ("script", "style") or "nocontent" in cls and n != "table":
            return []
        if re.match(r"h[1-6]$", n):
            t = "".join(self.inline(c) for c in el.children).strip()
            t = re.sub(r"(\*\*|\*)", "", t) if t else t
            t = re.sub(r"\s+", " ", t)
            if not re.sub(r"<a id=\"[^\"]*\"></a>", "", t).strip():
                return [("x", anc + t)] if (anc + t).strip() else []
            if self.in_cell:
                return [("p", "**%s**" % t)]
            return [("x", "#" * max(1, min(6, int(n[1]) - self.shift)) + " " + anc + t)]
        if n == "p":
            t = "".join(self.inline(c) for c in el.children).strip()
            if not t:
                return [("x", anc)] if anc else []
            if "Instruction" in cls:
                return [("p", "**%s**" % self.para(t).strip("*"))]
            return [("p", self.para(anc + t))]
        if n in ("ul", "ol"):
            return [("x", self.lst(el))] if self.in_cell == 0 else [("p", self.lst_inline(el))]
        if n == "pre":
            return self.pre(el)
        if n == "table":
            return self.table(el)
        if n == "blockquote":
            inner = self.join(self.blocks(el))
            return [("x", "\n".join("> " + l for l in inner.split("\n")))] if inner else []
        if n == "hr":
            return [("x", "---")]
        if n == "dl":
            return self.deflist(el)
        if n == "div":
            return self.div(el, cls, anc)
        if n in ("li", "caption", "thead", "tbody", "tfoot", "tr", "td", "th", "section", "article", "figure"):
            return self.blocks(el)
        return self.blocks(el)

    def lst_inline(self, el):
        items = []
        for li in el.find_all("li", recursive=False):
            t = self.join(self.blocks(li)).replace("\n\n", "<br>").replace("\n", " ")
            items.append("• " + t)
        return "<br>".join(items)

    def lst(self, el):
        ordered = el.name == "ol"
        items = []
        for li in el.find_all("li", recursive=False):
            blks = self.blocks(li)
            if not blks:
                continue
            items.append(blks)
        if not items:
            return ""
        loose = any(len([b for b in it if b[0] != "x" or not b[1].lstrip().startswith(("-", "1."))]) > 1 and
                    any(b[0] == "p" for b in it[1:]) for it in items)
        lines = []
        for num, it in enumerate(items, 1):
            start = None
            if ordered:
                li_el = el.find_all("li", recursive=False)[num - 1] if len(el.find_all("li", recursive=False)) >= num else None
                start = num
            marker = ("%d. " % num) if ordered else "- "
            body = self.join(it)
            first, _, rest = body.partition("\n")
            txt = marker + first + ("\n" + indent(rest) if rest else "")
            lines.append(txt)
        return ("\n\n" if loose else "\n").join(lines)

    def pre(self, el):
        t = el.get_text().replace("\xa0", " ").strip("\n")
        if not t.strip():
            return []
        if self.in_cell:
            ent = {"&": "&amp;", "<": "&lt;", ">": "&gt;", "[": "&#91;", "]": "&#93;", "{": "&#123;", "}": "&#125;", "*": "&#42;",
                   "_": "&#95;", "\\": "&#92;", "|": "&#124;", "`": "&#96;", ":": "&#58;", "!": "&#33;", "(": "&#40;", ")": "&#41;"}
            lines = []
            for x in t.split("\n"):
                x = "".join(ent.get(ch, ch) for ch in x.rstrip())
                x = re.sub(r"^ +", lambda m: "&nbsp;" * len(m.group(0)), x)
                lines.append(x)
            return [("p", "<code>%s</code>" % "<br>".join(lines))]
        fence = "````" if "```" in t else "```"
        return [("x", "%s\n%s\n%s" % (fence, t, fence))]

    def deflist(self, el):
        out = []
        for c in el.children:
            if isinstance(c, Tag) and c.name == "dt":
                out.append(("x", self.inline_children(c)))
            elif isinstance(c, Tag) and c.name == "dd":
                body = self.join(self.blocks(c))
                first, _, rest = body.partition("\n")
                out.append(("x", ":   " + first + ("\n" + indent(rest) if rest else "")))
        return [("x", "\n".join(t for _, t in out))] if out else []

    def inline_children(self, el):
        return re.sub(r"\s+", " ", "".join(self.inline(c) for c in el.children)).strip()

    def div(self, el, cls, anc):
        if "MCDropDown" in cls or "dropDown" in cls:
            head = el.find(class_="MCDropDownHead")
            title = re.sub(r"[\"\n]+", " ", head.get_text(" ", strip=True)) if head else "Details"
            body_el = el.find(class_="MCDropDownBody")
            body = self.join(self.blocks(body_el)) if body_el else ""
            return [("x", '???+ note "%s"\n\n%s' % (title or "Details", indent(body)))] if body else []
        if "MCExpanding" in cls or "MCTextPopup" in cls:
            return self.blocks(el)
        kind = next((NOTE_KIND[c.lower()] for c in cls if c.lower() in NOTE_KIND), None)
        if kind:
            head = el.find("span", class_="noteHead")
            title = (head.get_text(strip=True).rstrip(":") if head else kind.capitalize()) or kind.capitalize()
            body = self.join(self.blocks(el))
            body = re.sub(r"^\s*" + re.escape(title) + r"\s*:\s*", "", body) if False else body
            return [("x", '!!! %s "%s"\n\n%s' % (kind, title, indent(body)))] if body.strip() else []
        known = {"", "NoPageBreak", "mc-main-content", "page-content", "topic-frame", "PageBreak", "Keep", "clearfix",
                 "firstpage", "indent", "Indent"}
        if cls and not (cls & known):
            UNKNOWN[("div", " ".join(sorted(cls)))] += 1
        res = self.blocks(el)
        if anc and res:
            res[0] = (res[0][0], anc + res[0][1]) if res[0][0] != "x" or not res[0][1].startswith(("#", "```", "!!!", "???")) else res[0]
        return res

    # ---------- tables ----------
    def table(self, el):
        cls = set(el.get("class", []))
        cn = " ".join(cls)
        if "GenTOCTable1" in cn or any(c.startswith("GenTOC") for c in cls) or el.get("data-mc-generated-toc"):
            return []
        if any(c.startswith("AutoNumber") for c in cls):
            return self.listtable(el, cls)
        if "TableStyle-Figure" in cls or el.find("p", class_="Figure_Caption"):
            f = self.figure(el)
            if f is not None:
                return f
        return self.datatable(el)

    def listtable(self, el, cls):
        out = []
        for tr in el.find_all("tr"):
            tds = tr.find_all("td", recursive=False)
            if len(tds) < 3:
                out.extend(self.datatable(el)); return out
            marker = tds[1].get_text(strip=True)
            lvl = 1
            for c in cls:
                m = re.match(r"AutoNumber_p_\w+?_(\d+)$", c)
                if m:
                    lvl = int(m.group(1))
            self.in_cell += 0
            body = self.join(self.blocks(tds[2])).strip()
            if not body:
                continue
            m = re.match(r"^\(?([0-9]+|[a-zA-Z])[.)]?$", marker)
            mk = "%s. " % (m.group(1) if marker[:1].isdigit() else "1") if m and marker[:1].isdigit() else ("1. " if m else "- ")
            first, _, rest = body.partition("\n")
            txt = mk + first + ("\n" + indent(rest) if rest else "")
            out.append(("li", indent(txt, 4 * (lvl - 1)) if lvl > 1 else txt))
        return out

    def figure(self, el):
        imgs = [self.img(i) for i in el.find_all("img")]
        imgs = [i for i in imgs if i]
        cap = el.find(["caption"]) or el.find("p", class_="Figure_Caption")
        if not imgs and not cap:
            return None
        if not imgs:
            return None
        captxt = ""
        if cap:
            captxt = re.sub(r"\s+", " ", "".join(self.inline(c, True) for c in cap.children)).strip()
        body = "\n".join("  " + i for i in imgs)
        if captxt:
            return [("x", '<figure markdown="span">\n%s\n  <figcaption markdown="span">%s</figcaption>\n</figure>' % (body, captxt))]
        return [("x", "\n\n".join(imgs))]

    def cell(self, td):
        self.in_cell += 1
        try:
            blks = self.blocks(td)
            t = "<br>".join(x for _, x in blks if x.strip())
        finally:
            self.in_cell -= 1
        t = t.replace("\n", " ").replace("|", "\\|")
        return re.sub(r"(  | )+", " ", t).strip() or " "

    def datatable(self, el):
        cap_el = el.find("caption", recursive=False)
        cap = ""
        if cap_el:
            cap = re.sub(r"\s+", " ", "".join(self.inline(c, True) for c in cap_el.children)).strip()
        rows = []
        for sec in el.find_all(["thead", "tbody", "tfoot"], recursive=False) or [el]:
            for tr in sec.find_all("tr", recursive=False):
                rows.append((sec.name == "thead", tr, tr.find_all(["td", "th"], recursive=False)))
        rows = [r for r in rows if r[2]]
        if not rows:
            return []
        complex_ = any(int(c.get("rowspan", 1) or 1) > 1 or int(c.get("colspan", 1) or 1) > 1 for _, _, cs in rows for c in cs
                       if str(c.get("rowspan", "1")).isdigit() and str(c.get("colspan", "1")).isdigit())
        head_rows = [r for r in rows if r[0]]
        if len(head_rows) > 1:
            complex_ = True
        if not head_rows and all(c.name == "th" and re.search(r"Head", " ".join(c.get("class", []))) for c in rows[0][2]):
            head_rows, rows = [rows[0]], rows[1:]
        out = []
        if cap:
            out.append(("p", "**%s**" % cap.strip("*")))
        if complex_:
            out.append(("x", self.html_table(el)))
            return out
        ncol = max(len(r[2]) for r in rows + head_rows)
        hdr = [self.cell(c) for c in head_rows[0][2]] if head_rows else [" "] * ncol
        hdr += [" "] * (ncol - len(hdr))
        lines = ["| " + " | ".join(hdr) + " |", "|" + "|".join([" --- "] * ncol) + "|"]
        body_rows = [r for r in rows if r not in head_rows]
        for _, _, cs in body_rows:
            cells = [self.cell(c) for c in cs]
            cells += [" "] * (ncol - len(cells))
            lines.append("| " + " | ".join(cells) + " |")
        out.append(("x", "\n".join(lines)))
        return out

    def html_table(self, el):
        parts = ["<table markdown=\"1\">"]
        for tr in el.find_all("tr"):
            parts.append("<tr>")
            for c in tr.find_all(["td", "th"], recursive=False):
                attrs = "".join(' %s="%s"' % (a, c[a]) for a in ("rowspan", "colspan") if c.get(a) and str(c[a]).isdigit())
                tag = "th" if c.name == "th" else "td"
                parts.append('<%s%s markdown="span">%s</%s>' % (tag, attrs, self.cell(c).replace("\\|", "|"), tag))
            parts.append("</tr>")
        parts.append("</table>")
        return "\n".join(parts)


# --------------------------------------------------------------------------------------
# Driver
# --------------------------------------------------------------------------------------
QUEUE = []
DONE = set()
PAGE_TITLES = {}


def convert_page(g, src_abs):
    k = nk(src_abs)
    if k in DONE:
        return True
    DONE.add(k)
    html = read(src_abs)
    soup = BeautifulSoup(html, "lxml")
    main = soup.find(id="mc-main-content")
    if main is None:
        STATS["no_main_content"] += 1
        return False
    md = g.md_path(src_abs)
    c = Converter(g, src_abs, md)
    levels = [int(h.name[1]) for h in main.find_all(re.compile(r"^h[1-6]$"))]
    c.shift = (min(levels) - 1) if levels else 0
    blks = c.blocks(main)
    body = c.join(blks).strip() + "\n"
    title = (soup.title.get_text(strip=True) if soup.title else "") or os.path.splitext(os.path.basename(src_abs))[0]
    PAGE_TITLES[k] = title
    if not re.search(r"^# ", body, re.M):
        body = "# %s\n\n%s" % (esc(title), body)
    body = re.sub(r"\n{3,}", "\n\n", body)
    os.makedirs(os.path.dirname(md), exist_ok=True)
    with open(md, "w", encoding="utf-8", newline="\n") as f:
        f.write("---\ntitle: %s\n---\n\n%s" % (json.dumps(title, ensure_ascii=False), body))
    g.pages[k] = md
    STATS["pages"] += 1
    return True


def build_nav(g):
    used = set()

    def walk(nodes, parent_file):
        items = []
        for nd in nodes:
            fpath, title, anchor = g.entries[nd["i"]]
            abs_ = os.path.normpath(os.path.join(g.root, fpath.lstrip("/").replace("/", os.sep)))
            kids = nd.get("n", [])
            k = nk(abs_)
            same_file = (k == parent_file)
            ok = False
            if not same_file and k not in used and os.path.isfile(abs_):
                ok = convert_page(g, abs_)
            if ok:
                used.add(k)
                sub = walk(kids, k) if kids else []
                rel = os.path.relpath(g.pages[k], DOCS).replace("\\", "/")
                if sub:
                    items.append({title: [{"Overview": rel}] + sub})
                else:
                    items.append({title: rel})
            else:
                items.extend(walk(kids, parent_file if same_file else k))
        return items

    return walk(g.toc_tree, None)


def main():
    if os.path.isdir(DOCS):
        shutil.rmtree(DOCS)
    os.makedirs(DOCS)
    navs = {}
    for g in GUIDES:
        navs[g.slug] = build_nav(g)
        STATS["toc_pages:" + g.slug] = len(g.pages)
    # pages only reachable through links (not in TOC)
    while QUEUE:
        g, tgt = QUEUE.pop()
        convert_page(g, tgt)
    return navs


def first_page(items):
    for it in items:
        v = list(it.values())[0]
        return v if isinstance(v, str) else first_page(v)


def toml_nav(items, depth=0):
    parts = []
    for it in items:
        (t, v), = it.items()
        if isinstance(v, str):
            parts.append("{ %s = %s }" % (json.dumps(t, ensure_ascii=False), json.dumps(v)))
        else:
            parts.append("{ %s = %s }" % (json.dumps(t, ensure_ascii=False), toml_nav(v, depth + 1)))
    return "[" + ", ".join(parts) + "]"


def write_site(navs):
    # landing page
    L = ["---", "title: Documentation", "hide:", "  - navigation", "  - toc", "---", "",
         "# Jaspersoft® Documentation", "",
         "Version **10.0.0**", "",
         "Select a guide to get started. Use the search box at the top to search across all guides.", ""]
    for cat in [c for c, _ in CATALOG]:
        gs = [g for g in GUIDES if g.category == cat]
        L += ["## " + cat, "", '<div class="grid cards" markdown>', ""]
        for g in gs:
            fp = first_page(navs[g.slug])
            n = sum(1 for p in g.pages.values())
            L += ["-   **[%s](%s)**" % (g.title, fp), "", "    %d topics" % n, ""]
        L += ["</div>", ""]
    with open(os.path.join(DOCS, "index.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(L))
    # nav
    top = [{"Home": "index.md"}]
    groups = collections.OrderedDict()
    for g in GUIDES:
        groups.setdefault(g.category, []).append({g.title: navs[g.slug]})
    for cat, items in groups.items():
        top.append({cat: items})
    cfg = open(os.path.join(SITE, "tools", "zensical.base.toml"), encoding="utf-8").read()
    with open(os.path.join(SITE, "zensical.toml"), "w", encoding="utf-8", newline="\n") as f:
        f.write(cfg.rstrip() + "\n\nnav = " + toml_nav(top) + "\n" if False else
                cfg.replace("@@NAV@@", toml_nav(top)))
    os.makedirs(os.path.join(DOCS, "stylesheets"), exist_ok=True)
    shutil.copyfile(os.path.join(SITE, "tools", "extra.css"), os.path.join(DOCS, "stylesheets", "extra.css"))


if __name__ == "__main__":
    navs = main()
    write_site(navs)
    rep = ["Pages: %d, assets: %d, no-main-content skipped: %d" % (STATS["pages"], STATS["assets"], STATS["no_main_content"]),
           "Unresolved links/images: %d" % len(UNRESOLVED), "", "Unknown constructs:"]
    rep += ["  %s: %d" % (k, v) for k, v in UNKNOWN.most_common(40)]
    rep += ["", "Per guide (pages): "] + ["  %s: %d" % (g.title, len(g.pages)) for g in GUIDES]
    rep += ["", "Unresolved (first 60):"] + ["  %s -> %s" % (os.path.relpath(a, SRC), b) for a, b in UNRESOLVED[:60]]
    open(os.path.join(SITE, "tools", "convert-report.txt"), "w", encoding="utf-8").write("\n".join(rep))
    print("\n".join(rep[:12]))
