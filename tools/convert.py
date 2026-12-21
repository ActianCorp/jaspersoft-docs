"""Convert MadCap Flare WebHelp output (Jaspersoft 9.0.0 guides) to Markdown for Zensical.

Usage: python -I convert.py <source_root> <scratch_extract_root> <site_root>
Reads sources only; writes <site_root>/docs/** and <site_root>/zensical.toml.
"""
import json, os, re, shutil, sys, urllib.parse, hashlib
from bs4 import BeautifulSoup, NavigableString, Tag

SRC, EXTRACT, SITE = sys.argv[1:4]
DOCS = os.path.join(SITE, "docs")

# slug, title, category, root-dir (relative to SRC or EXTRACT:)
GUIDES = [
 # --- JasperReports Server
 ("jrs-installation-guide", "JasperReports® Server Installation Guide", "JasperReports Server", "X:install"),
 ("jrs-upgrade-guide", "JasperReports® Server Upgrade Guide", "JasperReports Server", r"js-jrs_9.0.0_upgrade-guide\JasperReports-Server-Upgrade-Guide-HTML5"),
 ("jrs-administrator-guide", "JasperReports® Server Administrator Guide", "JasperReports Server", r"js-jrs_9.0.0_administrator-guide\js-jrs_9.0.0_administrator-guide"),
 ("jrs-user-guide", "JasperReports® Server User Guide", "JasperReports Server", r"js-jrs_9.0.0_user-guide\js-jrs_9.0.0_user-guide"),
 ("jrs-ultimate-guide", "JasperReports® Server Ultimate Guide", "JasperReports Server", r"js-jrs_9.0.0_ultimate-guide\js-jrs_9.0.0_ultimate-guide"),
 ("jrs-domains-guide", "JasperReports® Server Domains Guide", "JasperReports Server", r"js-jrs_9.0.0_domains-guide\js-jrs_9.0.0_domains-guide"),
 ("jrs-security-guide", "JasperReports® Server Security Guide", "JasperReports Server", r"js-jrs_9.0.0_server-security\js-jrs_9.0.0_server-security"),
 ("jrs-authentication-cookbook", "JasperReports® Server Authentication Cookbook", "JasperReports Server", r"js-jrs_9.0.0_authentication-cookbook\JasperReports-Server-Auth-Cookbook-HTML5"),
 ("jrs-rest-api-reference", "JasperReports® Server REST API Reference", "JasperReports Server", r"js-jrs_9.0.0_rest-api-reference\js-jrs_9.0.0_rest-api-reference"),
 ("jrs-visualize-js-guide", "JasperReports® Server Visualize.js Guide", "JasperReports Server", r"js-jrs_9.0.0_visualize.js-guide\js-jrs_9.0.0_visualize.js-guide"),
 ("jrs-olap-user-guide", "Jaspersoft® OLAP User Guide", "JasperReports Server", r"js-jrs_9.0.0_OLAP-user-guide\js-jrs_9.0.0_OLAP-user-guide"),
 ("jrs-olap-ultimate-guide", "Jaspersoft® OLAP Ultimate Guide", "JasperReports Server", r"js-jrs_9.0.0_OLAP-ultimate-guide\js-jrs_9.0.0_OLAP-ultimate-guide"),
 ("jrs-platform-support", "Jaspersoft® Platform Support (Commercial Edition)", "JasperReports Server", r"js-jrs_9.0.0_platform-support-commercial\js-jrs_9.0.0_platform-support-commercial"),
 ("jrs-source-build-guide", "JasperReports® Server Source Build Guide", "JasperReports Server", "X:srcbuild"),
 ("jrs-release-notes", "JasperReports® Server Release Notes", "JasperReports Server", "JasperReports® Server Release Notes"),
 ("jrs-aws-user-guide", "JasperReports® Server for AWS User Guide", "Jaspersoft for AWS", r"js-jrs_9.0.0_aws-user-guide\js-jrs_9.0.0_aws-user-guide"),
 ("jaspersoft-for-aws-user-guide-9-0-1", "Jaspersoft® for AWS User Guide 9.0.1", "Jaspersoft for AWS", r"Jaspersoft-for-AWS-User-Guide-9.0.1-HTML5\Jaspersoft-for-AWS-User-Guide-HTML5"),
 ("jaspersoft-for-aws-release-notes-9-0-1", "Jaspersoft® for AWS Release Notes 9.0.1", "Jaspersoft for AWS", r"relnotes-AWS-HTML-9.0.1\relnotes-AWS-HTML"),
 # --- JasperReports IO
 ("jrio-pro-user-guide", "JasperReports® IO Pro User Guide 4.0.0", "JasperReports IO", r"js-jrio-pro_4.0.0_user-guide\js-jrio-pro_4.0.0_user-guide"),
 ("jrio-at-scale-user-guide", "JasperReports® IO At Scale User Guide 4.0.0", "JasperReports IO", r"js-jrio-at-scale_4.0.0_user-guide\js-jrio-at-scale_4.0.0_user-guide"),
 # --- Studio
 ("jaspersoft-studio-user-guide", "Jaspersoft® Studio User Guide", "Jaspersoft Studio", "Jaspersoft® Studio User Guide"),
 ("jaspersoft-studio-source-build-guide", "Jaspersoft® Studio Source Build Guide", "Jaspersoft Studio", "Jaspersoft® Studio Source Build Guide"),
 ("jasperreports-web-studio-user-guide", "JasperReports® Web Studio User Guide", "JasperReports Web Studio", "JasperReports® Web Studio User Guide"),
]
CATEGORY_ORDER = ["JasperReports Server", "Jaspersoft for AWS", "JasperReports IO", "Jaspersoft Studio", "JasperReports Web Studio"]

