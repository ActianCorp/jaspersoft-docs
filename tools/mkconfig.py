"""Write <site>/zensical.toml from nav.json and tools/zensical.base.toml.

Usage: python3 mkconfig.py <site_root>
The base file carries everything shared with the main (10.1.0) branch; @@NAV@@
is replaced with the generated navigation.
"""
import json, os, sys
site = sys.argv[1]
nav = json.load(open(os.path.join(site, "nav.json"), encoding="utf8"))
base = open(os.path.join(site, "tools", "zensical.base.toml"), encoding="utf8").read()


def t(o):
    if isinstance(o, str):
        return json.dumps(o, ensure_ascii=False)
    if isinstance(o, list):
        return "[" + ", ".join(t(x) for x in o) + "]"
    return "{ " + ", ".join(f"{json.dumps(k, ensure_ascii=False)} = {t(v)}" for k, v in o.items()) + " }"


open(os.path.join(site, "zensical.toml"), "w", encoding="utf8", newline="\n").write(base.replace("@@NAV@@", t(nav)))
