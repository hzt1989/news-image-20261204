#!/usr/bin/env python3
"""Generate entry.png for news-image-20261204.

Newspaper front-page infographic: six verified stories from
Friday 4 December 2026. Deterministic output (fixed layout, no
randomness, no timestamps inside the image).
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
M = 34  # outer margin
FONT_DIR = "/usr/share/fonts/truetype/noto"

SERIF_BLACK = os.path.join(FONT_DIR, "NotoSerif-Black.ttf")
SANS_BLACK = os.path.join(FONT_DIR, "NotoSans-Black.ttf")
SANS_BOLD = os.path.join(FONT_DIR, "NotoSans-Bold.ttf")
SANS = os.path.join(FONT_DIR, "NotoSans-Regular.ttf")
SANS_SEMI = os.path.join(FONT_DIR, "NotoSans-SemiBold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def starburst(d, cx, cy, r_out, r_in, n, fill):
    pts = []
    for i in range(2 * n):
        r = r_out if i % 2 == 0 else r_in
        a = math.pi * i / n - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=fill)


def draw_icon(d, kind, x, y, w, h):
    """Draw a flat pictogram inside box (x, y, w, h)."""
    cx, cy = x + w // 2, y + h // 2
    if kind == "kyiv":
        # Kyiv skyline under a blast, blue and yellow
        base = y + h - 10
        for bx, bw, bh in [(x + 6, 24, 30), (x + 34, 18, 44), (x + 56, 22, 26)]:
            d.rectangle([bx, base - bh, bx + bw, base], fill="#2f5d8a")
        d.rectangle([x + 84, base - 36, x + 106, base], fill="#2f5d8a")
        d.rectangle([x + 84, base - 36, x + 106, base - 24], fill="#f2c200")
        starburst(d, cx + 8, cy - 14, 24, 10, 8, "#f2b705")
        starburst(d, cx + 8, cy - 14, 13, 5, 8, "#e4572e")
        d.rectangle([x + w - 40, base - 22, x + w - 14, base], fill="#f2c200")
        d.rectangle([x + w - 40, base - 22, x + w - 14, base - 11], fill="#2f6fb2")
    elif kind == "venezuela":
        # Venezuelan flag: yellow, blue, red bands with a star arc
        d.rectangle([x + 12, y + 10, x + w - 12, y + 30], fill="#fcd116")
        d.rectangle([x + 12, y + 30, x + w - 12, y + 50], fill="#003893")
        d.rectangle([x + 12, y + 50, x + w - 12, y + 70], fill="#ce1126")
        for i in range(4):
            a = math.pi * (0.25 + i * 0.1667)
            sx = cx + 34 * math.cos(a + math.pi)
            sy = y + 40 + 8 * math.sin(a)
            starburst(d, sx, sy, 6, 2, 5, "#ffffff")
        # crowd: row of heads below the flag
        for i in range(5):
            hx = x + 22 + i * 34
            d.ellipse([hx, y + h - 18, hx + 16, y + h - 2], fill="#5a4632")
    elif kind == "serbia":
        # ballot box crossed out: the boycott
        d.rectangle([cx - 34, cy - 8, cx + 34, cy + 32], fill="#ffffff", outline="#333333", width=3)
        d.rectangle([cx - 38, cy - 16, cx + 38, cy - 8], fill="#c0392b")
        d.rectangle([cx - 8, cy - 22, cx + 8, cy - 16], fill="#333333")
        d.line([cx - 26, cy - 2, cx + 26, cy + 26], fill="#c0392b", width=7)
        d.line([cx + 26, cy - 2, cx - 26, cy + 26], fill="#c0392b", width=7)
    elif kind == "nobel":
        # gold peace medal on a ribbon
        d.polygon([(cx - 16, y + 4), (cx + 16, y + 4), (cx + 24, y + 28), (cx - 24, y + 28)], fill="#1f3a93")
        d.polygon([(cx - 16, y + 4), (cx + 16, y + 4), (cx + 24, y + 28), (cx - 24, y + 28)], outline="#ffffff")
        d.ellipse([cx - 26, cy - 2, cx + 26, cy + 42], fill="#d4af37", outline="#8a6d1b", width=3)
        d.ellipse([cx - 18, cy + 6, cx + 18, cy + 34], outline="#8a6d1b", width=2)
        f = font(SANS_BLACK, 24)
        d.text((cx, cy + 20), "N", font=f, fill="#8a6d1b", anchor="mm")
    elif kind == "eu":
        # EU circle of stars on blue, with a small arrow in
        d.ellipse([cx - 34, cy - 34, cx + 34, cy + 34], fill="#003399")
        for i in range(12):
            a = 2 * math.pi * i / 12 - math.pi / 2
            sx = cx + 24 * math.cos(a)
            sy = cy + 24 * math.sin(a)
            starburst(d, sx, sy, 6, 2, 5, "#ffcc00")
        d.polygon([(cx - 4, cy - 6), (cx + 12, cy + 2), (cx - 4, cy + 10)], fill="#ffffff")
    elif kind == "bolton":
        # judge's gavel: horizontal head, diagonal handle, sound block
        d.rounded_rectangle([cx - 32, cy - 30, cx + 32, cy - 12], 5, fill="#7a5230")
        d.rectangle([cx - 32, cy - 24, cx + 32, cy - 18], fill="#a67c52")
        d.line([cx - 2, cy - 12, cx - 18, cy + 28], fill="#5a4632", width=7)
        d.rectangle([cx - 30, cy + 30, cx + 30, cy + 38], fill="#333333")
        d.rectangle([cx - 22, cy + 38, cx + 22, cy + 42], fill="#555555")


STORIES = [
    dict(num="1", kicker="UKRAINE · WAR", kind="kyiv", band="#8e2f26",
         head="Russia bombs Kyiv for a third day",
         body="A drone hit the Oasis shopping centre in Obolon, killing four; at least eight died across Ukraine. Kyiv holds a day of mourning."),
    dict(num="2", kicker="VENEZUELA · RETURN", kind="venezuela", band="#1a5c2e",
         head="González ends two years in exile",
         body="Venezuela's opposition leader returned to Caracas, greeted by María Corina Machado and crowds chanting “elections now”."),
    dict(num="3", kicker="SERBIA · ELECTION", kind="serbia", band="#1f3a5f",
         head="Serbia's ousted rulers boycott vote",
         body="Vučić's party will field no candidate on 27 December, clearing the way for student-backed professor Radomir Saičić."),
    dict(num="4", kicker="NOBEL · TRUMP", kind="nobel", band="#a4123f",
         head="Trump calls Nobel Prize “politically controlled”",
         body="After Norway denied Nobel chair Jørgen Watne Frydnes a second term, Trump said it explains why he never won it."),
    dict(num="5", kicker="EU · MIGRATION", kind="eu", band="#2e6f5e",
         head="EU cuts asylum relocation pledges",
         body="States agreed a 2027 pool of 30,000 relocations or €600 million — below the Commission's 35,000 and €700 million plan."),
    dict(num="6", kicker="USA · JUSTICE", kind="bolton", band="#5b4a8a",
         head="Prosecutors seek five years for Bolton",
         body="The former Trump adviser is sentenced in Maryland today over classified documents. His lawyers asked for probation."),
]

img = Image.new("RGB", (W, H), "#f6f1e3")
d = ImageDraw.Draw(img)

# outer double rule
d.rectangle([14, 14, W - 14, H - 14], outline="#1a1a1a", width=3)
d.rectangle([22, 22, W - 22, H - 22], outline="#1a1a1a", width=1)

# masthead
f_mast = font(SERIF_BLACK, 64)
d.text((W // 2, 78), "THE WORLD IN ONE PAGE", font=f_mast, fill="#111111", anchor="mm")
d.line([M, 118, W - M, 118], fill="#111111", width=3)
f_date = font(SANS_BOLD, 25)
d.text((W // 2, 143), "FRIDAY 4 DECEMBER 2026  ·  SIX STORIES", font=f_date, fill="#8e2f26", anchor="mm")

# grid: 2 cols x 3 rows
col_w = 460
gap = 16
row_h = 246
top = 168
for i, s in enumerate(STORIES):
    col, row = i % 2, i // 2
    x0 = M + col * (col_w + gap)
    y0 = top + row * (row_h + gap)
    x1, y1 = x0 + col_w, y0 + row_h
    d.rectangle([x0, y0, x1, y1], fill="#fffdf6", outline="#1a1a1a", width=2)
    # icon band
    band_h = 84
    d.rectangle([x0 + 2, y0 + 2, x1 - 2, y0 + band_h], fill=s["band"])
    draw_icon(d, s["kind"], x0 + 56, y0 + 2, 180, band_h)
    # number badge
    d.ellipse([x0 + 12, y0 + 12, x0 + 48, y0 + 48], fill="#ffffff")
    f_num = font(SANS_BLACK, 24)
    d.text((x0 + 30, y0 + 30), s["num"], font=f_num, fill="#111111", anchor="mm")
    # kicker on band, right side
    f_kick = font(SANS_BOLD, 19)
    d.text((x1 - 14, y0 + 30), s["kicker"], font=f_kick, fill="#ffffff", anchor="rm")
    # headline + body
    tx = x0 + 16
    tw = col_w - 32
    f_head = font(SANS_BOLD, 27)
    lines = wrap(d, s["head"], f_head, tw)[:2]
    y = y0 + band_h + 12
    for ln in lines:
        d.text((tx, y), ln, font=f_head, fill="#111111")
        y += 33
    f_body = font(SANS, 20)
    lines = wrap(d, s["body"], f_body, tw)[:3]
    y += 4
    for ln in lines:
        d.text((tx, y), ln, font=f_body, fill="#333333")
        y += 26

# footer
fy = top + 3 * row_h + 2 * gap + 12
f_foot = font(SANS_SEMI, 18)
d.text((W // 2, fy), "Sources: Reuters · AP · BBC · Euronews · The Japan Times",
       font=f_foot, fill="#555555", anchor="mm")
d.text((W // 2, fy + 26), "All six stories were reported on 4 December 2026.",
       font=f_foot, fill="#555555", anchor="mm")

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, "PNG", optimize=True)
print("wrote", out, os.path.getsize(out), "bytes")