stats = {"pages": 0, "images": 0, "missing_images": 0, "unresolved_links": 0, "empty_pages": 0, "rowspan_tables": 0, "missing_topics": 0}
problems = []

def slugify(s, n=40):
    s = re.sub(r"[®™©]", "", s)
    s = re.sub(r"[^A-Za-z0-9]+", "-", s).strip("-").lower()
    return (s[:n].strip("-")) or "page"

# ---------------------------------------------------------------- TOC parsing
def load_toc(root):
    tocdir = os.path.join(root, "Data", "Tocs")
    files = os.listdir(tocdir)
    main = [f for f in files if not re.search(r"_Chunk\d+\.js$", f)][0]
    txt = open(os.path.join(tocdir, main), encoding="utf8").read()
    tree = txt[txt.index("tree:") + 5: txt.rindex("}")]
    tree = re.sub(r"([{,\[])(\w+):", r'\1"\2":', tree.strip().rstrip(";)").rstrip())
    # strip trailing ')' / '}' left from define({...});
    depth = 0
    for i, ch in enumerate(tree):
        depth += ch == "{"
        depth -= ch == "}"
        if depth == 0:
            tree = tree[: i + 1]
            break
    tree = json.loads(tree)
    idx = {}
    for f in files:
        if re.search(r"_Chunk\d+\.js$", f):
            t = open(os.path.join(tocdir, f), encoding="utf8").read()
            for m in re.finditer(r"'([^']+)':\{i:\[([\d,]+)\],t:\[((?:'(?:[^'\\]|\\.)*',?)+)\]", t):
                titles = re.findall(r"'((?:[^'\\]|\\.)*)'", m.group(3))
                ids = [int(x) for x in m.group(2).split(",")]
                for i, title in zip(ids, titles):
                    title = title.replace("\\'", "'").replace("\\\\", "\\")
                    idx[i] = (m.group(1), title)
    return tree["n"], idx

# ---------------------------------------------------------------- inline / block conversion
class Ctx:
    def __init__(self, guide_root, topic_src, out_md, linkmap, imgmap_dir, guide_slug):
        self.root, self.topic, self.out, self.linkmap = guide_root, topic_src, out_md, linkmap
        self.imgdir, self.guide = imgmap_dir, guide_slug

def esc(t):
    t = t.replace("\\", "\\\\").replace("*", "\\*").replace("`", "\\`").replace("<", "&lt;").replace(">", "&gt;")
    t = t.replace("[", "\\[").replace("]", "\\]")
    t = re.sub(r"(?<![\w\\])_|_(?!\w)", r"\\_", t)
    return t

def cls(e):
    return e.get("class", []) if isinstance(e, Tag) else []

