# Header options for the KMAC site. usage: python3 -I header_variants.py IN.html OUT.html a|b
#  a: logo left, navigation centred, phone right
#  b: three-line menu button on the far left, logo next to it, phone right; button opens a menu panel
import re, sys
CSS_A = """<style>
.kmac .top .in{grid-template-columns:auto minmax(0,1fr) auto!important;gap:28px}
.kmac .top .logo{order:1}.kmac .top .nav{order:2;display:flex!important;justify-content:center;gap:clamp(18px,2.2vw,34px)}.kmac .top .tel{order:3}
@media(max-width:1000px){.kmac .top .nav{display:none!important}.kmac .top .in{grid-template-columns:auto minmax(0,1fr)!important}}
</style>"""
CSS_B = """<style>
.kmac .top .in{grid-template-columns:auto auto minmax(0,1fr)!important;gap:18px}
.kmac .top .nav{display:none!important}
.kmac .burger{order:0;width:44px;height:44px;display:grid;place-content:center;gap:6px;padding:0;margin-left:-10px;background:none;border:0;border-radius:50%;cursor:pointer;transition:background .3s}
.kmac .burger:hover{background:rgba(184,145,63,.12)}
.kmac .burger span{display:block;width:24px;height:2px;background:#000;border-radius:2px;transition:transform .35s cubic-bezier(.2,.8,.2,1),opacity .25s}
.kmac .burger[aria-expanded=true] span:nth-child(1){transform:translateY(8px) rotate(45deg)}
.kmac .burger[aria-expanded=true] span:nth-child(2){opacity:0}
.kmac .burger[aria-expanded=true] span:nth-child(3){transform:translateY(-8px) rotate(-45deg)}
.kmac .top .logo{order:1}.kmac .top .tel{order:2}
.kmac .menu{position:absolute;left:0;top:calc(100% + 10px);min-width:min(320px,86vw);padding:14px 0;border-radius:24px;background:#fff;-webkit-backdrop-filter:var(--bf);backdrop-filter:var(--bf);border:1px solid rgba(184,145,63,.35);box-shadow:0 18px 50px rgba(0,0,0,.14);opacity:0;transform:translateY(-6px);pointer-events:none;transition:opacity .3s,transform .35s cubic-bezier(.2,.8,.2,1)}
.kmac .menu.open{opacity:1;transform:none;pointer-events:auto}
.kmac .menu a{display:block;padding:12px 26px;font:400 12px/1.2 "Inter Tight",Arial,sans-serif;letter-spacing:.16em;text-transform:uppercase}
.kmac .menu a:hover{color:var(--goldd)}
.kmac .menu hr{border:0;border-top:1px solid rgba(184,145,63,.35);margin:8px 26px}
.kmac .top{position:sticky}
@media(max-width:560px){.kmac .top .in{gap:8px}.kmac .top .logo.wm{width:132px;height:24px}.kmac .top .tel{font-size:10px;letter-spacing:.06em}.kmac .burger{margin-left:-12px}}
</style>"""
JS_B = """<script>(function(){var b=document.querySelector('.kmac .burger'),m=document.querySelector('.kmac .menu');if(!b||!m)return;function set(o){b.setAttribute('aria-expanded',o);m.classList.toggle('open',o)}b.addEventListener('click',function(e){e.stopPropagation();set(b.getAttribute('aria-expanded')!=='true')});m.addEventListener('click',function(e){if(e.target.tagName==='A')set(false)});document.addEventListener('click',function(e){if(!m.contains(e.target))set(false)});document.addEventListener('keydown',function(e){if(e.key==='Escape')set(false)})})()</script>"""
def apply(h, v):
    if v not in ("a", "b"): return h
    m = re.search(r'<div class="top pad"><div class="in">(<nav class="nav">(.*?)</nav>)', h)
    if not m: return h
    if v == "a":
        return h.replace("</head>", CSS_A + "</head>", 1)
    links = m.group(2)
    SERVICES = [("wheel-alignment-ottawa.html","Wheel alignment"),("car-diagnostics-ottawa.html","Complete vehicle diagnostics"),("driveon-safety-inspection-ottawa.html","DriveON safety inspections"),("fleet-maintenance-ottawa.html","Fleet maintenance"),("tires-and-rims-ottawa.html","New tires and rims"),("car-batteries-ottawa.html","Batteries"),("rustproofing-ottawa.html","Rustproofing"),("air-conditioning-ottawa.html","Air conditioning"),("windshield-replacement-ottawa.html","Windshield replacement"),("windshield-wipers-ottawa.html","Windshield wipers"),("brake-repair-ottawa.html","Brakes"),("oil-change-ottawa.html","Oil changes"),("engine-repair-ottawa.html","Engine repair"),("steering-suspension-ottawa.html","Steering and suspension")]
    extra = "".join(f'<a href="{href}">{name}</a>' for href, name in SERVICES if href in h)
    menu = f'<div class="menu" id="kmenu">{links}<hr>{extra}</div>'
    burger = '<button class="burger" type="button" aria-label="Menu" aria-controls="kmenu" aria-expanded="false"><span></span><span></span><span></span></button>'
    h = h.replace(m.group(0), '<div class="top pad"><div class="in" style="position:relative">' + burger + m.group(1) + menu, 1)
    h = h.replace("</head>", CSS_B + "</head>", 1)
    return h.replace("</body>", JS_B + "</body>", 1)
if __name__ == "__main__":
    h = apply(open(sys.argv[1]).read(), sys.argv[3])
    open(sys.argv[2], "w").write(h)
