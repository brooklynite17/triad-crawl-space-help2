# Builds the static site into ./dist. Edit CONFIG, then run: python3 build.py
import os, shutil, json, datetime

CONFIG = {
    "SITE_NAME": "Triad Crawl Space Help",
    "DOMAIN": "triadcrawlspacehelp.com",
    "PHONE_DISPLAY": "(000) 000-0000",         # replace with the tracking number from the call network
    "PHONE_TEL": "+10000000000",
}

HERE = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(HERE, "public")
TODAY = datetime.date.today().isoformat()

CSS = """
:root{--ink:#1d2a33;--muted:#5a6872;--bg:#f7f5f1;--card:#fff;--line:#e3ded5;--brand:#2f5d50;--brand-d:#234a3f;--accent:#c8692b;--accent-d:#a95620}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;font:17px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:var(--ink);background:var(--bg)}
a{color:var(--brand)}a:hover{color:var(--brand-d)}
.wrap{max-width:1040px;margin:0 auto;padding:0 20px}
header.site{background:var(--card);border-bottom:1px solid var(--line)}
header.site .wrap{display:flex;align-items:center;justify-content:space-between;gap:12px;padding-top:12px;padding-bottom:12px}
.logo{font-weight:800;font-size:19px;color:var(--ink);text-decoration:none;letter-spacing:-.2px}
.logo span{color:var(--brand)}
nav.main a{margin-left:18px;color:var(--muted);text-decoration:none;font-size:15px}
nav.main a:hover{color:var(--ink)}
.btn{display:inline-block;background:var(--accent);color:#fff!important;text-decoration:none;font-weight:700;padding:13px 22px;border-radius:8px;font-size:17px}
.btn:hover{background:var(--accent-d)}
.btn.small{padding:9px 14px;font-size:15px;white-space:nowrap}
.hero{background:linear-gradient(160deg,#2f5d50,#1f3f37);color:#fff;padding:56px 0 52px}
.hero h1{font-size:clamp(28px,4.6vw,44px);line-height:1.15;margin:0 0 14px;letter-spacing:-.5px}
.hero p.lead{font-size:19px;max-width:640px;color:#dfe9e5;margin:0 0 24px}
.hero .note{font-size:14px;color:#b9cdc6;margin-top:14px}
main{padding:8px 0 40px}
section{padding:34px 0}
h2{font-size:clamp(22px,3vw,30px);line-height:1.2;margin:0 0 14px;letter-spacing:-.3px}
h3{font-size:19px;margin:22px 0 6px}
.grid{display:grid;gap:16px;grid-template-columns:repeat(auto-fit,minmax(230px,1fr))}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:20px}
.card h3{margin-top:0}
.card a.more{font-weight:600;text-decoration:none}
.steps{counter-reset:s;list-style:none;padding:0;margin:0}
.steps li{counter-increment:s;position:relative;padding:0 0 18px 52px}
.steps li:before{content:counter(s);position:absolute;left:0;top:0;width:36px;height:36px;border-radius:50%;background:var(--brand);color:#fff;font-weight:700;display:flex;align-items:center;justify-content:center}
article{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:28px clamp(18px,4vw,40px);margin-top:28px}
article h1{font-size:clamp(26px,4vw,38px);line-height:1.2;margin:0 0 10px;letter-spacing:-.4px}
article .meta{color:var(--muted);font-size:14px;margin-bottom:18px}
article ul,article ol{padding-left:22px}
.quick{background:#fff7ef;border:1px solid #f1d3b8;border-left:5px solid var(--accent);border-radius:10px;padding:14px 18px;margin:6px 0 22px}.quick p{margin:0}.quick .qlabel{font-size:13px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:var(--accent-d);margin-bottom:4px}
.callout{background:#eef4f1;border-left:4px solid var(--brand);padding:16px 18px;border-radius:6px;margin:22px 0}
.cta{background:var(--card);border:2px solid var(--brand);border-radius:12px;padding:22px;text-align:center;margin:28px 0 6px}
.cta p{margin:0 0 12px}
details{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:14px 18px;margin-bottom:10px}
summary{font-weight:700;cursor:pointer}
figure.dia{margin:24px 0;background:#fbfaf7;border:1px solid var(--line);border-radius:12px;padding:10px 10px 4px}figure.dia img{width:100%;height:auto;display:block;border-radius:8px}figure.dia figcaption{font-size:15px;padding:10px 6px 0;color:var(--ink)}figure.dia ol{margin:6px 0 8px;padding-left:24px;columns:2 240px;column-gap:24px}figure.photo figcaption{font-size:14px;color:var(--muted);padding:8px 6px 6px}figure.dia li{margin:2px 0;break-inside:avoid}
.crumbs{font-size:14px;color:var(--muted);margin-top:22px}
.crumbs a{color:var(--muted)}
footer.site{background:#1d2a33;color:#c3ccd2;font-size:14px;padding:30px 0 90px}
footer.site a{color:#e7ecef}
footer.site .cols{display:grid;gap:20px;grid-template-columns:repeat(auto-fit,minmax(200px,1fr))}
footer.site h4{color:#fff;margin:0 0 8px;font-size:15px}
footer.site ul{list-style:none;padding:0;margin:0}footer.site li{margin:4px 0}
.disclose{border-top:1px solid #34444f;margin-top:22px;padding-top:16px;color:#9fb0ba}
.callbar{position:fixed;left:0;right:0;bottom:0;background:var(--accent);text-align:center;z-index:9;box-shadow:0 -2px 10px rgba(0,0,0,.15)}
.callbar a{display:block;color:#fff;font-weight:800;text-decoration:none;padding:15px;font-size:18px}
@media(min-width:760px){.callbar{display:none}footer.site{padding-bottom:30px}}
@media(max-width:759px){nav.main,header.site .btn.small{display:none}}
"""