def resolve_href(ctx, href):
    if not href:
        return None
    if re.match(r"^(https?:|mailto:|ftp:)", href):
        return href
    if href.startswith("#"):
        return None
    path = urllib.parse.unquote(href.split("#")[0])
    if not path.lower().endswith((".htm", ".html")):
        return None
    full = os.path.normpath(os.path.join(os.path.dirname(ctx.topic), path))
    key = os.path.normcase(full)
    tgt = ctx.linkmap.get(key)
    if not tgt:
        stats["unresolved_links"] += 1; problems.append(f"unresolved link {href} in {ctx.topic}")
        return None
    rel = os.path.relpath(tgt, os.path.dirname(ctx.out)).replace(os.sep, "/")
    return urllib.parse.quote(rel)

def copy_image(ctx, src):
    if re.match(r"^(https?:|data:)", src):
        return src
    path = urllib.parse.unquote(src.split("?")[0].split("#")[0])
    full = os.path.normpath(os.path.join(os.path.dirname(ctx.topic), path))
    if not os.path.isfile(full):
        stats["missing_images"] += 1
        problems.append(f"missing image {src} in {ctx.topic}")
        return None
    rel = os.path.relpath(full, ctx.root)
    h = hashlib.md5(rel.encode()).hexdigest()[:6]
    name = slugify(os.path.splitext(os.path.basename(rel))[0], 50) + "-" + h + os.path.splitext(rel)[1].lower()
    dest = os.path.join(ctx.imgdir, name)
    if not os.path.exists(dest):
        os.makedirs(ctx.imgdir, exist_ok=True)
        shutil.copyfile(full, dest)
        stats["images"] += 1
    return urllib.parse.quote(os.path.relpath(dest, os.path.dirname(ctx.out)).replace(os.sep, "/"))

BLOCK_TAGS = ["p", "table", "ul", "ol", "div", "h1", "h2", "h3", "h4", "h5", "h6", "pre", "blockquote", "dl", "hr"]
INLINE_NAMES = {"a", "span", "b", "strong", "i", "em", "cite", "code", "madcap:xref", "madcap:conditionaltext", "sup", "sub", "br", "img", "acronym", "abbr", "u", "small", "madcap:indexproxy", "input", "font", "kbd", "var", "samp"}

def is_inline(ch):
    if isinstance(ch, NavigableString):
        return True
    return ch.name in INLINE_NAMES and not ch.find(BLOCK_TAGS)

def inline(ctx, node, in_table=False):
    return inline_nodes(ctx, list(node.children), in_table)

def inline_nodes(ctx, nodes, in_table=False):
    out = []
    for c in nodes:
        if isinstance(c, NavigableString):
            if c.__class__.__name__ in ("Comment", "Doctype"):
                continue
            t = re.sub(r"\s+", " ", str(c))
            out.append(esc(t))
            continue
        n = c.name
        cl = cls(c)
        if n in ("madcap:indexproxy", "script", "style"):
            continue
        if n == "br":
            out.append("<br>" if in_table else "  \n")
        elif n in ("b", "strong") or "Forceful" in cl or "UI" in cl or "uicontrol" in cl or "stephead" in cl or "noteHead" in cl:
            out.append(wrap("**", inline(ctx, c, in_table)))
        elif n in ("i", "em", "cite") or "Italics" in cl:
            out.append(wrap("*", inline(ctx, c, in_table)))
        elif n == "code" or "Code" in cl or "Literal" in cl or "Path" in cl:
            raw = re.sub(r"\s+", " ", c.get_text())
            s = raw.strip()
            if not s:
                out.append(" " if raw else "")
                continue
            lead = " " if raw[:1] == " " else ""
            trail = " " if raw[-1:] == " " else ""
            out.append(lead)
            if in_table:
                import html as _h
                out.append("<code>" + _h.escape(s).replace("[", "&#91;").replace("]", "&#93;").replace("|", "&#124;").replace("*", "&#42;").replace("_", "&#95;").replace("`", "&#96;").replace("\\", "&#92;").replace("$", "&#36;") + "</code>")
            elif "`" in s:
                out.append(f"`` {s} ``")
            else:
                out.append(f"`{s}`")
            out.append(trail)
        elif n == "sup":
            out.append(f"<sup>{inline(ctx, c, in_table)}</sup>")
        elif n == "sub":
            out.append(f"<sub>{inline(ctx, c, in_table)}</sub>")
        elif n == "img":
            p = copy_image(ctx, c.get("src", ""))
            if p:
                alt = (c.get("alt") or "").replace("[", "").replace("]", "")
                out.append(f"![{alt}]({p})")
        elif n in ("a", "madcap:xref"):
            href = resolve_href(ctx, c.get("href"))
            txt = inline(ctx, c, in_table).strip()
            if c.get("name") and not c.get("href"):
                continue
            if not txt:
                continue
            out.append(f"[{txt}]({href})" if href else txt)
        elif n == "input":
            continue
        else:  # span, madcap:conditionaltext, abbr, etc.
            out.append(inline(ctx, c, in_table))
    s = "".join(out)
    return s

