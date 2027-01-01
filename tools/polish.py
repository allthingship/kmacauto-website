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
/* badge motion */
.kmac .bdg .ani{transform-box:fill-box;transform-origin:50% 50%;animation:var(--an) var(--dur,2.8s) ease-in-out infinite}
.kmac .a-spin{--an:kspin;--dur:5s;animation-timing-function:linear!important}
.kmac .a-swing{--an:kswing}.kmac .a-bob{--an:kbob;--dur:2.2s}.kmac .a-pulse{--an:kpulse;--dur:2.4s}
.kmac .a-tilt{--an:ktilt;--dur:3s}.kmac .a-squash{--an:ksquash;--dur:1.8s}
.kmac svg.bdg.float{animation:kfloat 3.2s ease-in-out infinite}
@keyframes kspin{to{transform:rotate(360deg)}}
@keyframes kswing{0%,100%{transform:rotate(-9deg)}50%{transform:rotate(9deg)}}
@keyframes kbob{0%,100%{transform:translateY(0)}50%{transform:translateY(-3px)}}
@keyframes kpulse{0%,100%{transform:scale(1)}50%{transform:scale(1.07)}}
@keyframes ktilt{0%,60%,100%{transform:rotate(0)}25%{transform:rotate(-14deg)}}
@keyframes ksquash{0%,100%{transform:scaleY(1)}50%{transform:scaleY(.9)}}
@keyframes kfloat{0%,100%{transform:translateY(0)}50%{transform:translateY(-6px)}}
@media(prefers-reduced-motion:reduce){.kmac .bdg .ani,.kmac svg.bdg.float{animation-duration:7s}}
</style>"""

import re
KIND = {"Batteries":"pulse","Brakes":"swing","Complete vehicle diagnostics":"bob","Engine repair":"swing",
        "Oil changes and maintenance":"tilt","Rustproofing":"pulse","Steering and suspension":"squash",
        "Tires and rims":"spin","Wheel alignment":"swing","Air conditioning":"spin"}
def animate_badges(h):
    def fix(m):
        svg = m.group(0); lab = m.group(1)
        if 'viewBox="-50 -50 100 100"' not in svg:
            return svg.replace('<svg class="bdg"', '<svg class="bdg float"', 1)
        k = KIND.get(lab, "pulse")
        ring = re.search(r'<circle r="44"[^>]*/>', svg)
        if not ring or 'class="ani' in svg: return svg
        i = ring.end(); j = svg.rfind('</g></svg>')
        return svg[:i] + f'<g class="ani a-{k}">' + svg[i:j] + '</g>' + svg[j:]
    return re.sub(r'<svg class="bdg"[^>]*aria-label="([^"]*)".*?</svg>', fix, h, flags=re.S)
for p in sys.argv[1:]:
    h = open(p).read()
    if 'id="polish"' in h: continue
    h = h.replace("</body>", CSS + "</body>", 1)
    h = animate_badges(h)
    open(p, "w").write(h)
