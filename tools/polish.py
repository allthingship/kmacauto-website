# Design tightening pass (Dec 31): one container width, calmer section rhythm, steadier type scale,
# quicker reveals. Injected at the end of <body> so it wins over the page's own styles.
import sys
CSS = """<style id="polish">
.kmac{--max:1240px;--edge:max(var(--pad),calc((100% - var(--max))/2))}
.kmac .pad:not(.top):not(.in){padding-left:var(--edge);padding-right:var(--edge)}
.kmac .top{margin-left:max(8px,calc(var(--edge) - 28px))!important;margin-right:max(8px,calc(var(--edge) - 28px))!important;padding-left:28px!important;padding-right:28px!important}
.kmac .close .in{margin-left:var(--edge)!important;margin-right:var(--edge)!important}
.kmac .sec{padding-top:clamp(64px,7.5vw,120px);padding-bottom:clamp(64px,7.5vw,120px)}
.kmac .head{margin-bottom:clamp(32px,3.6vw,56px);grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:clamp(24px,4vw,72px)}
.kmac h1{font-size:clamp(42px,6vw,92px)}
.kmac h2{font-size:clamp(30px,3.6vw,54px);line-height:1.02}
.kmac.rv .r{transform:translateY(14px);transition:opacity .55s var(--e),transform .55s var(--e)}
.kmac .hero .car.row{margin-top:clamp(12px,2vw,28px)}
.kmac .hero .txt{padding-top:clamp(28px,3.5vw,52px)!important}
.kmac .foot{padding-top:clamp(40px,4vw,64px)}
/* dark sections become inset rounded panels so black and white sections flow instead of cutting across */
.kmac .sec.dark{margin:clamp(8px,1.2vw,16px) max(8px,calc(var(--edge) - clamp(16px,3vw,48px)));border-radius:clamp(22px,3vw,40px);border:1px solid rgba(184,145,63,.45)!important;padding-left:clamp(20px,3vw,48px)!important;padding-right:clamp(20px,3vw,48px)!important;box-shadow:0 30px 80px rgba(0,0,0,.18);background:radial-gradient(120% 140% at 15% 0%,#1d1d1b 0%,#0b0b0b 60%)}
.kmac .sec.dark + .sec{padding-top:clamp(64px,7.5vw,120px)!important}
@media(max-width:860px){.kmac .head{grid-template-columns:minmax(0,1fr)}}

/* Dec 31 phone fix: service page hero collapses to one column, nothing runs off the screen */
.kmac{overflow-x:clip}
.kmac .hero .bdg{width:clamp(110px,13vw,190px)!important}
@media(max-width:860px){.kmac .hero .txt{grid-template-columns:minmax(0,1fr)!important;gap:22px!important}.kmac .hero .bdg{width:92px!important;justify-self:start;order:-1}}
@media(max-width:560px){.kmac h1,.kmac .hero h1{font-size:clamp(30px,9.6vw,44px)!important;overflow-wrap:break-word}.kmac h2{font-size:clamp(26px,7.8vw,36px)!important;overflow-wrap:break-word}.kmac .hero .lead{font-size:16px}}
/* badge motion: SMIL animateTransform inside each badge (plays on iPhone Safari too) */
/* Jan 1: "Find us on" row of listing links above the footer logo */
.kmac .findus{margin:56px 0 0;padding-top:28px;border-top:1px solid rgba(0,0,0,.12)}
.kmac .findus h3{margin:0 0 16px}
.kmac .findus ul{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:10px}
.kmac .findus a{display:inline-flex;align-items:center;gap:9px;padding:7px 14px 7px 7px;border:1px solid rgba(0,0,0,.18);border-radius:999px;font-size:14px;line-height:1;color:#111;text-decoration:none;transition:border-color .3s,color .3s}
.kmac .findus a:hover{border-color:var(--gold);color:var(--goldd)}
.kmac .findus i{display:inline-grid;place-items:center;width:26px;height:26px;border-radius:50%;background:#111;color:#fff;font:700 11px/1 system-ui,-apple-system,sans-serif;font-style:normal;letter-spacing:-.02em}
.kmac .findus i svg{width:14px;height:14px}
.kmac .findus + .flogo{margin-top:40px}
@media(max-width:560px){.kmac .findus a{font-size:13px;padding:6px 12px 6px 6px}.kmac .findus i{width:24px;height:24px}}
/* Jan 1: service badges are the home page's own moving pictures; home badge row is clickable */
.kmac img.bdg{background:none;display:block;height:auto;aspect-ratio:1/1;object-fit:contain}
.kmac .car.row a{cursor:pointer}.kmac .car.row a circle{fill:transparent;transition:fill .3s}.kmac .car.row a:hover circle,.kmac .car.row a:focus circle{fill:rgba(184,145,63,.08)}
</style>"""

