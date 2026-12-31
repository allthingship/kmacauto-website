import math, icons as I
G='#b8913f'
def P(x): return f"{x:.2f}".rstrip('0').rstrip('.')
T='stroke-width="THIN"'
# car side profile, wheels, spray wand underneath spraying the underbody
CAR0=('<path d="M-31 1V-6Q-31-9-27-9.5L-20-10.5L-13-20Q-12-21.5-10-21.5H8Q10-21.5 11-20L18-10.5L28-8.5Q31-8 31-5V1'
     'H25.5A7.5 7.5 0 0 0 10.5 1H-10.5A7.5 7.5 0 0 0-25.5 1Z" stroke-linejoin="round"/>'
     '<path d="M-16-11L-11-18.5H-1.5V-11ZM1.5-11V-18.5H8.5L13.5-11Z" stroke-linejoin="round" %s/>'%T+
     '<circle cx="-18" cy="2.5" r="6"/><circle cx="-18" cy="2.5" r="2.2" %s/>'%T+
     '<circle cx="18" cy="2.5" r="6"/><circle cx="18" cy="2.5" r="2.2" %s/>'%T)
CAR='<g transform="translate(0 -7)">'+CAR0+'</g>'
NZ=(-4,15)
def wand(a=0):
    # lance from grip (lower left) up to nozzle tip NZ; a = small wiggle (deg) about the grip end
    x,y=NZ; ang=-56.3
    return (f'<g transform="rotate({P(a)} -14 31)">'
            f'<g transform="translate({x} {y}) rotate({ang})">'
            '<path d="M-6 0H-14" fill="none"/>'
            '<rect x="-25.5" y="-3.4" width="12" height="6.8" rx="3"/>'
            '<path d="M-22.5-3.4V3.4M-19-3.4V3.4" fill="none" stroke-width="THIN"/>'
            '<path d="M-6.5-2.4H-1L1-3.6V3.6L-1 2.4H-6.5Z" stroke-linejoin="round"/></g></g>')
def drops(c, t=None, a=0):
    x0,y0=NZ; out=''
    angs=(-30,-15,0,15,30)
    for k,an in enumerate(angs):
        an=an+24+a*1.6
        for j,f in enumerate((.4,.72,1.0)):
            if t is None: p=f; op=1
            else:
                p=(t*2+k*.17+j/3)%1; op=math.sin(math.pi*p)
            d=4+16*p
            x=x0+.6+d*math.sin(math.radians(an)); y=y0-d*math.cos(math.radians(an))
            r=.9+.6*p
            out+=f'<circle cx="{P(x)}" cy="{P(y)}" r="{P(r)}" fill="{c}" stroke="none" opacity="{P(op)}"/>'
    return out
def rust(c='#111', t=None):
    a=0 if t is None else 14*math.sin(2*math.pi*t)
    return '<g transform="translate(1 -2)">'+CAR+wand(a)+drops(c,t,a)+'</g>'