def page(slug, title, desc, body, crumbs=None, faq=None):
    c = CONFIG
    url = f"https://{c['DOMAIN']}/" + ("" if slug == "index" else slug)
    ld = [{"@context": "https://schema.org", "@type": "WebPage", "name": title, "description": desc, "url": url}]
    if faq:
        ld.append({"@context": "https://schema.org", "@type": "FAQPage",
                   "mainEntity": [{"@type": "Question", "name": q,
                                   "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})
    crumb_html = ""
    if crumbs:
        crumb_html = '<div class="crumbs"><a href="/">Home</a> › ' + crumbs + "</div>"
    faq_html = ""
    if faq:
        faq_html = '<section><h2>Common questions</h2>' + "".join(
            f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq) + "</section>"
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<style>{CSS}</style>
<script type="application/ld+json">{json.dumps(ld)}</script>
</head>
<body>
<header class="site"><div class="wrap">
<a class="logo" href="/">{c['SITE_NAME'].replace('Crawl Space', '<span>Crawl Space</span>')}</a>
<nav class="main"><a href="/crawl-space-guides">Guides</a><a href="/areas-we-serve">Areas</a><a href="/how-it-works">How it works</a></nav>
<a class="btn small" href="tel:{c['PHONE_TEL']}">Call {c['PHONE_DISPLAY']}</a>
</div></header>
{body.replace('{{CTA}}', cta())}
<div class="wrap">{faq_html}{crumb_html}</div>
<footer class="site"><div class="wrap">
<div class="cols">
<div><h4>{c['SITE_NAME']}</h4><p>Plain-language help with crawl space and foundation problems across the Piedmont Triad, and a quick way to reach a local pro.</p></div>
<div><h4>Guides</h4><ul>
<li><a href="/crawl-space-failed-home-inspection">Failed home inspection</a></li>
<li><a href="/sagging-floors-crawl-space">Sagging or bouncy floors</a></li>
<li><a href="/crawl-space-moisture-and-mold">Moisture and mold</a></li>
<li><a href="/crawl-space-encapsulation-cost">Encapsulation cost</a></li></ul></div>
<div><h4>Areas</h4><ul>
<li><a href="/greensboro-nc-crawl-space-repair">Greensboro</a></li>
<li><a href="/high-point-nc-crawl-space-repair">High Point</a></li>
<li><a href="/burlington-nc-crawl-space-repair">Burlington</a></li>
<li><a href="/areas-we-serve">All areas</a></li></ul></div>
<div><h4>About</h4><ul><li><a href="/how-it-works">How it works</a></li><li><a href="/privacy">Privacy</a></li></ul></div>
</div>
<p class="disclose">{c['SITE_NAME']} is a free referral service, not a contractor. We don't perform repairs. When you call, you're connected with an independent, local crawl space or foundation company, which may pay us for the referral. Always confirm a contractor's license, insurance and written estimate before hiring.</p>
<p>© {datetime.date.today().year} {c['SITE_NAME']}</p>
</div></footer>
<div class="callbar"><a href="tel:{c['PHONE_TEL']}">📞 Call {c['PHONE_DISPLAY']} · Free</a></div>
</body>
</html>"""
    fn = "index.html" if slug == "index" else f"{slug}.html"
    with open(os.path.join(DIST, fn), "w") as f:
        f.write(html)
    return slug

def cta(text="Not sure what you're dealing with? Talk it through with a local crawl space pro."):
    c = CONFIG
    return f'<div class="cta"><p><strong>{text}</strong></p><a class="btn" href="tel:{c["PHONE_TEL"]}">Call {c["PHONE_DISPLAY"]}</a><p style="font-size:14px;color:#5a6872;margin:10px 0 0">Free to call. You\'ll be connected with an independent local company.</p></div>'

def article(h1, meta, inner):
    return f'<main><div class="wrap"><article><h1>{h1}</h1><p class="meta">{meta}</p>{inner}</article></div></main>'

if __name__ == "__main__":
    # keep public/img/*.jpg (photos); rebuild everything else
    os.makedirs(os.path.join(DIST, 'img'), exist_ok=True)
    for root, _, files in os.walk(DIST):
        for f in files:
            if not f.endswith('.jpg'):
                os.remove(os.path.join(root, f))
    import pages, diagrams
    diagrams.write_all(os.path.join(DIST, 'img'))
    slugs = pages.build(page, article, cta, CONFIG)
    # sitemap + robots
    d = CONFIG["DOMAIN"]
    urls = "".join(f"<url><loc>https://{d}/{'' if s=='index' else s}</loc><lastmod>{TODAY}</lastmod></url>" for s in slugs if s != "404")
    open(os.path.join(DIST, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
    open(os.path.join(DIST, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: https://{d}/sitemap.xml\n")
    print("built", len(slugs), "pages")
