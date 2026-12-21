import json,sys
site=sys.argv[1]
nav=json.load(open(site+"/nav.json",encoding="utf8"))
def t(o):
    if isinstance(o,str): return json.dumps(o,ensure_ascii=False)
    if isinstance(o,list): return "["+", ".join(t(x) for x in o)+"]"
    return "{ "+", ".join(f"{json.dumps(k,ensure_ascii=False)} = {t(v)}" for k,v in o.items())+" }"
cfg='''[project]
site_name = "Jaspersoft Documentation"
site_description = "JasperReports Server, JasperReports IO and Jaspersoft Studio documentation, version 9.0.0"
docs_dir = "docs"
site_dir = "site"
use_directory_urls = true
site_url = "https://actiancorp.github.io/jaspersoft-docs/9.0/"
extra_css = ["stylesheets/extra.css"]
nav = ''' + t(nav) + '''

[project.theme]
custom_dir = "overrides"
language = "en"
features = [
    "content.code.copy",
    "navigation.indexes",
    "navigation.instant",
    "navigation.path",
    "navigation.tabs",
    "navigation.top",
    "search.highlight",
]

[[project.theme.palette]]
scheme = "default"
toggle.icon = "lucide/sun"
toggle.name = "Switch to dark mode"

[[project.theme.palette]]
scheme = "slate"
toggle.icon = "lucide/moon"
toggle.name = "Switch to light mode"

[project.markdown_extensions.admonition]
[project.markdown_extensions.attr_list]
[project.markdown_extensions.md_in_html]
[project.markdown_extensions.tables]
[project.markdown_extensions.toc]
permalink = true
[project.markdown_extensions.pymdownx.details]
[project.markdown_extensions.pymdownx.superfences]
[project.markdown_extensions.pymdownx.highlight]
pygments_lang_class = true

# ----------------------------------------------------------------------------
# Version selector (overrides/partials/header.html). Identical list on every
# version branch; `product_version` marks the one this build documents.
# Versions are published side by side by .github/workflows/deploy.yml:
# latest at the site root, older sets under /<version>/.
# ----------------------------------------------------------------------------
[project.extra]
product_version = "9.0.0"
generator = false

[[project.extra.doc_versions]]
version = "10.1.0"
alias = "latest"
url = "https://actiancorp.github.io/jaspersoft-docs/"

[[project.extra.doc_versions]]
version = "10.0.0"
url = "https://actiancorp.github.io/jaspersoft-docs/10.0/"

[[project.extra.doc_versions]]
version = "9.0.0"
url = "https://actiancorp.github.io/jaspersoft-docs/9.0/"

'''
open(site+"/zensical.toml","w",encoding="utf8",newline="\n").write(cfg)