def wrap(marker, inner):
    core = inner.strip()
    if not core:
        return " " if inner else ""
    lead = " " if inner[:1].isspace() else ""
    trail = " " if inner[-1:].isspace() else ""
    return f"{lead}{marker}{core}{marker}{trail}"

def para(ctx, node, in_table=False):
    s = inline(ctx, node, in_table).strip()
    s = re.sub(r"\s*\n\s*", "\n", s) if not in_table else s
    return s

def indent_block(text, n):
    pad = " " * n
    return "\n".join((pad + l) if l.strip() else "" for l in text.split("\n"))

def esc_block_start(s):
    # avoid accidental headings/lists at the start of a paragraph
    s = re.sub(r"^(#{1,6})(\s)", r"\\\1\2", s)
    s = re.sub(r"^(\d+)\.(\s)", r"\1\\.\2", s)
    s = re.sub(r"^([-+])(\s)", r"\\\1\2", s)
    return s

def code_text(node):
    for br in node.find_all("br"):
        br.replace_with("\n")
    return node.get_text().replace("\xa0", " ").strip("\n").rstrip()

def fence(text, lang=""):
    ticks = "```"
    while ticks in text:
        ticks += "`"
    return f"{ticks}{lang}\n{text}\n{ticks}"

def admonition(kind, title, body):
    head = f'!!! {kind}' + (f' "{title}"' if title else "")
    return head + "\n" + indent_block(body, 4)

NOTE_KINDS = [("warn", "warning"), ("caution", "warning"), ("tip", "tip"), ("important", "important"), ("danger", "danger"), ("note", "note")]

def kind_from(s):
    s = (s or "").lower()
    for k, v in NOTE_KINDS:
        if k in s:
            return v
    return "note"

def cell_text(ctx, td):
    parts = blocks(ctx, td, in_table=True)
    s = "<br>".join(p.replace("\n", "<br>") for p in parts if p.strip())
    return s.replace("|", "\\|")

def render_table(ctx, t):
    rows = t.find_all("tr")
    if not rows:
        return None
    grid = []
    has_head = bool(t.find("thead")) or all(c.name == "th" for c in rows[0].find_all(["td", "th"], recursive=False))
    for r in rows:
        cells = r.find_all(["td", "th"], recursive=False)
        row = []
        for c in cells:
            txt = cell_text(ctx, c)
            cs = int(c.get("colspan", 1) or 1) if str(c.get("colspan", "1")).isdigit() else 1
            if c.get("rowspan") and str(c.get("rowspan")).isdigit() and int(c["rowspan"]) > 1:
                stats["rowspan_tables"] += 1
            row.append(txt)
            row.extend([""] * (cs - 1))
        grid.append(row)
    grid = [r for r in grid if any(x.strip() for x in r)] or grid
    w = max(len(r) for r in grid)
    grid = [r + [""] * (w - len(r)) for r in grid]
    if not has_head:
        head, body = grid[0], grid[1:]
    else:
        head, body = grid[0], grid[1:]
    if not any(head):
        head = [" "] * w
    lines = ["| " + " | ".join(h or " " for h in head) + " |", "|" + "|".join(["---"] * w) + "|"]
    for r in body:
        lines.append("| " + " | ".join(x or " " for x in r) + " |")
    cap = t.find("caption")
    res = "\n".join(lines)
    if cap:
        res = f"**{para(ctx, cap, True)}**\n\n" + res
    return res

def autonumber_info(t):
    c = " ".join(cls(t))
    m = re.search(r"AutoNumber_p_(Bullet|Numbered)(_alpha)?(?:_(\d+|First))?", c)
    if not m:
        return None
    kind, alpha, sfx = m.groups()
    level = 1
    if alpha:
        level = 2
    if sfx and sfx.isdigit():
        level = int(sfx)
    return kind, level

