#!/usr/bin/env python3
"""make_og.py — og.png 1200x630 for Ortaya Coffee & Matcha demo host (t_de42ab8f, 2026-12-02).
Lane painter pattern (pho-mai-mai lineage): hard text column (measured lines end
<= TEXT_RIGHT), art geometry >= ART_LEFT, asserted before save."""
import os, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "public", "og.png")
W, H = 1200, 630
TEXT_RIGHT = 742
ART_LEFT = 780
fails = []

BASE_HI = (34, 44, 27)    # deep matcha-black
BASE_LO = (14, 19, 11)
CREAM = (244, 239, 227)
MATCHA = (143, 174, 106)
MATCHA_LIT = (181, 205, 144)
BRASS = (179, 137, 60)
BRASS_LIT = (217, 183, 106)
MUTED = (169, 178, 150)

def F(size, bold=False):
    for cand in (
        "/System/Library/Fonts/Supplemental/Avenir Next Heavy.ttc" if bold else "/System/Library/Fonts/Supplemental/Avenir Next.ttc",
        "/System/Library/Fonts/Supplemental/Arial Black.ttf" if bold else "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
    ):
        if os.path.exists(cand):
            try:
                return ImageFont.truetype(cand, size, index=(2 if bold else 0) if "Avenir" in cand else 0)
            except Exception:
                continue
    return ImageFont.load_default()

def SERIF(size):
    for cand in (
        "/System/Library/Fonts/Supplemental/Times New Roman Bold.ttf" if size >= 40 else "/System/Library/Fonts/Supplemental/Times New Roman.ttf",
        "/System/Library/Fonts/Times.ttc",
    ):
        if cand and os.path.exists(cand):
            try:
                return ImageFont.truetype(cand, size, index=0)
            except Exception:
                continue
    return ImageFont.load_default()

img = Image.new("RGB", (W, H))
d = ImageDraw.Draw(img)
for y in range(H):
    t = y / H
    r = int(BASE_HI[0] + (BASE_LO[0] - BASE_HI[0]) * t)
    g = int(BASE_HI[1] + (BASE_LO[1] - BASE_HI[1]) * t)
    b = int(BASE_HI[2] + (BASE_LO[2] - BASE_HI[2]) * t)
    d.line([(0, y), (W, y)], fill=(r, g, b))
# brass rules top + bottom
d.rectangle([0, 0, W, 10], fill=BRASS_LIT)
d.rectangle([0, H - 10, W, H], fill=BRASS)

# art: matcha bowl from above + whisk + steam, right column
cx, cy, R = 990, 330, 170
d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=CREAM, outline=MATCHA, width=8)
Ri = 135
d.ellipse([cx - Ri, cy - Ri, cx + Ri, cy + Ri], fill=MATCHA, outline=(39, 71, 34), width=4)
# foam arcs
d.arc([cx - Ri + 14, cy - 60, cx + Ri - 14, cy + 30], start=200, end=340, fill=MATCHA_LIT, width=7)
d.arc([cx - Ri + 24, cy + 20, cx + Ri - 24, cy + 100], start=20, end=160, fill=CREAM, width=6)
# whisk ring + spokes + handle
wr = 34
d.ellipse([cx - wr, cy - wr, cx + wr, cy + wr], outline=BRASS_LIT, width=4)
import math
for a in range(0, 360, 45):
    x1 = cx + (wr - 8) * math.cos(math.radians(a)); y1 = cy + (wr - 8) * math.sin(math.radians(a))
    x2 = cx + 10 * math.cos(math.radians(a)); y2 = cy + 10 * math.sin(math.radians(a))
    d.line([(x1, y1), (x2, y2)], fill=(125, 106, 55), width=3)
d.line([(cx + 24, cy - 24), (cx + 108, cy - 108)], fill=(39, 71, 34), width=13)
# steam curves
for (sx, col, w) in [(cx - 130, MATCHA_LIT, 7), (cx - 95, (90, 120, 70), 6)]:
    pts = []
    for i in range(7):
        pts.append((sx + (14 if i % 2 else -14), cy - R - 12 - i * 18))
    d.line(pts, fill=col, width=w, joint="curve")
if cy - R - 12 - 6 * 18 < 30: fails.append("steam clipped top")
# powder dots
for (px, py) in [(cx - 170, cy + 150), (cx - 195, cy + 120), (cx + 160, cy + 150), (cx + 185, cy + 120)]:
    d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=MATCHA)
if cx - R < ART_LEFT: fails.append("bowl crosses TEXT_RIGHT")
if cx + R > W - 20: fails.append("bowl clipped right")

# text column
x = 72
def line(y, font, text, col, max_right):
    bb = d.textbbox((x, y), text, font=font)
    if bb[2] > max_right: fails.append(f"line past TEXT_RIGHT: {text!r} ({bb[2]}px)")
    d.text((x, y), text, font=font, fill=col)
    return bb

k = line(64, F(24, True), "COFFEE  ·  MATCHA  ·  PASTRIES", MATCHA_LIT, TEXT_RIGHT)
line(118, SERIF(96), "Ortaya", CREAM, TEXT_RIGHT)
line(228, SERIF(42), "Coffee & Matcha", CREAM, TEXT_RIGHT)
line(300, F(26, True), "Inside the 1915 First National Bank building", BRASS_LIT, TEXT_RIGHT)
line(344, F(26, True), "Downtown McKinney, Texas", BRASS_LIT, TEXT_RIGHT)
line(428, F(23), "Open daily 7 a.m.–7 p.m. · 110 N Tennessee St", MUTED, TEXT_RIGHT)
line(466, F(23), "(832) 807-8712", MUTED, TEXT_RIGHT)

os.makedirs(os.path.dirname(OUT), exist_ok=True)
img.save(OUT, "PNG", optimize=True)
print("wrote", OUT, os.path.getsize(OUT), "B")
if fails:
    print("FAILS:"); [print(" -", f) for f in fails]; sys.exit(1)
print("paint asserts OK")
