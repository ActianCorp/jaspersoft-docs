# Jaspersoft 10.0.0 documentation

Branch `release/10.0` of the Jaspersoft documentation portal. Published with the other
versions at **https://actiancorp.github.io/jaspersoft-docs/10.0/** by
`.github/workflows/deploy.yml` (latest, 10.1.0, is on branch `main`; 9.0.0 on
`release/9.0`). A push to any of the three republishes the whole site, and the workflow
file must be identical on all three.

Look and feel — theme overrides, Actian logo, analytics, feedback widget,
stylesheet, landing-page layout — matches `main`, so all versions behave alike.

```bash
pip install -r requirements.txt
zensical serve      # preview at http://localhost:8000
zensical build      # render to site/ (git-ignored)
```

- `docs/` and `zensical.toml` are generated from the MadCap Flare HTML output by
  `python -I tools/convert.py <flare-source> .`; fix content by editing the
  converter or the page, then commit. `tools/convert-report.txt` is the last
  conversion report.
- `tools/zensical.base.toml` is the site configuration shared with `main`;
  `@@NAV@@` is replaced with the generated navigation.
