# Jaspersoft 9.0.0 documentation

Branch `release/9.0` of the Jaspersoft documentation portal. Published with the other
versions at **https://actiancorp.github.io/jaspersoft-docs/9.0/** by
`.github/workflows/deploy.yml` (latest, 10.1.0, is on branch `main`; 10.0.0 on
`release/10.0`). A push to any of the three republishes the whole site, and the workflow
file must be identical on all three.

Look and feel — theme overrides, Actian logo, analytics, feedback widget,
stylesheet, landing-page layout — matches `main`, so all versions behave alike.

```bash
pip install -r requirements.txt
zensical serve      # preview at http://localhost:8000
zensical build      # render to site/ (git-ignored)
```

- `docs/` is generated from the MadCap Flare HTML output by `tools/convert.py`;
  fix content by editing the converter or the page, then commit.
- `tools/zensical.base.toml` is the site configuration shared with `main`;
  `tools/mkconfig.py` fills in the navigation from `nav.json` to write
  `zensical.toml`. `nav.json` is a converter by-product and is not committed:
  rerun `tools/convert.py` first when regenerating.
