import math
def P(x): return f"{x:.1f}".rstrip('0').rstrip('.')
def pol(r,a): a=math.radians(a); return r*math.cos(a), r*math.sin(a)
def sector(r1,r2,a1,a2):
    x1,y1=pol(r2,a1);x2,y2=pol(r2,a2);x3,y3=pol(r1,a2);x4,y4=pol(r1,a1)
    return f"M{P(x1)} {P(y1)}A{r2} {r2} 0 0 1 {P(x2)} {P(y2)}L{P(x3)} {P(y3)}A{r1} {r1} 0 0 0 {P(x4)} {P(y4)}Z"
T='stroke-width="THIN"'
def brakes():
    s='<circle r="28"/><circle r="23.5" %s/>'%T
    for i in range(12):
        x,y=pol(18.5,i*30+15); s+=f'<circle cx="{P(x)}" cy="{P(y)}" r="1.6" {T}/>'
    s+='<circle r="11"/><circle r="4"/>'
    for i in range(5):
        x,y=pol(7.5,i*72-90); s+=f'<circle cx="{P(x)}" cy="{P(y)}" r="1.4" {T}/>'
    s+=f'<path d="{sector(19.5,34,-82,-22)}" stroke-linejoin="round"/>'
    s+=f'<path d="{sector(26.75,26.75,-76,-28).split("L")[0]}" fill="none" {T}/>'
    for a in (-72,-32):
        x,y=pol(30.5,a); s+=f'<circle cx="{P(x)}" cy="{P(y)}" r="1.5" {T}/>'
    return s
def wrench_tools():
    sd=('<g transform="rotate(-45)"><rect x="-33" y="-6" width="25" height="12" rx="5"/>'
        f'<path d="M-27-5V5M-21-5V5M-15-5V5" {T}/><rect x="-8" y="-3.5" width="4" height="7"/>'
        '<path d="M-4-1.8H25L30-.8V.8L25 1.8H-4Z" stroke-linejoin="round"/></g>')
    hx=' '.join(f"{P(pol(3.8,a)[0])},{P(pol(3.8,a)[1])}" for a in range(0,360,60))
    wr=('<g transform="rotate(45)"><rect x="-19" y="-3.5" width="38" height="7" rx="2"/>'
        '<path d="M-32.3-3.5A9 9 0 1 1-32.3 3.5H-24V-3.5Z" stroke-linejoin="round"/>'
        f'<circle cx="24" r="7.5"/><polygon transform="translate(24 0)" points="{hx}" {T}/></g>')
    return sd+wr
def tire():
    s='<circle r="31"/><circle r="26.5" %s/>'%T
    s+='<path d="'+''.join(f"M{P(pol(26.5,a)[0])} {P(pol(26.5,a)[1])}L{P(pol(31,a)[0])} {P(pol(31,a)[1])}" for a in range(0,360,15))+f'" {T}/>'
    s+='<circle r="20"/><circle r="17.5" %s/>'%T
    for i in range(5):
        a=i*72-90
        for d in (-7,7):
            x1,y1=pol(6,a+d*1.6);x2,y2=pol(17.5,a+d*0.45)
            s+=f'<path d="M{P(x1)} {P(y1)}L{P(x2)} {P(y2)}" {T}/>'
    s+='<circle r="6"/><circle r="2"/>'
    return s
def scanner():
    return ('<path d="M0 18c0 8 15 5 15 12" fill="none"/><rect x="11" y="30" width="8" height="5" rx="1"/>'
        '<rect x="-17" y="-27" width="34" height="45" rx="5"/><rect x="-12.5" y="-21.5" width="25" height="19" rx="2" stroke-width="MID"/>'
        f'<path d="M-10-10l4-3 3 5 3-9 3 12 2-5h5" fill="none" stroke-linejoin="round" {T}/>'
        '<circle cx="-7" cy="8" r="2.3" stroke-width="MID"/><circle cy="8" r="2.3" stroke-width="MID"/><circle cx="7" cy="8" r="2.3" stroke-width="MID"/>')
def oil():
    return ('<path d="M4-4L27-18L30-14.5L6 5" stroke-linejoin="round"/>'
        '<path d="M-24 1C-34 1-34 14-24 14" fill="none"/>'
        '<rect x="-15" y="-12" width="12" height="7"/><rect x="-17" y="-15.5" width="16" height="3.5" rx="1"/>'
        '<rect x="-25" y="-6" width="31" height="23" rx="3"/><path d="M-21 0H2" %s/>'%T+
        '<path d="M29.5-8c0 0-3.5 4.5-3.5 6.8a3.5 3.5 0 0 0 7 0c0-2.3-3.5-6.8-3.5-6.8z" stroke-linejoin="round"/>')
def plug():
    th=''.join(f"M-6 {P(6+i*3.4)}L6 {P(4.3+i*3.4)}" for i in range(5))
    return ('<path d="M4 20v6.5h-6" fill="none"/><path d="M0 20v3"/>'
        f'<rect x="-6" y="4" width="12" height="16" rx="1"/><path d="{th}" {T}/>'
        '<rect x="-9.5" y="-6" width="19" height="10" rx="1"/><path d="M-3.2-6V4M3.2-6V4" %s/>'%T+
        '<rect x="-4.5" y="-27" width="9" height="21" rx="3"/><path d="M-4.5-21.5H-2M2-21.5h2.5M-4.5-17H-2M2-17h2.5M-4.5-12.5H-2M2-12.5h2.5" %s/>'%T+
        '<rect x="-2.5" y="-33" width="5" height="6" rx="1"/>')
def battery():
    return ('<rect x="-18" y="-20" width="10" height="6" rx="1"/><rect x="8" y="-20" width="10" height="6" rx="1"/>'
        '<rect x="-26" y="-14" width="52" height="33" rx="3"/><path d="M-26-7H26" %s/>'%T+
        '<path d="M-17 6h9M-12.5 1.5v9M8 6h9"/>')
def align():
    return ('<path d="M0-35V35" stroke-dasharray="3 3" %s/>'%T+
        '<rect x="-9" y="-24" width="18" height="48" rx="6"/><path d="M-3-19V19M3-19V19" %s/>'%T+
        '<path d="M-17-15A21 21 0 0 0-17 15M17-15A21 21 0 0 1 17 15" fill="none"/>'
        '<path d="M-21.5 11.5L-17 15L-13 11M21.5 11.5L17 15L13 11" fill="none" stroke-linejoin="round"/>')
ICONS=[("Brakes",brakes),("Tools",wrench_tools),("Tires and rims",tire),("Diagnostics",scanner),("Oil change",oil),("Engine",plug),("Battery",battery),("Alignment",align)]
def icon(fn,fg,bg,ring=True,sw=2.2,k=1.12):
    m=sw/k
    r=f'<circle r="44" fill="none" stroke-width="{P(m*.85)}"/>' if ring else ''
    body=fn().replace('THIN',f"{m*.55:.2f}").replace('MID',f"{m*.72:.2f}")
    return f'<g transform="scale({k})" fill="{bg}" stroke="{fg}" stroke-width="{m:.2f}" stroke-linecap="round">{r}{body}</g>'