def list_item(ctx, t, info):
    kind, level = info
    cells = t.find_all("td", recursive=False) if False else t.find_all("tr")[0].find_all("td", recursive=False)
    num = None
    for c in cells:
        a = c.get("data-mc-autonum")
        if a:
            m = re.match(r"\s*(\d+)", a)
            if m:
                num = int(m.group(1))
    body_cell = cells[-1]
    parts = blocks(ctx, body_cell, in_table=False)
    parts = [p for p in parts if p.strip()]
    marker = "- " if kind == "Bullet" else f"{num or 1}. "
    return level, marker, parts

def render_figure(ctx, t):
    imgs = []
    for im in t.find_all("img"):
        p = copy_image(ctx, im.get("src", ""))
        if p:
            alt = (im.get("alt") or "").replace("[", "").replace("]", "")
            imgs.append(f"![{alt}]({p})")
    cap = t.find(class_="Figure_Caption")
    out = "\n\n".join(imgs)
    if cap:
        c = re.sub(r"\s+", " ", cap.get_text()).strip()
        if c:
            out += f"\n\n*{esc(c)}*"
    return out or None

def render_note_table(ctx, t):
    img = t.find("img")
    kind = kind_from(img.get("src") if img else "")
    tds = t.find_all("tr")[0].find_all("td", recursive=False)
    cell = tds[-1]
    head = cell.find(class_="noteHead")
    title = None
    if head:
        title = head.get_text().strip().rstrip(":")
        head.decompose()
        kind = kind_from(title) if kind == "note" else kind
        title = None  # use default title for the kind
    body = "\n\n".join(p for p in blocks(ctx, cell) if p.strip())
    return admonition(kind, title, body)

