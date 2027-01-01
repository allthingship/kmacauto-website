# Windshield and wiper badge bodies for KMAC (Jan 1 2027), same line style as icons.py.
# Each takes t in [0,1) for the 48-frame, 4 second loop used by the home badge row.
import math
G = '#b8913f'; R = '#d0021b'
T = 'stroke-width="THINX"'
SC = 0.8
def wrap(b): return f'<g transform="translate(0 -1) scale({SC})" stroke-width="BASEX">' + b + '</g>'
def P(x): return f"{x:.2f}".rstrip('0').rstrip('.')
def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def seg(t, a, b): return ease((t - a) / (b - a)) if b > a else float(t >= a)

# car front: roof/pillars frame, glass, hood line, mirrors
FRAME = 'M-24-25Q0-30 24-25L35 14Q0 19-35 14Z'
GLASS = 'M-19.5-20.5Q0-25 19.5-20.5L29 10.5Q0 15-29 10.5Z'
def car(glass_fill='#fff'):
    return (f'<path d="{FRAME}" stroke-linejoin="round"/>'
            f'<path d="{GLASS}" fill="{glass_fill}" stroke-linejoin="round" {T}/>'
            '<path d="M-35 14L-39 24H39L35 14" fill="none" stroke-linejoin="round"/>'
            '<path d="M-31 2l-8 1v6l7-1" stroke-linejoin="round"/><path d="M31 2l8 1v6l-7-1" stroke-linejoin="round"/>')

CRACK = [((-9, 0), (-3, -9), (1, -13)), ((-9, 0), (-1, 1), (5, -1), (10, 2)), ((-9, 0), (-5, 6), (-2, 9)),
         ((-9, 0), (-16, 3), (-20, 1)), ((-9, 0), (-14, -6), (-15, -11))]
def _poly_part(pts, f):
    # first fraction f of the polyline
    L = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]; tot = sum(L); want = tot * f
    out = [pts[0]]
    for i, l in enumerate(L):
        if want >= l: out.append(pts[i + 1]); want -= l
        else:
            a, b = pts[i], pts[i + 1]; k = want / l if l else 0
            out.append((a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)); break
    return 'M' + 'L'.join(f'{P(x)} {P(y)}' for x, y in out)

def windshield(t=0.3):
    """Crack spreads across the glass, a gold sweep puts in new glass, shine glints, repeat."""
    grow = seg(t, 0.02, 0.22)            # crack draws in
    fade = 1 - seg(t, 0.40, 0.56)        # crack goes as the new glass sweeps in
    sweep = seg(t, 0.36, 0.62)           # gold band moves left to right
    glint = seg(t, 0.60, 0.70) * (1 - seg(t, 0.88, 0.98))
    s = car()
    s += '<defs><clipPath id="wsg"><path d="' + GLASS + '"/></clipPath></defs><g clip-path="url(#wsg)">'
    if 0 < sweep < 1:
        x = -52 + 104 * sweep
        s += f'<path d="M{P(x-6)} 20L{P(x+8)}-30h9L{P(x+3)} 20Z" fill="{G}" stroke="none" opacity=".55"/>'
    if grow > 0 and fade > 0:
        d = ''.join(_poly_part(p, grow) for p in CRACK)
        s += f'<g stroke="{R}" stroke-linejoin="round" fill="none" opacity="{P(fade)}"><path d="{d}" {T}/>'
        s += f'<circle cx="-9" cy="0" r="{P(1.6*grow)}" fill="{R}" stroke="none"/></g>'
    if glint > 0:
        s += (f'<g stroke="{G}" opacity="{P(glint)}" fill="none"><path d="M10-17L4-8" {T}/><path d="M17-15L8-2" {T}/>'
              f'<path d="M-19 7l4-6" {T}/></g>')
    s += '</g>'
    return wrap(s)

DROPS = [(-17, -12), (-6, -17), (6, -12), (15, -16), (-11, -3), (1, -5), (13, -3), (21, 4), (-21, 5), (-3, 5)]
PIVOTS = [((-15, 11), 23), ((9, 11), 21)]
def _arm_angle(t):
    # rest lies to the left along the bottom (190 deg), sweeps up to about 70 deg and back, twice per loop
    u = (t * 2) % 1
    k = seg(u, 0.05, 0.45) * (1 - seg(u, 0.55, 0.95))
    return 192 - 122 * k, k
def wipers(t=0.55):
    """Two wiper arms sweep the glass; rain drops vanish as the blades pass and come back."""
    ang, k = _arm_angle(t)
    s = car()
    # drops: shown unless a blade has already passed them on this stroke
    u = (t * 2) % 1
    going_up = u < 0.5
    ds = ''
    for x, y in DROPS:
        wiped = False
        for (px, py), L in PIVOTS:
            r = math.dist((px, py), (x, y))
            if r > L + 2: continue
            a = math.degrees(math.atan2(-(y - py), x - px)) % 360   # screen angle, y up
            if going_up and ang <= a: wiped = True
            if not going_up: wiped = True
        back = seg(u, 0.95, 1.0) if not going_up else 0  # drops return at the end of each stroke
        if wiped and back < 0.5: continue
        ds += f'<path d="M{P(x)} {P(y-2.6)}q1.9 2.4 1.9 3.6a1.9 1.9 0 0 1-3.8 0q0-1.2 1.9-3.6Z" fill="#111" stroke="none"/>'
    s += '<defs><clipPath id="wpg"><path d="' + GLASS + '"/></clipPath></defs><g clip-path="url(#wpg)">' + ds + '</g>'
    for (px, py), L in PIVOTS:
        a = math.radians(ang)
        ex, ey = px + L * math.cos(a), py - L * math.sin(a)
        bx, by = px + 7 * math.cos(a), py - 7 * math.sin(a)
        s += f'<path d="M{P(px)} {P(py)}L{P(ex)} {P(ey)}" {T}/>'
        s += f'<path d="M{P(bx)} {P(by)}L{P(ex)} {P(ey)}" stroke="{G}" stroke-width="MIDX" stroke-linecap="round"/>'
        s += f'<circle cx="{P(px)}" cy="{P(py)}" r="2.2"/>'
    return wrap(s)