import re
KIND = {"Batteries":"pulse","Brakes":"swing","Complete vehicle diagnostics":"bob","Engine repair":"swing",
        "Oil changes and maintenance":"tilt","Rustproofing":"pulse","Steering and suspension":"squash",
        "Tires and rims":"spin","Wheel alignment":"swing","Air conditioning":"spin"}
S1 = 'calcMode="spline" keySplines=".45 0 .55 1;.45 0 .55 1" keyTimes="0;.5;1"'
SMIL = {
 "spin":   '<animateTransform attributeName="transform" type="rotate" values="0;360" dur="5s" repeatCount="indefinite"/>',
 "swing":  f'<animateTransform attributeName="transform" type="rotate" values="-9;9;-9" dur="2.8s" {S1} repeatCount="indefinite"/>',
 "bob":    f'<animateTransform attributeName="transform" type="translate" values="0 0;0 -3;0 0" dur="2.2s" {S1} repeatCount="indefinite"/>',
 "pulse":  f'<animateTransform attributeName="transform" type="scale" values="1;1.07;1" dur="2.4s" {S1} repeatCount="indefinite"/>',
 "tilt":   '<animateTransform attributeName="transform" type="rotate" values="0;-14;0;0" keyTimes="0;.25;.6;1" dur="3s" repeatCount="indefinite"/>',
 "squash": f'<animateTransform attributeName="transform" type="scale" values="1 1;1 .9;1 1" dur="1.8s" {S1} repeatCount="indefinite"/>',
 "float":  f'<animateTransform attributeName="transform" type="translate" values="0 0;0 -6;0 0" dur="3.2s" {S1} repeatCount="indefinite"/>',
}
D = 'dur="3.84s" repeatCount="indefinite"'
SP = 'calcMode="spline"'
def _rot(vals, kt=None, extra=""):
    k = f' keyTimes="{kt}"' if kt else ""
    return f'<animateTransform attributeName="transform" type="rotate" values="{vals}"{k} {D}{extra}/>'
