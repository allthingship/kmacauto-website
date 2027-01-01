# Builds a standalone static copy of the KMAC Auto site from the Squarespace code blocks.
# usage: python3 -I build_static.py OUTDIR [preview]
import json, re, sys, os, shutil, html
SRC = "/mnt/project-files/kmac-website-service-pages"  # home code block
SVC = os.environ.get("SVC", SRC)  # service pages + pages.json (built by svc/build.py)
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
for _f in (os.listdir(os.environ.get("FLEET_LOGOS_DIR", "/mnt/project-files/kmac-site-src/fleet-logos")) if os.path.isdir(os.environ.get("FLEET_LOGOS_DIR", "/mnt/project-files/kmac-site-src/fleet-logos")) else []):
    if _f.endswith(".png"): shutil.copy(os.path.join(os.environ.get("FLEET_LOGOS_DIR", "/mnt/project-files/kmac-site-src/fleet-logos"), _f), f"{out}/assets/{_f}")
SHARP = os.path.dirname(os.path.abspath(__file__)) + "/sharp"
for f in ("kmac-wordmark.svg",):
    shutil.copy(f"{SHARP}/{f}", f"{out}/assets/{f}")

base = open(BASECSS).read()
# drop Squarespace-only rules (hiding its header/footer, section padding) and the full-bleed hack
base = re.sub(r'body:has\(\.kmac\)\{overflow-x:hidden\}', '', base)
base = re.sub(r'(body:has\(\.kmac\)[^{]*|section\.page-section:has\(\.kmac\)[^{]*|\.sqs-block:has\(\.kmac\)[^{]*)\{[^}]*\}', '', base)
base = base.replace("position:relative;left:50%;width:100vw;margin-left:-50vw;", "position:relative;width:100%;")
base = "html,body{margin:0;padding:0;background:#fff}body{overflow-x:hidden}img,video{max-width:100%}" + base
open(f"{out}/assets/base.css", "w").write(base)  # EXTRA_CSS appended below

def fix(s):
    s = re.sub(re.escape(SQ) + r'[0-9a-f]+/\d+/([\w.-]+)', lambda m: A + MAP[m.group(1)], s)
    assert "squarespace" not in s
    # sharp logo: vector wordmark for header and footer; maker emblems shown at half their pixel width
    s = s.replace("kmac-wordmark.png", "kmac-wordmark.svg")
    s = re.sub(r'<img class="flogo" src="([^"]*)kmac-logo-transparent\.png" alt="KMAC Auto">',
               r'<img class="flogo" src="\1kmac-wordmark.svg" alt="KMAC Auto">', s)
    s = s.replace('<span class="lab">© 2026 KMAC Auto Inc.</span>', '<span class="lab">© 2026 KMAC Auto Inc. · Powered by THE ALL THINGS HIP PRODUCTION COMPANY</span>')
    if preview:
        s = re.sub(r'href="/([a-z0-9-]+)"', r'href="\1.html"', s)
        s = s.replace('href="/"', 'href="index.html"').replace('href="/#', 'href="index.html#')
    return s


