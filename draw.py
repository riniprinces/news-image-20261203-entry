#!/usr/bin/env python3
"""Render the news-image-20261203 front page: 1024x1024 PNG.
Run: python3 draw.py  ->  writes entry.png in this directory.
Uses Pillow (build environment only). The shipped main.py is a
stdlib-only copier and never imports Pillow.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 229)
INK = (23, 21, 15)
INK2 = (64, 58, 46)
RED = (164, 30, 34)
BLUE = (31, 78, 121)
GOLD = (176, 124, 18)
GREEN = (46, 110, 72)
TEAL = (18, 110, 105)
PURPLE = (94, 66, 130)
GREY = (128, 122, 108)
LINE = (180, 172, 152)
SKY = (214, 226, 235)
NIGHT = (24, 34, 54)

FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size):
    try:
        return ImageFont.truetype(FD + name, size)
    except OSError:
        return ImageFont.truetype(FD + "DejaVuSans.ttf", size)

SERIF_B = lambda s: F("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: F("DejaVuSerif.ttf", s)
SERIF_I = lambda s: F("DejaVuSerif-Italic.ttf", s)
SANS = lambda s: F("DejaVuSans.ttf", s)
SANS_B = lambda s: F("DejaVuSans-Bold.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img, "RGBA")

def wrap(text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def para(text, font, x, y, max_w, fill=INK, leading=None, align="left"):
    lh = leading or int(font.size * 1.18)
    for ln in wrap(text, font, max_w):
        if align == "center":
            d.text((x + (max_w - d.textlength(ln, font=font)) / 2, y), ln, font=font, fill=fill)
        else:
            d.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y

def hline(y, x0=24, x1=1000, w=1, fill=INK):
    d.line([(x0, y), (x1, y)], fill=fill, width=w)

def badge(text, x, y, fill):
    f = SANS_B(10)
    tw = d.textlength(text, font=f)
    d.rounded_rectangle([x, y, x + tw + 12, y + 18], radius=3, fill=fill)
    d.text((x + 6, y + 3), text, font=f, fill=(255, 255, 255))
    return tw + 12

BADGES = {"REPORTED": BLUE, "ONGOING": GOLD, "CLAIM": RED, "NOT ADOPTED": (110, 110, 110)}

# ---------------------------------------------------------------- panels
def panel_nepal(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(203, 216, 226))
    # sky + far peaks
    d.polygon([(x, y + h), (x + w * 0.28, y + h * 0.30), (x + w * 0.55, y + h)], fill=(168, 182, 196))
    d.polygon([(x + w * 0.28, y + h * 0.30), (x + w * 0.40, y + h * 0.52), (x + w * 0.16, y + h * 0.52)], fill=(245, 247, 248))
    d.polygon([(x + w * 0.42, y + h), (x + w * 0.72, y + h * 0.18), (x + w * 1.0, y + h)], fill=(141, 158, 176))
    d.polygon([(x + w * 0.72, y + h * 0.18), (x + w * 0.83, y + h * 0.42), (x + w * 0.61, y + h * 0.42)], fill=(245, 247, 248))
    # valley floor + torrent
    d.rectangle([x, y + h * 0.72, x + w, y + h], fill=(122, 104, 78))
    d.polygon([(x, y + h), (x + w * 0.30, y + h * 0.66), (x + w * 0.55, y + h * 0.70), (x + w * 0.42, y + h)], fill=(88, 120, 148))
    d.polygon([(x + w * 0.30, y + h * 0.66), (x + w * 0.62, y + h * 0.60), (x + w * 0.72, y + h * 0.72), (x + w * 0.55, y + h * 0.70)], fill=(150, 178, 198))
    # houses with red roofs on the banks
    for hx, hy, s in [(0.06, 0.78, 13), (0.16, 0.82, 11), (0.80, 0.80, 12), (0.90, 0.84, 10)]:
        px, py = x + w * hx, y + h * hy
        d.rectangle([px, py, px + s, py + s * 0.7], fill=(238, 232, 214))
        d.polygon([(px - 2, py), (px + s / 2, py - s * 0.55), (px + s + 2, py)], fill=(150, 44, 38))
    # debris streaks in the water
    for i in range(5):
        px = x + w * (0.34 + i * 0.05)
        py = y + h * (0.74 + (i % 2) * 0.08)
        d.line([(px, py), (px + 12, py + 5)], fill=(240, 244, 246), width=2)

def panel_kyiv(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NIGHT)
    for sx, sy in [(0.08, 0.12), (0.22, 0.06), (0.38, 0.16), (0.55, 0.08), (0.71, 0.14), (0.86, 0.07), (0.94, 0.2), (0.47, 0.22)]:
        d.ellipse([x + w * sx, y + h * sy, x + w * sx + 2, y + h * sy + 2], fill=(220, 225, 235))
    # explosion glow
    cx, cy = x + w * 0.62, y + h * 0.55
    for r, a in [(34, 60), (24, 90), (14, 130)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 150, 40, a))
    d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=(255, 220, 130))
    # skyline silhouettes
    base = y + h
    for bx, bw, bh in [(0.00, 0.10, 0.34), (0.10, 0.07, 0.48), (0.18, 0.12, 0.30), (0.30, 0.06, 0.55), (0.72, 0.09, 0.42), (0.82, 0.08, 0.30), (0.91, 0.09, 0.38)]:
        d.rectangle([x + w * bx, base - h * bh, x + w * (bx + bw), base], fill=(12, 17, 30))
        for wy in range(2):
            for wx in range(max(1, int(bw * w / 22))):
                d.rectangle([x + w * bx + 4 + wx * 12, base - h * bh + 6 + wy * 12,
                             x + w * bx + 8 + wx * 12, base - h * bh + 10 + wy * 12], fill=(255, 200, 90))
    # opera house dome
    d.rectangle([x + w * 0.36, base - h * 0.30, x + w * 0.56, base], fill=(40, 48, 70))
    d.pieslice([x + w * 0.42, base - h * 0.52, x + w * 0.50, base - h * 0.26], 180, 360, fill=(70, 90, 120))
    # embassy: pale building with black-red-gold stripe
    ex, ey = x + w * 0.60, base - h * 0.46
    d.rectangle([ex, ey, ex + w * 0.13, base], fill=(226, 220, 204))
    d.rectangle([ex, ey + 8, ex + w * 0.13, ey + 12], fill=(20, 20, 20))
    d.rectangle([ex, ey + 12, ex + w * 0.13, ey + 16], fill=(200, 30, 30))
    d.rectangle([ex, ey + 16, ex + w * 0.13, ey + 20], fill=(220, 180, 40))
    for wy in range(3):
        d.rectangle([ex + 4, ey + 26 + wy * 9, ex + 9, ey + 31 + wy * 9], fill=(60, 60, 60))
    # drone silhouettes
    for dx, dy, s in [(0.15, 0.25, 9), (0.85, 0.30, 8), (0.45, 0.12, 7)]:
        px, py = x + w * dx, y + h * dy
        d.line([(px - s, py - s), (px + s, py + s)], fill=(210, 215, 225), width=2)
        d.line([(px - s, py + s), (px + s, py - s)], fill=(210, 215, 225), width=2)
        d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(210, 215, 225))

def panel_mauritania(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(196, 214, 224))
    d.rectangle([x, y + h * 0.55, x + w, y + h], fill=(52, 102, 138))
    d.rectangle([x, y + h * 0.55, x + w, y + h * 0.62], fill=(120, 165, 190))
    # distant shore
    d.polygon([(x, y + h * 0.55), (x + w * 0.25, y + h * 0.47), (x + w * 0.55, y + h * 0.55)], fill=(196, 178, 140))
    # coast-guard boat
    bx, by = x + w * 0.70, y + h * 0.50
    d.polygon([(bx, by), (bx + 52, by), (bx + 44, by + 12), (bx + 6, by + 12)], fill=(240, 240, 238))
    d.rectangle([bx + 10, by - 10, bx + 28, by], fill=(240, 240, 238))
    d.rectangle([bx, by + 4, bx + 52, by + 7], fill=(230, 90, 30))
    # capsized pirogue, hull up
    px, py = x + w * 0.30, y + h * 0.72
    d.pieslice([px - 52, py - 30, px + 52, py + 30], 180, 360, fill=(122, 82, 48))
    d.rectangle([px - 52, py - 4, px + 52, py + 3], fill=(96, 62, 34))
    d.arc([px - 58, py - 6, px - 30, py + 14], 200, 340, fill=(240, 246, 248), width=2)
    d.arc([px + 30, py - 6, px + 58, py + 14], 200, 340, fill=(240, 246, 248), width=2)
    # figures clinging on
    for fx in [-34, -14, 8, 28]:
        d.ellipse([px + fx - 4, py - 16, px + fx + 4, py - 8], fill=(60, 42, 30))
        d.rectangle([px + fx - 4, py - 8, px + fx + 4, py - 1], fill=(200, 70, 50))
    # waves
    for i, wy in enumerate([0.62, 0.74, 0.86, 0.95]):
        yy = y + h * wy
        for k in range(6):
            xx = x + 8 + k * 52 + (i % 2) * 20
            d.arc([xx, yy, xx + 34, yy + 12], 180, 360, fill=(225, 238, 244), width=2)
    # gulls
    for gx, gy in [(0.12, 0.16), (0.2, 0.22), (0.55, 0.12)]:
        px, py = x + w * gx, y + h * gy
        d.arc([px - 6, py - 4, px, py + 4], 200, 340, fill=(70, 80, 90), width=2)
        d.arc([px, py - 4, px + 6, py + 4], 200, 340, fill=(70, 80, 90), width=2)

# --- small mid-grid panels (188 x 58) ---
def mp_gaza(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(176, 184, 192))
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(120, 110, 92))
    for tx in [0.06, 0.30, 0.54, 0.76]:
        px = x + w * tx
        d.polygon([(px, y + h * 0.62), (px + w * 0.10, y + h * 0.28), (px + w * 0.20, y + h * 0.62)], fill=(238, 236, 228))
        d.line([(px + w * 0.10, y + h * 0.28), (px + w * 0.10, y + h * 0.62)], fill=(160, 155, 140), width=1)
    for i in range(14):
        rx = x + 6 + (i * 37) % int(w - 12)
        ry = y + 4 + (i * 13) % int(h * 0.5)
        d.line([(rx, ry), (rx - 3, ry + 9)], fill=(120, 135, 150), width=1)

def mp_india(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 214, 178))
    d.rectangle([x, y + h * 0.78, x + w, y + h], fill=(150, 120, 82))
    d.rectangle([x + w * 0.20, y + h * 0.34, x + w * 0.80, y + h * 0.78], fill=(196, 164, 118))
    d.pieslice([x + w * 0.42, y + h * 0.06, x + w * 0.58, y + h * 0.40], 180, 360, fill=(170, 134, 88))
    for cx in [0.26, 0.38, 0.50, 0.62, 0.74]:
        d.rectangle([x + w * cx - 3, y + h * 0.44, x + w * cx + 3, y + h * 0.78], fill=(238, 228, 200))

def mp_epstein(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(206, 216, 226))
    d.rectangle([x, y + h * 0.72, x + w, y + h], fill=(120, 130, 120))
    d.rectangle([x + w * 0.30, y + h * 0.42, x + w * 0.70, y + h * 0.72], fill=(240, 240, 236))
    d.pieslice([x + w * 0.43, y + h * 0.10, x + w * 0.57, y + h * 0.44], 180, 360, fill=(240, 240, 236))
    d.rectangle([x + w * 0.44, y + h * 0.42, x + w * 0.56, y + h * 0.52], fill=(180, 30, 30))
    for lx in [0.36, 0.44, 0.52, 0.60]:
        d.line([(x + w * lx, y + h * 0.56), (x + w * lx, y + h * 0.68)], fill=(90, 90, 90), width=1)

def mp_riyadh(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(28, 38, 62))
    for sx, sy in [(0.1, 0.15), (0.3, 0.08), (0.6, 0.18), (0.85, 0.1)]:
        d.ellipse([x + w * sx, y + h * sy, x + w * sx + 2, y + h * sy + 2], fill=(220, 225, 235))
    # missile streak
    d.line([(x + w * 0.78, y + h * 0.10), (x + w * 0.55, y + h * 0.42)], fill=(255, 200, 90), width=2)
    d.ellipse([x + w * 0.53, y + h * 0.40, x + w * 0.57, y + h * 0.44], fill=(255, 220, 130))
    for bx, bw, bh in [(0.04, 0.10, 0.5), (0.16, 0.08, 0.68), (0.26, 0.12, 0.42), (0.62, 0.09, 0.58), (0.73, 0.10, 0.36), (0.85, 0.11, 0.48)]:
        d.rectangle([x + w * bx, y + h - h * bh, x + w * (bx + bw), y + h], fill=(10, 14, 26))
        for wy in range(2):
            d.rectangle([x + w * bx + 3, y + h - h * bh + 5 + wy * 10, x + w * bx + 7, y + h - h * bh + 9 + wy * 10], fill=(255, 210, 110))

def mp_budget(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 52, 38))
    for i, bh in enumerate([0.30, 0.45, 0.38, 0.60, 0.52]):
        bx = x + 14 + i * 26
        d.rectangle([bx, y + h - 8 - h * bh, bx + 18, y + h - 8], fill=(90, 160, 110))
    _t = "$1.5tn"
    d.text((x + w - 4 - d.textlength(_t, font=SANS_B(16)), y + 8), _t, font=SANS_B(16), fill=(255, 220, 110))

def mp_nvidia(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(18, 40, 26))
    cx, cy = x + w * 0.5, y + h * 0.52
    d.rectangle([cx - 26, cy - 20, cx + 26, cy + 20], fill=(30, 90, 50), outline=(120, 200, 130), width=2)
    d.rectangle([cx - 12, cy - 9, cx + 12, cy + 9], fill=(120, 200, 130))
    for i in range(5):
        px = cx - 20 + i * 10
        d.line([(px, cy - 20), (px, cy - 28)], fill=(160, 210, 160), width=2)
        d.line([(px, cy + 20), (px, cy + 28)], fill=(160, 210, 160), width=2)
    d.text((x + 8, y + 4), "AI CHIPS", font=SANS_B(9), fill=(180, 220, 180))

def mp_oxford(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 228, 200))
    d.polygon([(x + w * 0.14, y + h * 0.78), (x + w * 0.50, y + h * 0.55), (x + w * 0.50, y + h * 0.80), (x + w * 0.14, y + h * 0.92)], fill=(250, 248, 240), outline=(90, 70, 40))
    d.polygon([(x + w * 0.86, y + h * 0.78), (x + w * 0.50, y + h * 0.55), (x + w * 0.50, y + h * 0.80), (x + w * 0.86, y + h * 0.92)], fill=(242, 238, 224), outline=(90, 70, 40))
    for i in range(3):
        d.line([(x + w * 0.20, y + h * (0.66 + i * 0.07)), (x + w * 0.45, y + h * (0.60 + i * 0.07))], fill=(120, 110, 95), width=1)
        d.line([(x + w * 0.55, y + h * (0.60 + i * 0.07)), (x + w * 0.80, y + h * (0.66 + i * 0.07))], fill=(120, 110, 95), width=1)
    d.text((x + w * 0.60, y + 4), "WORD OF", font=SANS_B(9), fill=(120, 40, 40))
    d.text((x + w * 0.60, y + 15), "THE YEAR", font=SANS_B(9), fill=(120, 40, 40))

def mp_scotus(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(222, 222, 216))
    d.polygon([(x + w * 0.30, y + h * 0.22), (x + w * 0.50, y + h * 0.06), (x + w * 0.70, y + h * 0.22)], fill=(240, 240, 234))
    d.rectangle([x + w * 0.28, y + h * 0.22, x + w * 0.72, y + h * 0.30], fill=(240, 240, 234))
    for cx in [0.32, 0.42, 0.52, 0.62]:
        d.rectangle([x + w * cx - 4, y + h * 0.30, x + w * cx + 4, y + h * 0.72], fill=(250, 250, 246))
    d.rectangle([x + w * 0.24, y + h * 0.72, x + w * 0.76, y + h * 0.80], fill=(235, 235, 228))
    d.rectangle([x, y + h * 0.86, x + w, y + h], fill=(140, 140, 130))

def mp_israel(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 226, 238))
    d.rectangle([x, y + h * 0.72, x + w, y + h], fill=(150, 160, 140))
    d.rectangle([x + w * 0.22, y + h * 0.30, x + w * 0.78, y + h * 0.72], fill=(232, 228, 214))
    d.rectangle([x + w * 0.22, y + h * 0.30, x + w * 0.78, y + h * 0.38], fill=(200, 196, 178))
    for cx in [0.30, 0.42, 0.54, 0.66]:
        d.rectangle([x + w * cx - 3, y + h * 0.40, x + w * cx + 3, y + h * 0.72], fill=(250, 248, 240))
    # flag
    fx, fy = x + w * 0.82, y + h * 0.18
    d.line([(fx, fy), (fx, fy + 26)], fill=(60, 60, 60), width=2)
    d.polygon([(fx + 2, fy), (fx + 26, fy + 5), (fx + 2, fy + 12)], fill=(250, 250, 250))
    d.line([(fx + 4, fy + 2), (fx + 22, fy + 5)], fill=(40, 80, 160), width=2)
    d.line([(fx + 4, fy + 10), (fx + 22, fy + 7)], fill=(40, 80, 160), width=2)

def mp_gambia(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 232, 204))
    d.rectangle([x, y + h * 0.74, x + w, y + h], fill=(170, 140, 90))
    # bowl of marbles
    d.pieslice([x + w * 0.28, y + h * 0.42, x + w * 0.72, y + h * 0.95], 0, 180, fill=(120, 70, 40))
    cols = [(200, 40, 40), (40, 90, 180), (40, 150, 80), (230, 180, 40), (150, 60, 160), (240, 120, 40)]
    for i, c in enumerate(cols):
        mx = x + w * (0.33 + i * 0.068)
        my = y + h * (0.42 + (i % 2) * 0.05)
        d.ellipse([mx - 7, my - 7, mx + 7, my + 7], fill=c, outline=(255, 255, 255), width=1)
    d.text((x + 8, y + 4), "VOTE WITH", font=SANS_B(9), fill=(120, 70, 30))
    d.text((x + 8, y + 15), "MARBLES", font=SANS_B(9), fill=(120, 70, 30))

# ============================================================ MASTHEAD
hline(8, w=3)
hline(13, w=1)
d.text((24, 20), "No. 337", font=SANS(10), fill=INK2)
d.text((1000 - d.textlength("EST. 2026  •  MAKE.FUN", font=SANS(10)), 20),
       "EST. 2026  •  MAKE.FUN", font=SANS(10), fill=INK2)
title = "THE WORLD"
d.text(((W - d.textlength(title, font=SERIF_B(50))) / 2, 14), title, font=SERIF_B(50), fill=INK)
d.text(((W - d.textlength("THURSDAY  3  DECEMBER  2026", font=SERIF_B(19))) / 2, 70),
       "THURSDAY  3  DECEMBER  2026", font=SERIF_B(19), fill=RED)
hline(96, w=2)
tag = "31 STORIES  •  NEPAL'S TOLL 5,366  •  KYIV HIT, 25 DEAD  •  224 LOST OFF MAURITANIA"
d.text(((W - d.textlength(tag, font=SANS_B(11))) / 2, 102), tag, font=SANS_B(11), fill=INK)
hline(120, w=1)

# ============================================================ BIG NUMBERS
stats = [
    ("5,366", "NEPAL FLOOD TOLL, DEAD"),
    ("224", "DEAD OFF MAURITANIA"),
    ("25", "KILLED ACROSS UKRAINE"),
    ("20,000", "GAZA SHELTERS FLOODED"),
    ("$95.43", "BRENT CRUDE, $ / BARREL"),
]
sx = 24
for num, lab in stats:
    cx = sx + 97
    d.text((cx - d.textlength(num, font=SERIF_B(26)) / 2, 128), num, font=SERIF_B(26), fill=INK)
    d.text((cx - d.textlength(lab, font=SANS_B(8)) / 2, 160), lab, font=SANS_B(8), fill=INK2)
    sx += 195
    if sx < 1000:
        d.line([(sx, 130), (sx, 168)], fill=LINE, width=1)
hline(174, w=1)

# ============================================================ REGION STRIP
d.text((24, 182), "WHERE THE NEWS FELL —", font=SANS_B(10), fill=INK2)
regions = [("EUROPE", "10", RED), ("MIDDLE EAST", "7", GOLD), ("AMERICAS", "6", BLUE),
           ("AFRICA", "4", GREEN), ("ASIA", "3", PURPLE), ("OCEANIA", "1", TEAL)]
rx = 24 + d.textlength("WHERE THE NEWS FELL —  ", font=SANS_B(10)) + 8
for name, n, col in regions:
    f1, f2 = SANS_B(10), SANS_B(12)
    tw = d.textlength(name, font=f1) + d.textlength(n, font=f2) + 22
    d.rounded_rectangle([rx, 180, rx + tw, 200], radius=3, fill=col)
    d.text((rx + 7, 183), name, font=f1, fill=(255, 255, 255))
    d.text((rx + 7 + d.textlength(name, font=f1) + 5, 182), n, font=f2, fill=(255, 255, 255))
    rx += tw + 8

# ============================================================ TIMELINE (UTC)
d.text((24, 208), "THE DAY IN UTC —", font=SANS_B(10), fill=INK2)
events = [
    (5.25, "05:01 KYIV 25 DEAD  •  05:19 NEPAL 5,366  •  05:24 MAURITANIA 224", -28, 140),
    (9.28, "09:17  RAJYA SABHA PASSES BILLS", -16, None),
]
tl_x0, tl_x1, tl_y = 24, 1000, 226
for hh in range(0, 25, 4):
    ex = tl_x0 + (tl_x1 - tl_x0) * hh / 24
    d.line([(ex, tl_y - 4), (ex, tl_y + 4)], fill=INK2, width=1)
    lab = f"{hh:02d}:00"
    d.text((ex - d.textlength(lab, font=SANS(8)) / 2, tl_y + 6), lab, font=SANS(8), fill=INK2)
d.line([(tl_x0, tl_y), (tl_x1, tl_y)], fill=INK, width=1)
for hh, lab, dy, lx in events:
    ex = tl_x0 + (tl_x1 - tl_x0) * hh / 24
    d.ellipse([ex - 4, tl_y - 4, ex + 4, tl_y + 4], fill=RED, outline=(255, 255, 255), width=1)
    tx = lx if lx is not None else max(24, min(1000 - d.textlength(lab, font=SANS(8)), ex - d.textlength(lab, font=SANS(8)) / 2))
    d.text((tx, tl_y + dy), lab, font=SANS(8), fill=INK)
hline(242, w=2)

# ============================================================ LEADS
d.text((24, 250), "THE DAY'S THREE BIG STORIES", font=SANS_B(11), fill=RED)
leads = [
    dict(kicker="NEPAL  •  SOUTH ASIA", badge="REPORTED", panel=panel_nepal,
         head="Nepal declares 3,915 flood missing dead — toll now 5,366",
         deck="Three months after a glacier collapsed on the border, families can at last claim death certificates."),
    dict(kicker="UKRAINE  •  EUROPE", badge="REPORTED", panel=panel_kyiv,
         head="Russian strikes kill 25 across Ukraine; German embassy hit",
         deck="Drones struck Kyiv's historic centre, damaging the German embassy and the Opera. Berlin condemns it; 90 hurt."),
    dict(kicker="WEST AFRICA  •  ATLANTIC", badge="REPORTED", panel=panel_mauritania,
         head="224 dead as migrant boat capsizes off Mauritania",
         deck="A pirogue carrying 395 people from Senegal overturned near Nouadhibou. Only 171 survived."),
]
lx = 24
for i, L in enumerate(leads):
    lw = 315
    d.rectangle([lx, 268, lx + lw, 398], outline=INK, width=1)
    L["panel"](lx + 1, 269, lw - 2, 128)
    badge(L["badge"], lx + 8, 276, BADGES[L["badge"]])
    d.text((lx + lw - 26, 276), str(i + 1), font=SERIF_B(20), fill=(255, 255, 255))
    y = 406
    d.text((lx, y), L["kicker"], font=SANS_B(9), fill=RED)
    y = para(L["head"], SERIF_B(16), lx, y + 15, lw, leading=19)
    para(L["deck"], SANS(10), lx, y + 2, lw, fill=INK2, leading=13)
    lx += 315 + 15

# ============================================================ MID GRID
hline(500, w=2)
d.text((24, 508), "THE WORLD IN BRIEF", font=SANS_B(11), fill=RED)
mid = [
    ("GAZA  •  MIDDLE EAST", "ONGOING", mp_gaza,
     "Storm floods 20,000 Gaza shelters; child, 5, killed",
     "A storm swamps tents housing the displaced."),
    ("INDIA  •  SOUTH ASIA", "REPORTED", mp_india,
     "India passes delimitation and women's reservation bills",
     "Seats up 50%; a third reserved for women."),
    ("UNITED STATES", "ONGOING", mp_epstein,
     "Epstein files bill II heads to Trump's desk",
     "Survivors, states could sue the Justice Dept."),
    ("SAUDI ARABIA", "REPORTED", mp_riyadh,
     "Houthi missile debris over Riyadh wounds four",
     "Four people hurt, officials say."),
    ("UNITED STATES", "CLAIM", mp_budget,
     "Trump urges $1.5 trillion military budget",
     "Spending must match China, president says."),
    ("UNITED STATES  •  TECH", "REPORTED", mp_nvidia,
     "Huang admits Nvidia chips reached China",
     "Chips were diverted despite export controls."),
    ("BRITAIN  •  LANGUAGE", "REPORTED", mp_oxford,
     "Oxford Word of the Year: “slopaganda”",
     "Synthetic sludge floods the web in 2026."),
    ("UNITED STATES  •  LAW", "ONGOING", mp_scotus,
     "Supreme Court weighs challenge to AR-15 bans",
     "A ruling could redraw assault-weapon law."),
    ("ISRAEL  •  POLITICS", "CLAIM", mp_israel,
     "Eisenkot close to forming a government without Netanyahu",
     "A deal is near after a key agreement."),
    ("THE GAMBIA  •  AFRICA", "ONGOING", mp_gambia,
     "Gambia votes Saturday — with marbles, not ballots",
     "Marbles into drums: an old voting ritual."),
]
mx0, my0 = 24, 528
cw, gap = 188, 9
for idx, (kick, bd, fn, head, deck) in enumerate(mid):
    col, row = idx % 5, idx // 5
    x = mx0 + col * (cw + gap)
    y = my0 + row * 116
    d.rectangle([x, y, x + cw, y + 52], outline=INK, width=1)
    fn(x + 1, y + 1, cw - 2, 50)
    badge(bd, x + 5, y + 5, BADGES[bd])
    yy = y + 58
    d.text((x, yy), kick, font=SANS_B(7), fill=RED)
    yy = para(head, SERIF_B(10), x, yy + 10, cw, leading=11)
    para(deck, SANS(8), x, yy + 1, cw, fill=INK2, leading=9)

# ============================================================ MAP + ALSO
hline(756, w=2)
d.text((24, 764), "THE MAP — WHERE IT HAPPENED", font=SANS_B(11), fill=RED)
d.text((576, 764), "AND THE REST", font=SANS_B(11), fill=RED)

NA = [(-168,66),(-140,70),(-125,71),(-110,68),(-95,69),(-85,66),(-80,73),(-70,62),(-60,55),(-55,47),(-65,44),(-75,40),(-76,35),(-80,32),(-81,26),(-84,30),(-90,29),(-97,26),(-105,22),(-110,24),(-115,30),(-120,34),(-125,40),(-125,49),(-130,55),(-140,60),(-155,58),(-165,60)]
SA = [(-80,9),(-77,4),(-80,-3),(-81,-6),(-77,-12),(-72,-18),(-70,-23),(-70,-30),(-72,-37),(-73,-44),(-70,-50),(-66,-55),(-68,-52),(-62,-45),(-58,-38),(-52,-32),(-48,-28),(-41,-23),(-35,-9),(-35,-6),(-40,-3),(-44,-2),(-50,0),(-52,4),(-58,6),(-62,9),(-68,11),(-72,12),(-76,10)]
AF = [(-6,35),(0,36),(10,37),(11,34),(20,32),(30,31),(32,31),(35,28),(37,22),(39,18),(43,12),(48,11),(51,10),(46,5),(41,0),(40,-5),(40,-12),(36,-18),(33,-26),(28,-33),(20,-35),(17,-29),(15,-22),(12,-12),(9,-1),(9,4),(-8,5),(-13,8),(-17,12),(-17,15),(-16,20),(-15,25),(-10,30)]
EU = [(-10,36),(-9,38),(-9,43),(-2,44),(-1,46),(-4,48),(-2,50),(0,51),(3,53),(5,55),(8,57),(10,59),(5,60),(5,62),(10,64),(13,66),(18,69),(25,71),(30,70),(35,68),(40,68),(45,68),(55,69),(60,69),(68,73),(75,73),(80,73),(90,75),(100,77),(110,76),(120,73),(130,72),(140,72),(150,70),(160,69),(170,66),(178,65),(178,62),(170,60),(162,56),(158,52),(156,50),(150,45),(142,42),(140,38),(135,35),(130,33),(127,35),(126,38),(122,40),(120,35),(118,30),(115,23),(110,20),(108,15),(105,10),(103,8),(100,6),(98,10),(95,15),(92,21),(89,22),(86,20),(82,17),(80,13),(77,8),(75,12),(72,20),(68,23),(66,25),(62,25),(58,26),(56,27),(54,26),(52,25),(50,29),(48,30),(50,29),(55,26),(58,24),(59,22),(57,18),(52,15),(48,14),(44,13),(42,15),(40,18),(38,22),(36,28),(34,28),(36,36),(33,36),(30,36),(27,37),(26,38),(23,36),(22,37),(19,40),(18,40),(15,44),(12,45),(8,44),(3,43),(0,40),(-2,37),(-6,36)]
AU = [(113,-22),(114,-30),(115,-33),(118,-35),(124,-33),(129,-32),(132,-32),(135,-35),(138,-35),(140,-38),(145,-38),(150,-37),(153,-32),(153,-27),(150,-23),(146,-19),(142,-15),(142,-11),(137,-12),(135,-12),(132,-11),(130,-13),(126,-14),(122,-17),(118,-20)]
UK = [(-5,50),(-3,53),(-5,56),(-3,58),(-1,57),(0,53),(1,51)]
JP = [(130,31),(132,33),(135,34),(137,35),(139,37),(141,39),(141,41),(142,44),(144,44),(143,42),(141,39),(139,36),(137,34),(135,33),(132,32)]
CONTINENTS = [NA, SA, AF, EU, AU, UK, JP]

def inside(lon, lat, poly):
    n = len(poly)
    j = n - 1
    ok = False
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if ((yi > lat) != (yj > lat)) and (lon < (xj - xi) * (lat - yi) / (yj - yi) + xi):
            ok = not ok
        j = i
    return ok

map_x, map_y, map_w, map_h = 24, 786, 536, 146
d.rectangle([map_x, map_y, map_x + map_w, map_y + map_h], fill=(232, 236, 240), outline=INK, width=1)
def proj(lon, lat):
    px = map_x + 6 + (lon + 180) / 360 * (map_w - 12)
    py = map_y + 4 + (75 - lat) / 130 * (map_h - 8)
    return px, py
step = 6.5
yy = map_y + 6
while yy < map_y + map_h - 16:
    xx = map_x + 6
    while xx < map_x + map_w - 4:
        lon = (xx - map_x - 6) / (map_w - 12) * 360 - 180
        lat = 75 - (yy - map_y - 4) / (map_h - 8) * 130
        if any(inside(lon, lat, p) for p in CONTINENTS):
            d.ellipse([xx - 1.4, yy - 1.4, xx + 1.4, yy + 1.4], fill=(110, 118, 128))
        xx += step
    yy += step
pins = [
    ("1", 85.3, 27.7), ("2", 30.5, 50.4), ("3", -17.0, 20.9), ("4", 34.5, 31.5),
    ("5", 77.2, 28.6), ("6", -77.0, 38.9), ("7", 46.7, 24.7), ("8", -1.3, 51.8),
    ("9", -16.6, 13.5), ("10", 10.7, 59.9),
]
for num, lon, lat in pins:
    px, py = proj(lon, lat)
    d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=(255, 255, 255), width=1)
    f = SANS_B(8 if len(num) == 1 else 7)
    d.text((px - d.textlength(num, font=f) / 2, py - 6), num, font=f, fill=(255, 255, 255))
d.text((map_x + 4, map_y + map_h - 13), "1 KATHMANDU  2 KYIV  3 NOUADHIBOU  4 GAZA  5 DELHI  6 WASHINGTON  7 RIYADH  8 OXFORD  9 BANJUL  10 OSLO",
       font=SANS(7), fill=INK2)

# --- ALSO list, two columns of 9 ---
also = [
    "China air patrols as Japan tensions rise",
    "UAE quits Sudan peace group",
    "Iran vows to break US blockade",
    "Russian petrol output falls 24%",
    "PNG rejects Bougainville independence",
    "US defines ultra-processed foods",
    "NATO aid to Ukraine reaches €67bn",
    "Slovakia evacuates Roma settlement",
    "350+ killed in eastern DR Congo",
    "41 elephants die in Botswana drought",
    "Denmark–France strike nuclear deal",
    "EU boards first ‘shadow fleet’ tanker",
    "Russian spy plane downed, Poland says",
    "UK sanctions target Russia's Starlink rival",
    "US private hiring climbed again — ADP",
    "Brent tops $95 on Hormuz attacks",
    "Trump opens Syria to US military aid",
    "Norway ousts Nobel Peace Prize chair",
]
for k, txt in enumerate(also):
    n = 14 + k
    colx = 576 if k < 9 else 792
    ay = 786 + (k % 9) * 16.5
    d.text((colx, ay), f"{n}.", font=SANS_B(9), fill=RED)
    d.text((colx + 22, ay), txt, font=SANS(8), fill=INK)

# ============================================================ DATE CHECK + FOOTER
hline(944, w=1)
d.text((24, 952), "DATE CHECK — NOT 3 DECEMBER, SO NOT IN THE COUNT:", font=SANS_B(9), fill=RED)
dc = ("Warren Buffett died Tue 2 Dec, aged 96  •  Kim Jong Un's first state visit to China (first reported 2 Dec)  •  "
      "Rubio: Ukraine war could spread (2 Dec)  •  UN famine warning, Horn of Africa (2 Dec)  •  "
      "Pentagon: China tested a space weapon (2 Dec)  •  Gukesh–Sindarov, game 7 drawn (2 Dec)  •  Sánchez steps down in Spain (earlier this week)")
para(dc, SANS(9), 24, 966, 976, fill=INK2, leading=11)
foot = "Compiled from wire and press reports of 3 December 2026  •  All times UTC  •  One image, 31 stories"
d.text(((W - d.textlength(foot, font=SANS(9))) / 2, 1000), foot, font=SANS(9), fill=INK2)

img.save("entry.png", optimize=True)
print("saved entry.png")
import os
print("bytes:", os.path.getsize("entry.png"))