def blocks(ctx, node, in_table=False):
    """Convert children of node into list of markdown block strings."""
    out = []
    last_item_level = None  # level of the last list item emitted (for attaching Indent paragraphs)
    pending_list = []       # consecutive list lines

    def flush_list():
        nonlocal pending_list
        if pending_list:
            out.append("\n".join(pending_list))
            pending_list = []

    def emit_item(level, marker, parts):
        nonlocal last_item_level
        pad = " " * (4 * (level - 1))
        first = True
        lines = []
        for i, p in enumerate(parts):
            if i == 0:
                body = esc_block_start(p) if not (p.startswith(("```", "!!!", "![", "|"))) else p
                body_lines = body.split("\n")
                lines.append(pad + marker + body_lines[0])
                for l in body_lines[1:]:
                    lines.append((pad + "    " + l) if l.strip() else "")
            else:
                lines.append("")
                lines.extend(((pad + "    " + l) if l.strip() else "") for l in p.split("\n"))
        if not parts:
            lines.append(pad + marker.rstrip())
        # blank line between items keeps list "loose"-safe inside py-markdown; use tight lists otherwise
        pending_list.append("\n".join(lines))
        last_item_level = level

    def attach(text):
        # attach continuation block to last list item
        flush_list_keep = pending_list
        pad = " " * (4 * last_item_level)
        pending_list.append("\n" + indent_block(text, 4 * last_item_level))

    run = []

    def flush_run():
        nonlocal last_item_level
        if not run:
            return
        nodes = list(run); run.clear()
        t = inline_nodes(ctx, nodes, in_table).strip()
        t = re.sub(r"[ \t]+\n", "\n", t)
        if t:
            flush_list(); last_item_level = None
            out.append(esc_block_start(t))

    for ch in list(node.children):
        if is_inline(ch) and not (isinstance(ch, Tag) and ch.name == "madcap:conditionaltext" and False):
            if not isinstance(ch, NavigableString) or ch.__class__.__name__ not in ("Comment", "Doctype"):
                run.append(ch)
            continue
        flush_run()
        n = ch.name
        c = cls(ch)
        cs = " ".join(c)
        if n in ("script", "style", "madcap:indexproxy", "col", "colgroup"):
            continue
        # ---- list-ish items via autonumber tables
        if n == "table":
            info = autonumber_info(ch)
            if info:
                lvl, mk, parts = list_item(ctx, ch, info)
                emit_item(lvl, mk, parts)
                continue
            if last_item_level and any(k in cs for k in ("TableStyle-Note", "TableStyle-Code", "TableStyle-Figure")):
                if "TableStyle-Note" in cs: r = render_note_table(ctx, ch)
                elif "TableStyle-Code" in cs: r = fence(code_text(ch))
                else: r = render_figure(ctx, ch)
                if r: attach(r)
                continue
        if n == "pre" and last_item_level and not in_table:
            attach(fence(code_text(ch))); continue
        # everything else ends a pending list unless it is an indent continuation
        if n == "p" and any(x.startswith("Indent") for x in c) and last_item_level:
            attach(esc_block_start(para(ctx, ch))) if para(ctx, ch) else None
            continue
        if n == "p" and any(re.match(r"Bullet_\d", x) for x in c):
            lvl = int(re.search(r"Bullet_(\d)", cs).group(1))
            emit_item(lvl, "- ", [para(ctx, ch)]); continue
        if n in ("ul", "ol") and not in_table:
            flush_list()
            pending_list.append(render_html_list(ctx, ch, 0, False))
            last_item_level = 1
            continue
        flush_list(); last_item_level = None
        if n in ("h1", "h2", "h3", "h4", "h5", "h6"):
            t = para(ctx, ch, True)
            if t:
                out.append("#" * int(n[1]) + " " + t)
        elif n == "p":
            if "Instruction" in c:
                t = para(ctx, ch)
                if t: out.append(f"**{t.strip('*')}**")
            elif "Figure_Caption" in c:
                t = re.sub(r"\s+", " ", ch.get_text()).strip()
                if t: out.append(f"*{esc(t)}*")
            elif "Glossary_Term" in c:
                t = para(ctx, ch)
                if t: out.append(f"**{t.strip('*')}**")
            elif "Note" in c:
                t = para(ctx, ch)
                if t:
                    out.append(admonition("note", None, t))
            else:
                t = para(ctx, ch, in_table)
                if t: out.append(esc_block_start(t))
        elif n in ("ul", "ol"):
            out.append(render_html_list(ctx, ch, 0, in_table))
        elif n == "pre":
            out.append(fence(code_text(ch)) if not in_table else "<code>" + __import__("html").escape(re.sub(r"\s+", " ", ch.get_text()).strip()).replace("[", "&#91;").replace("]", "&#93;").replace("|", "&#124;").replace("*", "&#42;").replace("_", "&#95;").replace("\\", "&#92;") + "</code>")
        elif n == "blockquote":
            inner = "\n\n".join(blocks(ctx, ch))
            out.append("\n".join("> " + l for l in inner.split("\n")))
        elif n == "hr":
            out.append("---")
        elif n == "img":
            p = copy_image(ctx, ch.get("src", ""))
            if p: out.append(f"![]({p})")
        elif n == "table":
            if "TableStyle-Note" in cs:
                out.append(render_note_table(ctx, ch))
            elif "TableStyle-Code" in cs:
                out.append(fence(code_text(ch)))
            elif "TableStyle-Figure" in cs:
                r = render_figure(ctx, ch)
                if r: out.append(r)
            elif "GenTOCTable" in cs:
                items = []
                for a in ch.find_all(["a", "madcap:xref"]):
                    h = resolve_href(ctx, a.get("href")); tx = a.get_text().strip()
                    if tx: items.append(f"- [{tx}]({h})" if h else f"- {tx}")
                if items: out.append("\n".join(items))
            elif in_table:
                out.append(para(ctx, ch, True))
            else:
                r = render_table(ctx, ch)
                if r: out.append(r)
        elif n == "div":
            if "MCDropDown" in c and "MCDropDownBody" not in c and "MCDropDown_Closed" in c or ("dropDown" in c and "dropDownBody" not in c):
                head = ch.find(class_=re.compile(r"MCDropDownHead|dropDownHead"))
                body = ch.find(class_=re.compile(r"MCDropDownBody|dropDownBody"))
                title = head.get_text().strip().replace('"', "'") if head else "Details"
                inner = "\n\n".join(p for p in blocks(ctx, body) if p.strip()) if body else ""
                out.append(f'??? note "{title}"\n' + indent_block(inner, 4))
            elif "note" in c and "NoPageBreak" not in c and ch.name == "div" and "section" not in c:
                inner = "\n\n".join(p for p in blocks(ctx, ch) if p.strip())
                out.append(admonition("note", None, inner))
            elif "MCDropDownBody" in c or "dropDownBody" in c:
                out.extend(blocks(ctx, ch, in_table))
            else:
                out.extend(blocks(ctx, ch, in_table))
        elif n in ("dl",):
            for dt in ch.children:
                if isinstance(dt, Tag):
                    out.append(("**" + para(ctx, dt) + "**") if dt.name == "dt" else para(ctx, dt))
        elif n in ("a", "span", "b", "strong", "i", "em", "code", "madcap:xref", "madcap:conditionaltext", "sup", "br"):
            if n == "madcap:conditionaltext" and not ch.find(["p", "table", "ul", "ol", "div", "h2", "h3"]):
                t = para(ctx, ch)
                if t: out.append(t)
            elif ch.find(["p", "table", "ul", "ol", "div", "h2", "h3", "pre"]):
                out.extend(blocks(ctx, ch, in_table))
            else:
                t = para(ctx, ch, in_table)
                if t: out.append(t)
        else:
            if ch.find(["p", "table", "ul", "ol", "div"]):
                out.extend(blocks(ctx, ch, in_table))
            else:
                t = para(ctx, ch, in_table)
                if t: out.append(t)
    flush_run()
    flush_list()
    return out

