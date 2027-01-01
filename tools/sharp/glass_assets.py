# Build the windshield / wiper assets (Jan 1 2027):
#  homebadges/kmac-badge-{windshield,wipers}-moving.gif  (140 px, 48 frames, 80 ms, service page heroes + home list)
#  kmac-hero-badges-12-moving.gif  (home row GIF widened from 10 to 12 badges)
#  kmac-hero-badges-12-accent.png  (still row for reduced motion, 12 badges)
# usage: glass_assets.py OUTDIR  (reads the 10-badge originals from /mnt/project-files/kmac-logo)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageSequence
from glass_frames import frame, ROW_PX, ROW_HALF
LOGO = "/mnt/project-files/kmac-logo"
NEW = ("windshield", "wipers")
STILL_T = {"windshield": 0.3, "wipers": 0.3}
out = sys.argv[1]; os.makedirs(out, exist_ok=True)
N = 48
frames = {n: [frame(n, i / N, ROW_PX, ROW_HALF) for i in range(N)] for n in NEW}

def save_gif(imgs, path, dur=80):
    pal = [im.convert("RGB").quantize(colors=64, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE) for im in imgs]
    pal[0].save(path, save_all=True, append_images=pal[1:], duration=dur, loop=0, optimize=True, disposal=1)

# 1. single badges on white
for n in NEW:
    save_gif([Image.alpha_composite(Image.new("RGBA", f.size, "white"), f) for f in frames[n]],
             f"{out}/kmac-badge-{n}-moving.gif")

# 2. home row GIF: 10 badges at x = 95.5 + 152*b, y = 246.5 -> add b = 10, 11
src = Image.open(f"{LOGO}/kmac-hero-badges-10-moving.gif")
W, H = src.size; NW = W + 2 * 152
row = []
for i, fr in enumerate(ImageSequence.Iterator(src)):
    base = Image.new("RGBA", (NW, H), "white")
    base.paste(fr.convert("RGBA"), (0, 0))
    for k, n in enumerate(NEW):
        b = 10 + k
        base.alpha_composite(frames[n][i % N], (round(95.5 + 152 * b - ROW_PX / 2), round(246.5 - ROW_PX / 2)))
    row.append(base)
dur = src.info.get("duration", 80)
conv = [im.convert("RGB").quantize(colors=128, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE) for im in row]
conv[0].save(f"{out}/kmac-hero-badges-12-moving.gif", save_all=True, append_images=conv[1:], duration=dur, loop=0, optimize=True, disposal=1)

# 3. still row PNG: lefts 39 + 202.67*b, top 241, 179 px badges, 2080x580 -> widen by two badges
png = Image.open(f"{LOGO}/kmac-hero-badges-10-accent.png").convert("RGBA")
sp = (1863 - 39) / 9; PW = round(png.width + 2 * sp)
canvas = Image.new("RGBA", (PW, png.height), (0, 0, 0, 0)); canvas.paste(png, (0, 0))
scale = png.width / W                      # 2080 / 1560
px = round(ROW_PX * scale)
for k, n in enumerate(NEW):
    b = 10 + k; cx = 39 + 179 / 2 + sp * b; cy = 241 + 179 / 2
    im = frame(n, STILL_T[n], px, ROW_HALF)   # same viewBox, bigger canvas -> same proportions
    canvas.alpha_composite(im, (round(cx - px / 2), round(cy - px / 2)))
canvas.save(f"{out}/kmac-hero-badges-12-accent.png", optimize=True)
print("row gif", NW, H, "png", PW, png.height)