def home_motion(lab, body):
    """Give each service badge the same motion it has in the home page badge row."""
    if lab == "Brakes":      # rotor turns, caliper stays
        i = body.index('<g stroke="#d0021b">')
        return '<g>' + _rot("0;360") + body[:i] + '</g>' + body[i:]
    if lab == "Tires and rims":
        return '<g>' + _rot("0;360") + body + '</g>'
    if lab == "Air conditioning":
        return '<g>' + _rot("0;360").replace(D, 'dur="7.68s" repeatCount="indefinite"') + body + '</g>'
    if lab == "Engine repair":   # spark plug fires
        spark = ('<g stroke="#e8590c" stroke-width="1.5" opacity="0">'
                 f'<animate attributeName="opacity" values="0;0;1;0;1;0;0" keyTimes="0;.7;.73;.77;.8;.85;1" {D}/>'
                 '<path d="M1 28.5v6M-2 31.5h6M-1 29.5l4 4M3 29.5l-4 4"/></g>')
        return body + spark
    if lab == "Batteries":       # charge fills up left to right
        fill = ('<rect x="-23.5" y="-4.5" width="0" height="21" rx="1.5" fill="#bfe3c8" stroke="none">'
                f'<animate attributeName="width" values="0;47;47;0;0" keyTimes="0;.42;.58;.6;1" {D}/></rect>')
        i = body.index('<path d="M-17 6h9')
        return body[:i] + fill + body[i:]
    if lab == "Oil changes and maintenance":   # can tips, a drop falls
        i = body.index('<g stroke="#b8913f">')
        can = ('<g>' + _rot("0 -10 16;12 -10 16;12 -10 16;0 -10 16;0 -10 16", "0;.18;.5;.66;1") + body[:i] + '</g>')
        drop = body[i:].replace('<g stroke="#b8913f">',
            '<g stroke="#b8913f" opacity="0">'
            f'<animate attributeName="opacity" values="0;0;1;1;0;0" keyTimes="0;.2;.26;.46;.52;1" {D}/>'
            f'<animateTransform attributeName="transform" type="translate" values="0 2;0 2;0 16;0 16" keyTimes="0;.22;.5;1" {D}/>', 1)
        return can + drop
    if lab == "Complete vehicle diagnostics":  # trace draws, buttons light up
        body = body.replace('<path d="M-10-10', '<path pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" d="M-10-10', 1)
        body = body.replace('stroke-width="1.20"/></g>',
            f'stroke-width="1.20"><animate attributeName="stroke-dashoffset" values="1;0;0;1;1" keyTimes="0;.3;.6;.75;1" {D}/></path></g>', 1)
        n = [0]
        def btn(m):
            a = .32 + n[0] * .1; n[0] += 1
            return (m.group(0)[:-2] + f'><animate attributeName="fill" values="#fff;#fff;#49a35a;#49a35a;#fff;#fff" '
                    f'keyTimes="0;{a:.2f};{a+.04:.2f};{a+.2:.2f};{a+.24:.2f};1" {D}/></circle>')
        return re.sub(r'<circle (?:cx="-?7" )?cy="8" r="2.3" stroke-width="1.57"/>', btn, body)
    if lab == "Steering and suspension":       # spring compresses
        def zig(top):
            ys = [top + (19.6 - top) * k / 8 for k in range(9)]
            return "M" + "L".join(f'{-13 if k%2==0 else 13} {y:.1f}' for k, y in enumerate(ys))
        body = re.sub(r'(<path stroke="#b8913f" d="[^"]*"[^/]*)/>',
            lambda m: m.group(1) + f'><animate attributeName="d" values="{zig(-22)};{zig(-16)};{zig(-22)}" {SP} '
                      f'keySplines=".45 0 .55 1;.45 0 .55 1" keyTimes="0;.5;1" {D}/></path>', body, count=1)
        i = body.index('<rect x="-6"')
        top = ('<g><animateTransform attributeName="transform" type="translate" values="0 0;0 6;0 0" '
               f'{SP} keySplines=".45 0 .55 1;.45 0 .55 1" keyTimes="0;.5;1" {D}/>' + body[:i] + '</g>')
        return top + body[i:]
    if lab == "Wheel alignment":               # wheel rocks from tilted to straight
        i = body.index('<rect x="-9"'); j = body.index('<g stroke="#49a35a">')
        return body[:i] + '<g>' + _rot("-13;0;0;-13", "0;.2;.82;1") + body[i:j] + '</g>' + body[j:]
    if lab == "Rustproofing":                  # gun sweeps, spray flickers
        body = body.replace('<g transform="rotate(0 -14 31)">',
            '<g transform="rotate(0 -14 31)">' + _rot("0 -14 31;-9 -14 31;0 -14 31;0 -14 31", "0;.3;.6;1")
            .replace("rotate", "rotate", 1), 1)
        # _rot inside a group that already has a transform: wrap instead so the original stays
        n = [0]
        def dot(m):
            b = (n[0] % 9) * .13; n[0] += 1
            return m.group(0).replace('opacity="1"/>', f'opacity="0"><animate attributeName="opacity" values="0;1;0" dur="1.2s" begin="{b:.2f}s" repeatCount="indefinite"/></circle>')
        return re.sub(r'<circle [^>]*fill="#b8913f" stroke="none" opacity="1"/>', dot, body)
    return None
def driveon_motion(svg):
    """DriveON badge: shield pulses, green band draws around it, then the check mark draws in."""
    p = re.findall(r'<path [^>]*/>', svg)
    shield, band, check = p
    band2 = band.replace('<path ', '<path pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" ', 1)[:-2] + (
        f'><animate attributeName="stroke-dashoffset" values="1;0;0;1;1" keyTimes="0;.35;.82;.9;1" {D}/></path>')
    check2 = check.replace('<path ', '<path pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" stroke-linecap="round" stroke-linejoin="round" ', 1)[:-2] + (
        f'><animate attributeName="stroke-dashoffset" values="1;1;0;0;1;1" keyTimes="0;.36;.5;.82;.9;1" {D}/></path>')
    ring = re.search(r'<circle [^>]*/>', svg).group(0)
    pulse = ('<animateTransform attributeName="transform" type="scale" values="1;1;1.06;1;1" keyTimes="0;.5;.58;.66;1" '
             f'additive="sum" {D}/>')
    head = svg[:svg.index('>') + 1]
    return (head + ring + '<g transform="translate(100 100)"><g>' + pulse + '<g transform="translate(-100 -100)">'
            + shield + band2 + check2 + '</g></g></g></svg>')