# ---- Dec 31 additions: fleet maintenance, makes we service, battery/rustproofing wording ----
# Fleet client names shown on the site. Empty this list to drop the "Trusted by" block everywhere.
# Fleet client names for the "Trusted by" block, one per line, read from a file kept outside the repo.
_FN = os.environ.get("FLEET_NAMES_FILE", "/mnt/project-files/kmac-site-src/fleet-names.txt")
FLEET_NAMES = [l.strip() for l in open(_FN)] if os.path.exists(_FN) else []
FLEET_NAMES = [n for n in FLEET_NAMES if n]
MAKES = "Mercedes-Benz · BMW · Audi · Volkswagen · Lexus · Toyota · Ford · GM · Chrysler · Dodge · Nissan · Mazda"
EXTRA_CSS = """
.kmac .hspecs{display:flex;flex-wrap:wrap;margin-top:clamp(28px,3vw,44px);border-top:1px solid var(--gold);max-width:820px}
.kmac .hspecs div{flex:1 1 0;min-width:160px;padding:16px 22px 0 0}
.kmac .hspecs div+div{padding-left:22px;border-left:1px solid var(--line)}
.kmac .hero .hspecs .lab{display:block;margin:0 0 6px;font-size:10px;letter-spacing:.16em}
.kmac .hspecs b{display:block;font:400 clamp(16px,1.5vw,21px)/1.2 Archivo,Arial,sans-serif;text-transform:uppercase;letter-spacing:.01em;color:#111}
.kmac .hmakes{margin-top:28px}
@media(min-width:861px){.kmac .hero .txt{grid-template-columns:minmax(0,1fr) minmax(0,400px)!important;padding-bottom:clamp(36px,4vw,64px)!important;align-items:start!important;gap:clamp(32px,4vw,72px)!important}}
@media(max-width:600px){.kmac .hspecs{display:block}.kmac .hspecs div,.kmac .hspecs div+div{padding:12px 0;border-left:0}.kmac .hspecs div+div{border-top:1px solid var(--line)}}
.kmac .flogo{max-width:760px}
.kmac .fmakes{display:block;width:100%;max-width:603px;height:auto;margin:18px 0 0}
.kmac .makes{margin:22px 0 0;padding:18px 0 0;border-top:1px solid var(--line);font:400 14px/1.7 "Inter Tight",Arial,sans-serif;letter-spacing:.06em;color:var(--ink)}
.kmac .makes .lab{display:block;margin-bottom:6px}
.kmac .trusted{margin-top:clamp(40px,5vw,64px);padding-top:24px;border-top:1px solid rgba(184,145,63,.6)}
.kmac .trusted ul{list-style:none;margin:14px 0 0;padding:0;display:flex;flex-wrap:wrap;gap:10px 12px}
.kmac .trusted li{padding:10px 18px;border:1px solid rgba(184,145,63,.55);border-radius:999px;font:500 13px/1.2 "Inter Tight",Arial,sans-serif;letter-spacing:.08em;text-transform:uppercase}
.kmac .dark .trusted li{color:#fff}
.kmac .trusted ul{align-items:center}
.kmac .trusted li.tlogo{padding:0 10px;display:flex;align-items:center;border:0;background:none}
.kmac .trusted li.tlogo img{display:block;height:20px;width:auto;max-width:120px;opacity:.9}
.kmac .dark .trusted li.tlogo img{filter:invert(1)}
.kmac #fleet .fctas{margin-top:clamp(36px,4vw,56px);display:flex;flex-wrap:wrap;gap:14px;align-items:center}
.kmac #fleet .fctas .btn{color:#fff;border-color:rgba(255,255,255,.5)}
.kmac #fleet .fctas .btn.hot{border-color:var(--red)}
"""
# Dec 31: official logos (from each company's own site) for some fleets; files + map live outside the repo
_LD = os.environ.get("FLEET_LOGOS_DIR", "/mnt/project-files/kmac-site-src/fleet-logos")
FLEET_LOGOS = {}
if os.path.exists(f"{_LD}/map.txt"):
    for l in open(f"{_LD}/map.txt"):
        if "|" in l:
            n, f = l.strip().split("|")[:2]; FLEET_LOGOS[n] = f
def trusted_block():
    if not FLEET_NAMES: return ""
    logos = "".join(f'<li class="tlogo"><img src="assets/{FLEET_LOGOS[n]}" alt="{html.escape(n)}" loading="lazy"></li>' for n in FLEET_NAMES if n in FLEET_LOGOS)
    lis = "".join(f"<li>{html.escape(n)}</li>" for n in FLEET_NAMES if n not in FLEET_LOGOS)
    return f'<div class="trusted"><p class="lab">Trusted by fleets and businesses including</p><ul>{logos}{lis}</ul></div>'
FLEET_HOME = ('<section class="sec pad dark" id="fleet"><div class="head"><div><p class="lab">Fleet maintenance</p><h2>Keeping Ottawa fleets on the road</h2></div>'
  '<p class="intro" style="color:rgba(255,255,255,.75)">A big part of our work is for businesses. We service company cars, vans and pickups, and we work inside your fleet program\'s approval process so your vehicles get back out fast.</p></div>'
  '<div class="steps">'
  '<div><i>01</i><h3>Scheduled maintenance</h3><p>Oil changes, filters, fluids and inspections on the schedule your fleet program sets.</p></div>'
  '<div><i>02</i><h3>Repairs and diagnostics</h3><p>Brakes, suspension, steering, engine and electrical work, with photos of what we find.</p></div>'
  '<div><i>03</i><h3>DriveON safety inspections</h3><p>A licensed DriveON inspection centre for your Ontario safety inspections.</p></div>'
  '<div><i>04</i><h3>Fleet program billing</h3><p>Estimates through your fleet management company\'s online system, invoiced the way your program requires.</p></div>'
  '</div>@@TRUSTED@@<div class="fctas"><a class="btn hot" href="fleet-maintenance-ottawa.html">Fleet maintenance</a><a class="btn" href="tel:+16137465622">Call to set up your fleet</a></div></section>')
