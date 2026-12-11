# Triad Crawl Space Help

Static site for triadcrawlspacehelp.com, deployed to Cloudflare Workers on every push to `main`.

- `public/` — the live site (what Cloudflare serves)
- `build.py`, `pages.py`, `diagrams.py` — regenerate `public/` (`python3 build.py`). Edit CONFIG in build.py for phone number/domain.
- `public/img/*.jpg` — photos, uploaded by hand; the build keeps them.
