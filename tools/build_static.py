# Builds a standalone static copy of the KMAC Auto site from the Squarespace code blocks.
# usage: python3 -I build_static.py OUTDIR [preview]
import json, re, sys, os, shutil, html
SRC = "/mnt/project-files/kmac-website-service-pages"
LOGO = "/mnt/project-files/kmac-logo"
BASECSS = "/mnt/project-files/.task-notes/cmsg_017JaG451JkXqcXjPNs5PWsNYFRgfCc4D15mWRi9TSt3eW/sq-custom-css.css"
out = sys.argv[1]; mode = sys.argv[2] if len(sys.argv) > 2 else "live"
preview = True  # relative links everywhere; "live" adds the kmacauto.com CNAME, "gh" = github.io preview without it
DOMAIN = "https://kmacauto.com"
SQ = "https://static1.squarespace.com/static/6b2c3b401863b51d45717ba1/t/"
MAP = {  # Squarespace upload -> local file
 "upload-677ec252a1422b59.png": "kmac-wordmark.png",
 "upload-0205dd2034812d25.png": "kmac-logo-transparent.png",
 "upload-427f51611efcfcfc.jpg": "kmac-tile-alignment-accent.jpg",
 "upload-93c25b7019f5aa5d.jpg": "kmac-tile-diagnostics-accent.jpg",
 "upload-636d89adb55de66e.png": "kmac-close-wheel-base.png",
 "upload-07e20828a19d8f7c.png": "kmac-close-wheel-spin.png",
 "upload-94d945f06a7dbfa6.mp4": "kmac-tile-alignment-moving.mp4",
 "upload-ccb28371bf201a7f.mp4": "kmac-tile-diagnostics-moving.mp4",
 "kmac-service-icons-12-ring.png": "kmac-service-icons-12-ring.png",
 "kmac-service-icons-12-moving.gif": "kmac-service-icons-12-moving.gif",
 "kmac-hero-badges-10-accent.png": "kmac-hero-badges-10-accent.png",
 "kmac-hero-badges-10-moving.gif": "kmac-hero-badges-10-moving.gif",
}
if os.path.exists(out): shutil.rmtree(out)
os.makedirs(out + "/assets")
A = "assets/" if preview else "/assets/"
for f in list(MAP.values()) + ["kmac-favicon-256.png"]:
    shutil.copy(f"{LOGO}/{f}", f"{out}/assets/{f}")
shutil.copy("/mnt/project-files/kmac-google-profile/v3/cover-white-accent-1920x1080.jpg", f"{out}/assets/social-cover.jpg")

base = open(BASECSS).read()
# drop Squarespace-only rules (hiding its header/footer, section padding) and the full-bleed hack
base = re.sub(r'body:has\(\.kmac\)\{overflow-x:hidden\}', '', base)
base = re.sub(r'(body:has\(\.kmac\)[^{]*|section\.page-section:has\(\.kmac\)[^{]*|\.sqs-block:has\(\.kmac\)[^{]*)\{[^}]*\}', '', base)
base = base.replace("position:relative;left:50%;width:100vw;margin-left:-50vw;", "position:relative;width:100%;")
base = "html,body{margin:0;padding:0;background:#fff}body{overflow-x:hidden}img,video{max-width:100%}" + base
open(f"{out}/assets/base.css", "w").write(base)

def fix(s):
    s = re.sub(re.escape(SQ) + r'[0-9a-f]+/\d+/([\w.-]+)', lambda m: A + MAP[m.group(1)], s)
    assert "squarespace" not in s
    s = s.replace('<span class="lab">© 2026 KMAC Auto Inc.</span>', '<span class="lab">© 2026 KMAC Auto Inc. · Powered by THE ALL THINGS HIP PRODUCTION COMPANY</span>')
    if preview:
        s = re.sub(r'href="/([a-z0-9-]+)"', r'href="\1.html"', s)
        s = s.replace('href="/"', 'href="index.html"').replace('href="/#', 'href="index.html#')
    return s

pages = json.load(open(f"{SRC}/pages.json"))
HOME_DESC = ("Licensed DriveON safety inspection centre in Ottawa since 2008. Wheel alignment, complete vehicle "
             "diagnostics, batteries, new tires and rims, brakes and more. Written estimate and photos first. 613-746-5622.")
HOME_LD = json.dumps({"@context":"https://schema.org","@type":"AutoRepair","name":"KMAC Auto","legalName":"KMAC Auto Inc.",
  "url":DOMAIN+"/","telephone":"+1-613-746-5622","email":"info@kmacauto.com","foundingDate":"2008","areaServed":"Ottawa, ON",
  "image":DOMAIN+"/assets/social-cover.jpg","logo":DOMAIN+"/assets/kmac-logo-transparent.png",
  "address":{"@type":"PostalAddress","streetAddress":"1551 Michael Street, Unit 6","addressLocality":"Ottawa","addressRegion":"ON","postalCode":"K1B 3T4","addressCountry":"CA"},
  "openingHours":"Mo-Fr 09:00-18:00"}, ensure_ascii=False)

def doc(title, desc, path, body, extra=""):
    canon = DOMAIN + path
    E = html.escape
    return f"""<!doctype html>
<html lang="en-CA"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{canon}">
<meta property="og:type" content="website"><meta property="og:site_name" content="KMAC Auto"><meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{DOMAIN}/assets/social-cover.jpg">
<meta name="twitter:card" content="summary_large_image"><link rel="icon" type="image/png" href="{A}kmac-favicon-256.png"><link rel="apple-touch-icon" href="{A}kmac-favicon-256.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{A}base.css">{extra}
</head><body>
{body}
</body></html>
"""

home = fix(open(f"{SRC}/home-code-block-live28.html").read())
open(f"{out}/index.html","w").write(doc("KMAC Auto | DriveON Safety & Auto Repair in Ottawa", HOME_DESC, "/", home,
     f'<script type="application/ld+json">{HOME_LD}</script>'))
urls = ["/"]
for p in pages:
    body = fix(open(f"{SRC}/{p['slug']}.html").read())
    open(f"{out}/{p['slug']}.html","w").write(doc(p["seo"], p["desc"], "/"+p["slug"], body))
    urls.append("/"+p["slug"])

nf = ('<div class="kmac"><section class="sec pad" style="min-height:70vh"><p class="lab">Page not found</p>'
      '<h1>We couldn\'t find that page.</h1><p style="margin-top:24px"><a class="ul" href="/">Go to the KMAC Auto home page</a>'
      ' or call <a class="tel" href="tel:+16137465622">613-746-5622</a>.</p></section></div>')
open(f"{out}/404.html","w").write(doc("Page not found | KMAC Auto", "KMAC Auto, Ottawa.", "/404", fix(nf)))
if mode == "live":
    open(f"{out}/CNAME","w").write("kmacauto.com\n")
if mode in ("live", "gh"):
    open(f"{out}/robots.txt","w").write(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
    open(f"{out}/sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{DOMAIN}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    open(f"{out}/.nojekyll","w").write("")
print("built", out, len(urls), "pages")
