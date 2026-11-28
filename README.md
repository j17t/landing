# landing

The j17t.ca site. `site/` is served as-is by GitHub Pages through `.github/workflows/site.yml`; the repo and its Pages
settings are managed in `j17t/infra`.

`brand/` holds the logos, the square avatar and the script that generates them along with the site's icons:
`uv run --with resvg-py brand/build.py`.
