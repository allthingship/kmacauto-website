# Render windshield / wiper badge frames in the home row's size and style.
import sys, os, io
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import glass, cairosvg
from PIL import Image
G = '#b8913f'
def badge_svg(body, px, half):
    sw, k = 2.4, 1.1; m = sw / k
    b = body.replace('THINX',f"{m*.55/.8:.2f}").replace('MIDX',f"{m*.95/.8:.2f}").replace('BASEX',f"{m/.8:.2f}").replace('THIN', f"{m*.55:.2f}").replace('MID', f"{m*.95:.2f}")
    ring = f'<circle r="44" fill="#fff" stroke="{G}" stroke-width="{m*.85:.2f}"/>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{px}" height="{px}" viewBox="{-half} {-half} {2*half} {2*half}">'
            f'<g transform="scale({k})" fill="#fff" stroke="#111" stroke-width="{m:.2f}" stroke-linecap="round">{ring}{b}</g></svg>')
def frame(name, t, px, half):
    body = getattr(glass, name)(t)
    png = cairosvg.svg2png(bytestring=badge_svg(body, px, half).encode())
    return Image.open(io.BytesIO(png)).convert('RGBA')
# home row GIF scale: ring r=66.5 px -> 1.374 px per unit; 140 px canvas
ROW_PX, ROW_HALF = 140, 70 / 1.374 * 135 / 133
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for n in ('windshield', 'wipers'):
        strip = Image.new('RGBA', (140 * 8, 140), 'white')
        for i, t in enumerate([j / 8 for j in range(8)]):
            f = frame(n, t, ROW_PX, ROW_HALF); strip.alpha_composite(f, (140 * i, 0))
        strip.save(f'{out}/{n}-strip.png')
