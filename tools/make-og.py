#!/usr/bin/env python3
"""Generate assets/img/og-image.png (1200x630 social card) from the FitDIY app icon."""
import sys
from PIL import Image, ImageDraw, ImageFont

ICON = sys.argv[1] if len(sys.argv) > 1 else "icon-src.png"
OUT = sys.argv[2] if len(sys.argv) > 2 else "og-image.png"

W, H = 1200, 630
TOP, BOT = (16, 22, 30), (27, 39, 53)   # icon slate gradient
GREEN = (61, 220, 151)
TEXT = (232, 238, 244)
DIM = (159, 176, 191)

img = Image.new("RGB", (W, H))
for y in range(H):
    t = y / H
    img.paste(tuple(round(a + (b - a) * t) for a, b in zip(TOP, BOT)), (0, y, W, y + 1))
d = ImageDraw.Draw(img)

def font(size, bold=True):
    for path, idx in [("/System/Library/Fonts/HelveticaNeue.ttc", 1 if bold else 0),
                      ("/System/Library/Fonts/Supplemental/Arial Bold.ttf" if bold else "/System/Library/Fonts/Supplemental/Arial.ttf", 0)]:
        try:
            return ImageFont.truetype(path, size, index=idx)
        except OSError:
            continue
    return ImageFont.load_default(size)

# icon with rounded corners
icon = Image.open(ICON).convert("RGB").resize((220, 220), Image.LANCZOS)
mask = Image.new("L", (220, 220), 0)
ImageDraw.Draw(mask).rounded_rectangle([0, 0, 219, 219], radius=48, fill=255)
img.paste(icon, (96, 130), mask)

d.text((370, 150), "FitDIY", font=font(96), fill=TEXT)
d.text((370, 285), "The private, actually-free", font=font(56), fill=GREEN)
d.text((370, 355), "fitness tracker.", font=font(56), fill=GREEN)
d.text((370, 460), "Food, weight trend, lifts, cardio & BJJ — no account,", font=font(30, bold=False), fill=DIM)
d.text((370, 502), "no ads, no subscription, no data collection.", font=font(30, bold=False), fill=DIM)

img.save(OUT, optimize=True)
print("wrote", OUT)