def extras(s, slug):
    t = trusted_block()
    s = s.replace('"@type":"AutoRepair","name":"KMAC Auto",', '"@type":"AutoRepair","name":"KMAC Auto","legalName":"KMAC Auto Inc.",')
    makes = f'<div class="pad"><p class="makes"><span class="lab">Makes we service</span>{MAKES}</p></div>'
    if slug == "home":
        s = re.sub(r'(<div class="pad"><div class="specs">.*?</div></div></div>)', lambda m: m.group(1) + makes, s, count=1, flags=re.S)
    else:
        # Dec 31 (user): the stats row and makes line belong on the home page only
        s = re.sub(r'<div class="pad"><div class="specs">.*?</div></div></div>', '', s, count=1, flags=re.S)
    if slug == "home":
        # Dec 31 revamp: stats move up under the headline as a compact row; makes line moves under the services list
        m = re.search(r'<div class="pad"><div class="specs">(.*?)</div></div>' + re.escape(makes), s, re.S)
        if m:
            s = s.replace(m.group(0), '', 1)
            s = s.replace('<h1>Car care you can count on.</h1></div>', '<h1>Car care you can count on.</h1><div class="hspecs">' + m.group(1) + '</div></div>', 1)
            # Dec 31 (user): makes line removed from the site entirely
        fh = FLEET_HOME.replace("@@TRUSTED@@", t)
        s = s.replace('<section class="sec pad" id="tires"', fh + '<section class="sec pad" id="tires"', 1)
        s = s.replace('<span><strong>Fleet accounts</strong> welcome</span>', '<span><a href="fleet-maintenance-ottawa.html"><strong>Fleet accounts</strong> welcome</a></span>', 1)
        s = s.replace("We do battery work every day and sell new batteries, so we can replace a weak or dead battery and get you back on the road.", "We do battery work every day and sell premium batteries from trusted brands, so we can replace a weak or dead battery and get you back on the road.")
        s = s.replace("Protects your car's body and underside from road salt and rust.", "Long-lasting undercoating that protects your car's body and underside from road salt and rust.")
        # Jan 1 (user): air conditioning services card after rustproofing, and in the footer list
        import sys as _s; _s.path.insert(0, "/home/user/kbuild/sharp"); import make_badges as _MB
        _ac = _MB.svg("ac", "Air conditioning").replace('<svg class="bdg"', '<svg class="bdg" style="display:inline-block;vertical-align:middle;width:44px;height:44px;margin:-6px 14px 0 0"', 1)
        _card = ('<div><span>' + _ac + '</span><h3><a href="air-conditioning-ottawa.html">Air conditioning</a></h3>'
                 '<p>A/C checks, recharges, leak repairs, compressor work and cabin air filters to keep you cool all summer.</p></div>')
        _rp = "road salt and rust.</p></div>"
        s = s.replace(_rp, _rp + _card, 1)
        # Jan 1 (user): windshield replacement and wiper replacement cards after air conditioning
        _img = lambda n, a: f'<img src="assets/kmac-badge-{n}-moving.gif" alt="{a}" width="44" height="44" style="display:inline-block;vertical-align:middle;width:44px;height:44px;margin:-6px 14px 0 0">'
        _gl = ('<div><span>' + _img("windshield", "Windshield replacement") + '</span><h3><a href="windshield-replacement-ottawa.html">Windshield replacement</a></h3>'
               '<p>Cracked or damaged windshield? We replace it and check everything mounted on the glass.</p></div>'
               '<div><span>' + _img("wipers", "Windshield wiper replacement") + '</span><h3><a href="windshield-wipers-ottawa.html">Windshield wiper replacement</a></h3>'
               '<p>New wiper blades and a washer check, so you can see clearly in rain and snow.</p></div>')
        s = s.replace(_card, _card + _gl, 1)
        i = s.find("<footer")
        if i > 0:
            s = s[:i] + s[i:].replace('<a href="driveon-safety-inspection-ottawa.html">DriveON safety inspections</a>', '<a href="driveon-safety-inspection-ottawa.html">DriveON safety inspections</a><a href="fleet-maintenance-ottawa.html">Fleet maintenance</a>', 1)
            i = s.find("<footer")
            s = s[:i] + s[i:].replace('<a href="rustproofing-ottawa.html">Rustproofing</a>', '<a href="rustproofing-ottawa.html">Rustproofing</a><a href="air-conditioning-ottawa.html">Air conditioning</a><a href="windshield-replacement-ottawa.html">Windshield replacement</a><a href="windshield-wipers-ottawa.html">Windshield wipers</a>', 1)
    if slug == "fleet-maintenance-ottawa" and t:
        s = s.replace('<section class="sec pad dark" id="how">', '<section class="sec pad" style="padding-top:0">' + t + '</section><section class="sec pad dark" id="how">', 1)
    return s

pages = json.load(open(f"{SVC}/pages.json"))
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

home = extras(fix(open(f"{SRC}/home-code-block-live28.html").read()), "home")
open(f"{out}/index.html","w").write(doc("KMAC Auto | DriveON Safety & Auto Repair in Ottawa", HOME_DESC, "/", home,
     f'<script type="application/ld+json">{HOME_LD}</script>'))
open(f"{out}/assets/base.css", "a").write(EXTRA_CSS)
urls = ["/"]
for p in pages:
    body = extras(fix(open(f"{SVC}/{p['slug']}.html").read()), p["slug"])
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
