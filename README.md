# marla-stone

Static build of marlastone.co.uk. Pages are generated from the CMS exports in `data/` by `build.py`.

- `python3 build.py` builds every page; `python3 build.py <slug>` builds one material.
- `BASE=/marla-stone python3 build.py` builds the GitHub Pages preview (noindex).
- URLs have no trailing slash: `material/x.html` is served at `/material/x`.