def fleet_motion(svg):
    """Fleet van: body rocks on its springs while speed lines stream out behind it."""
    head = svg[:svg.index('>') + 1]
    parts = re.findall(r'<(?:path|circle) [^>]*/>', svg)
    ring, rest = parts[0], parts[1:]
    body = [x for x in rest if x.startswith('<path')]
    wheels = [x for x in rest if x.startswith('<circle')]
    rock = ('<animateTransform attributeName="transform" type="translate" values="0 0;0 -4;0 0;0 -2;0 0" '
            f'keyTimes="0;.15;.3;.42;1" dur="1.92s" repeatCount="indefinite"/>')
    lines = ('<g stroke="#b8913f" stroke-width="3.5" stroke-linecap="round" opacity="0">'
             f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.2;.7;1" dur="1.28s" repeatCount="indefinite"/>'
             '<animateTransform attributeName="transform" type="translate" values="6 0;-6 0" dur="1.28s" repeatCount="indefinite"/>'
             '<path d="M22 92h12M14 104h18M24 116h10"/></g>')
    return head + ring + lines + '<g>' + rock + "".join(body) + '</g>' + "".join(wheels) + '</svg>'
HOMEPIC = {"Brakes":"brakes","Tires and rims":"tire","Complete vehicle diagnostics":"scanner",
           "Oil changes and maintenance":"oil","Engine repair":"plug","Batteries":"battery",
           "Steering and suspension":"suspension","Wheel alignment":"align","Rustproofing":"rust",
           "Windshield replacement":"windshield","Windshield wiper replacement":"wipers"}
ROW_LINKS = ["brake-repair-ottawa.html","engine-repair-ottawa.html","tires-and-rims-ottawa.html","car-diagnostics-ottawa.html",
             "oil-change-ottawa.html","engine-repair-ottawa.html","car-batteries-ottawa.html","steering-suspension-ottawa.html",
             "wheel-alignment-ottawa.html","rustproofing-ottawa.html"]
ROW_NAMES = ["Brakes","Engine repair","Tires and rims","Complete vehicle diagnostics","Oil changes and maintenance",
             "Engine repair","Batteries","Steering and suspension","Wheel alignment","Rustproofing"]
def row12(h):
    """Jan 1 (user): windshield and wiper badges join the home row -> 12-badge pictures, row 2 badges wider."""
    if "kmac-hero-badges-10-" not in h: return h
    w = 1040 * 1864 / 1560
    h = h.replace("kmac-hero-badges-10-accent.png", "kmac-hero-badges-12-accent.png").replace("kmac-hero-badges-10-moving.gif", "kmac-hero-badges-12-moving.gif")
    h = h.replace('viewBox="90 284 1040 102"', f'viewBox="90 284 {w:.1f} 102"', 1)
    h = h.replace('x="90" y="170" width="1040" height="290"', f'x="90" y="170" width="{w:.1f}" height="290"', 1)
    return h
def home_row_links(h):
    """Each badge in the home page row links to its service page (circles over the moving picture)."""
    m = re.search(r'(<svg class="car row"[^>]*>)(.*?)(</svg>)', h, re.S)
    if not m or '<a ' in m.group(2): return h
    sx = 1040 / 1560; sy = 290 / 435
    links = "".join(
        f'<a href="{u}" aria-label="{n}"><title>{n}</title>'
        f'<circle cx="{90 + (95.5 + 152 * b) * sx:.1f}" cy="{170 + 246.5 * sy:.1f}" r="{66.5 * sx:.1f}"/></a>'
        for b, (u, n) in enumerate(zip(ROW_LINKS, ROW_NAMES)))
    return h[:m.start()] + m.group(1) + m.group(2) + links + m.group(3) + h[m.end():]