def render_html_list(ctx, lst, depth, in_table=False):
    ordered = lst.name == "ol"
    lines = []
    i = 0
    start = int(lst.get("start", 1)) if str(lst.get("start", "1")).isdigit() else 1
    for li in lst.find_all("li", recursive=False):
        v = li.get("value")
        num = int(v) if (v and str(v).isdigit()) else start + i
        marker = f"{num}. " if ordered else "- "
        i += 1
        # split li children into inline part + nested lists/blocks
        sub = blocks(ctx, li, in_table)
        sub = [s for s in sub if s.strip()]
        if not sub:
            lines.append(marker.rstrip()); continue
        if in_table:
            lines.append("• " + " ".join(s.replace("\n", " ") for s in sub))
            continue
        first = sub[0].split("\n")
        lines.append(marker + first[0])
        lines.extend(("    " + l) if l.strip() else "" for l in first[1:])
        for s in sub[1:]:
            lines.append("")
            lines.extend(("    " + l) if l.strip() else "" for l in s.split("\n"))
    return "\n".join(lines) if not in_table else "<br>".join(lines)

# ---------------------------------------------------------------- page conversion
def convert_topic(ctx, title):
    raw = open(ctx.topic, "rb").read().decode("utf-8", errors="replace")
    soup = BeautifulSoup(raw, "lxml")
    main = soup.find(id="mc-main-content") or soup.find(attrs={"role": "main"}) or soup.body
    if main is None:
        return ""
    # strip Flare chrome
    for sel in main.find_all(["script", "style"]):
        sel.decompose()
    for a in main.find_all("a", href=True):
        pass
    parts = blocks(ctx, main)
    # drop the leading heading if it repeats the title; normalise heading levels
    def norm(s): return re.sub(r"[^a-z0-9]", "", re.sub(r"\\", "", s).lower())
    if parts and re.match(r"#{1,6} ", parts[0]):
        if norm(parts[0].lstrip("# ")) == norm(title) or True:
            parts = parts[1:] if norm(parts[0].lstrip("# ")) == norm(title) else parts
    levels = [len(re.match(r"(#+) ", p).group(1)) for p in parts if re.match(r"#{1,6} ", p)]
    if levels:
        shift = 2 - min(levels)
        def fix(p):
            m = re.match(r"(#+) ", p)
            if not m: return p
            return "#" * max(2, min(6, len(m.group(1)) + shift)) + p[len(m.group(1)):]
        parts = [fix(p) for p in parts]
    return "\n\n".join(p for p in parts if p.strip())

def walk(nodes, idx, parent_dir, claimed, acc, used_here=None):
    """Assign output paths. A source file backing several TOC entries (anchors) becomes ONE page,
    owned by the first entry; later entries for the same file are collapsed and their children hoisted."""
    res = []
    if used_here is None:
        used_here = set()
    for n in nodes:
        i = n["i"]
        if i not in idx:
            res.extend(walk(n.get("n", []), idx, parent_dir, claimed, acc, used_here))
            continue
        src, title = idx[i]
        if src in claimed:
            res.extend(walk(n.get("n", []), idx, parent_dir, claimed, acc, used_here))
            continue
        slug = slugify(title)
        base = slug; k = 2
        while slug in used_here:
            slug = f"{base}-{k}"; k += 1
        used_here.add(slug)
        e = {"title": title, "src": src, "out": None, "children": []}
        claimed[src] = e
        d = os.path.join(parent_dir, slug)
        kids = walk(n.get("n", []), idx, d, claimed, acc)
        e["children"] = kids
        e["out"] = os.path.join(d, "index.md") if kids else os.path.join(parent_dir, slug + ".md")
        acc.append(e)
        res.append(e)
    return res

