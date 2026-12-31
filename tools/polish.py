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
</style>"""
for p in sys.argv[1:]:
    h = open(p).read()
    if 'id="polish"' in h: continue
    h = h.replace("</body>", CSS + "</body>", 1)
    open(p, "w").write(h)