def link_icons(h):
    """Jan 1 (user): each services-list icon links to its service page, like the name beside it."""
    i = h.find('<div class="idx">')
    if i < 0 or 'class="icl"' in h: return h
    j = h.find('</section>', i); seg = h[i:j]
    seg = re.sub(r'<div><span>((?:(?!<h3>).)*?)</span><h3><a href="([^"]+)">',
                 lambda m: f'<div><span><a class="icl" href="{m.group(2)}" tabindex="-1" aria-hidden="true">{m.group(1)}</a></span><h3><a href="{m.group(2)}">',
                 seg, flags=re.S)
    if 'class="icl"' in seg: seg = '<style>.idx .icl{display:inline-block;line-height:0;border:0;text-decoration:none;background:none}</style>' + seg
    return h[:i] + seg + h[j:]
def animate_badges(h):
    def fix(m):
        svg = m.group(0); lab = m.group(1)
        if lab in HOMEPIC and 'viewBox="-50 -50 100 100"' in svg:
            return (f'<img class="bdg" src="assets/kmac-badge-{HOMEPIC[lab]}-moving.gif" width="140" height="140" '
                    f'alt="{lab}">')
        if "<animate" in svg: return svg
        o = svg.index(">") + 1; j = svg.rfind("</svg>")
        if lab == "DriveON" and 'viewBox="0 0 200 200"' in svg and svg.count('<path') == 3:
            return driveon_motion(svg)
        if lab == "Fleet maintenance" and 'viewBox="0 0 200 200"' in svg:
            return fleet_motion(svg)
        if 'viewBox="-50 -50 100 100"' not in svg:
            return svg[:o] + '<g class="ani a-float">' + SMIL["float"] + svg[o:j] + '</g>' + svg[j:]
        ring = re.search(r'<circle r="44"[^>]*/>', svg)
        if not ring: return svg
        i = ring.end(); j = svg.rfind('</g></svg>')
        body = home_motion(lab, svg[i:j])
        if body is None:
            k = KIND.get(lab, "pulse"); body = f'<g class="ani a-{k}">' + SMIL[k] + svg[i:j] + '</g>'
        return svg[:i] + body + svg[j:]
    return re.sub(r'<svg class="bdg"[^>]*aria-label="([^"]*)".*?</svg>', fix, h, flags=re.S)

PIN = '<svg viewBox="0 0 24 24" fill="#fff"><path d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>'
LISTINGS = [
 ("Google", "G", "https://maps.google.com/?q=KMAC+Auto+1551+Michael+St+Unit+6+Ottawa"),
 ("Yelp", "y", "https://www.yelp.ca/biz/kmac-auto-ottawa-3"),
 ("Facebook", "f", "https://www.facebook.com/kmacauto/"),
 ("Yellow Pages", "YP", "https://www.yellowpages.ca/bus/Ontario/Ottawa/Kmac-Auto-Repair/6930110.html"),
 ("Bing", "b", "https://www.bing.com/maps?q=KMAC+Auto+1551+Michael+St+Ottawa+ON"),
 ("Apple Maps", PIN, "https://maps.apple.com/?q=KMAC+Auto+1551+Michael+St+Ottawa"),
 ("MapQuest", "MQ", "https://www.mapquest.com/ca/ontario/kmac-auto-499259803"),
 ("BBB", "BBB", "https://www.bbb.org/ca/on/ottawa/profile/auto-repair/kmac-auto-0117-35502"),
]
def find_us(h):
    if 'class="findus"' in h or '<img class="flogo"' not in h: return h
    items = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">'
                    f'<i aria-hidden="true">{m}</i>{n}</a></li>' for n, m, u in LISTINGS)
    row = f'<nav class="findus" aria-label="Find KMAC Auto on other sites"><h3>Find us on</h3><ul>{items}</ul></nav>'
    return h.replace('<img class="flogo"', row + '<img class="flogo"', 1)
for p in sys.argv[1:]:
    h = open(p).read()
    if 'id="polish"' in h: continue
    h = h.replace("</body>", CSS + "</body>", 1)
    h = animate_badges(h)
    h = find_us(h)
    h = home_row_links(h)
    h = link_icons(h)
    open(p, "w").write(h)