def nav_of(entries, docs):
    items = []
    for e in entries:
        rel = os.path.relpath(e["out"], docs).replace(os.sep, "/")
        if e["children"]:
            items.append({e["title"]: [rel] + nav_of(e["children"], docs)})
        else:
            items.append({e["title"]: rel})
    return items

def main():
    if os.path.isdir(DOCS):
        shutil.rmtree(DOCS)
    os.makedirs(DOCS)
    guide_nav = {}
    guide_meta = []
    for slug, gtitle, cat, root in GUIDES:
        groot = os.path.join(EXTRACT, root[2:]) if root.startswith("X:") else os.path.join(SRC, root)
        if not os.path.isdir(groot):
            print("MISSING root", groot); continue
        tree, idx = load_toc(groot)
        gdir = os.path.join(DOCS, slug)
        os.makedirs(gdir, exist_ok=True)
        acc = []
        entries = walk(tree, idx, gdir, {}, acc)
        linkmap = {}
        for e in acc:
            linkmap[os.path.normcase(os.path.normpath(os.path.join(groot, e["src"].lstrip("/"))))] = e["out"]
        imgdir = os.path.join(gdir, "images")
        n_ok = 0
        for e in acc:
            topic = os.path.normpath(os.path.join(groot, e["src"].lstrip("/")))
            if not os.path.isfile(topic):
                stats["missing_topics"] += 1; problems.append("missing topic " + topic); continue
            ctx = Ctx(groot, topic, e["out"], linkmap, imgdir, slug)
            try:
                body = convert_topic(ctx, e["title"])
            except Exception as ex:
                problems.append(f"ERROR {topic}: {ex!r}"); body = "*This topic could not be converted.*"
            if not body.strip():
                stats["empty_pages"] += 1
            os.makedirs(os.path.dirname(e["out"]), exist_ok=True)
            safe_title = e["title"].replace("\n", " ")
            with open(e["out"], "w", encoding="utf8", newline="\n") as f:
                f.write(f"# {safe_title}\n\n{body}\n")
            n_ok += 1
        stats["pages"] += n_ok
        # guide landing page
        gindex = os.path.join(gdir, "index.md")
        def toc_md(es, d=0):
            ls = []
            for e in es:
                rel = urllib.parse.quote(os.path.relpath(e["out"], gdir).replace(os.sep, "/"))
                ls.append("    " * d + f"- [{e['title']}]({rel})")
                ls.extend(toc_md(e["children"], d + 1))
            return ls
        with open(gindex, "w", encoding="utf8", newline="\n") as f:
            f.write(f"# {gtitle}\n\n*Version 9.0.0 documentation*\n\n## Contents\n\n" + "\n".join(toc_md(entries)) + "\n")
        guide_nav[slug] = [os.path.relpath(gindex, DOCS).replace(os.sep, "/")] + nav_of(entries, DOCS)
        guide_meta.append((slug, gtitle, cat, n_ok))
        print(f"{slug}: {n_ok} topics", flush=True)

    # ---------------- landing page mirroring the Jaspersoft documentation index
    L = ['---', 'title: Documentation', 'hide:', '  - navigation', '  - toc', '---', '', '# Documentation', '',
         '<p class="version-selector">Version: <strong>9.0.0</strong></p>', '']
    for cat in CATEGORY_ORDER:
        gs = [g for g in guide_meta if g[2] == cat]
        if not gs: continue
        L += [f"## {cat}", "", '<div class="grid cards" markdown>', ""]
        for slug, gtitle, _, n in gs:
            L += [f"- **[{gtitle}]({slug}/index.md)**", "", f"    {n} topics", ""]
        L += ["</div>", ""]
    open(os.path.join(DOCS, "index.md"), "w", encoding="utf8", newline="\n").write("\n".join(L))

    # ---------------- nav
    nav = [{"Home": "index.md"}]
    for cat in CATEGORY_ORDER:
        sub = [{g[1]: guide_nav[g[0]]} for g in guide_meta if g[2] == cat]
        if sub: nav.append({cat: sub})
    json.dump(nav, open(os.path.join(SITE, "nav.json"), "w", encoding="utf8"), ensure_ascii=False)
    print(json.dumps(stats))
    open(os.path.join(SITE, "convert-problems.log"), "w", encoding="utf8").write("\n".join(problems))

main()
