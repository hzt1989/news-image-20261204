#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news front page.

A single self-contained Pillow script. It lays out a 1024x1024
newspaper-style sheet with six stories -- each one gets a small
hand-drawn pictogram, a headline, a short summary and its sources --
and writes ``entry.png`` next to this file.

The picture is deterministic: fixed colours, fixed fonts, fixed text,
no randomness and no timestamps, so repeated runs produce identical
bytes.
"""

from __future__ import annotations

import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

SIDE = 1024
HERE = Path(__file__).resolve().parent
OUT = HERE / "entry.png"

# --- palette ---------------------------------------------------------------
PAPER = (250, 246, 236)      # warm newsprint
CARD = (255, 253, 247)       # card face
INK = (24, 24, 22)           # main text
MUTED = (96, 90, 78)         # secondary text
EDGE = (198, 190, 170)       # card border
GOLD = (214, 164, 48)
WHITE = (255, 255, 255)

# --- the six stories of the day --------------------------------------------
STORIES = [
    {
        "num": 1,
        "tag": "UKRAINE · WAR",
        "tile": (139, 34, 38),
        "glyph": "burst",
        "head": "Russia bombs Kyiv for a third day",
        "body": (
            "A drone hit the Oasis shopping centre in Obolon, killing four "
            "people. At least eight died across Ukraine. Kyiv mourns on Friday."
        ),
        "src": "Reuters · BBC",
    },
    {
        "num": 2,
        "tag": "VENEZUELA · RETURN",
        "tile": (38, 102, 66),
        "glyph": "plane",
        "head": "González ends two years in exile",
        "body": (
            "Opposition leader Edmundo González flew home to Caracas after "
            "two years in Spain, greeted by María Corina Machado and crowds "
            "chanting “elections now”."
        ),
        "src": "AP · Reuters · BBC",
    },
    {
        "num": 3,
        "tag": "SERBIA · ELECTION",
        "tile": (31, 58, 95),
        "glyph": "ballot",
        "head": "Serbia’s ousted rulers boycott vote",
        "body": (
            "Vučić’s party voted unanimously to skip the 27 December "
            "presidential election, clearing the way for student-backed "
            "Prof. Radomir Saičić."
        ),
        "src": "AP · Euronews",
    },
    {
        "num": 4,
        "tag": "NOBEL · TRUMP",
        "tile": (122, 31, 62),
        "glyph": "medal",
        "head": "Trump calls Nobel Prize “politically controlled”",
        "body": (
            "Norway declined to reappoint Nobel chair Jørgen Watne Frydnes. "
            "Trump called the prize politically controlled — proof, he said, "
            "of why he never won."
        ),
        "src": "Reuters · The Japan Times",
    },
    {
        "num": 5,
        "tag": "EU · MIGRATION",
        "tile": (34, 92, 96),
        "glyph": "stars",
        "head": "EU cuts asylum relocation pledges",
        "body": (
            "EU states agreed 30,000 relocations or €600 million in "
            "solidarity funds for 2027 — below the Commission’s 35,000 "
            "places or €700 million."
        ),
        "src": "Euronews",
    },
    {
        "num": 6,
        "tag": "USA · JUSTICE",
        "tile": (84, 62, 128),
        "glyph": "gavel",
        "head": "Prosecutors seek five years for Bolton",
        "body": (
            "Former Trump adviser John Bolton is sentenced in Maryland today "
            "over classified documents. Prosecutors seek five years; lawyers "
            "want probation."
        ),
        "src": "AP · Reuters",
    },
]

# --- fonts ------------------------------------------------------------------
FONT_FILES = {
    "serif_bold": "DejaVuSerif-Bold.ttf",
    "sans_bold": "DejaVuSans-Bold.ttf",
    "sans": "DejaVuSans.ttf",
}
FONT_DIRS = [
    "/usr/share/fonts/truetype/dejavu",
    "/usr/share/fonts/truetype/liberation",
]


def load_font(kind: str, size: int):
    """Find a TTF by name; fall back to Pillow's built-in bitmap font."""
    for folder in FONT_DIRS:
        candidate = Path(folder) / FONT_FILES[kind]
        if candidate.exists():
            return ImageFont.truetype(str(candidate), size)
    return ImageFont.load_default(size)


# --- text helpers ------------------------------------------------------------
def fit_lines(canvas: ImageDraw.ImageDraw, text: str, font, width: int, limit: int):
    """Greedy word wrap, capped at ``limit`` lines with an ellipsis."""
    words = text.split()
    lines: list[str] = []
    current = ""
    for word in words:
        trial = f"{current} {word}".strip()
        if not current or canvas.textlength(trial, font=font) <= width:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    if len(lines) > limit:
        lines = lines[:limit]
        while lines and canvas.textlength(lines[-1] + " …", font=font) > width:
            lines[-1] = lines[-1].rsplit(" ", 1)[0]
        lines[-1] = lines[-1] + " …"
    return lines


def draw_centered(canvas, y: int, text: str, font, fill):
    """Draw one line centred on the page at height ``y``."""
    w = canvas.textlength(text, font=font)
    canvas.text(((SIDE - w) / 2, y), text, font=font, fill=fill)


# --- pictograms --------------------------------------------------------------
def star_points(cx: float, cy: float, outer: float, inner: float, count: int = 5):
    """Vertices of a star, alternating outer / inner radius."""
    pts = []
    for i in range(count * 2):
        radius = outer if i % 2 == 0 else inner
        angle = math.radians(-90 + i * 180 / count)
        pts.append((cx + radius * math.cos(angle), cy + radius * math.sin(angle)))
    return pts


def paint_burst(canvas, x: int, y: int, s: int):
    """Explosion flash for the Kyiv story."""
    cx, cy = x + s / 2, y + s / 2
    canvas.polygon(star_points(cx, cy, s * 0.42, s * 0.20, 12), fill=(255, 190, 40))
    canvas.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], fill=(226, 84, 40))
    for dx, dy in ((-24, -20), (26, -16), (-26, 18), (24, 22)):
        canvas.ellipse([cx + dx - 3, cy + dy - 3, cx + dx + 3, cy + dy + 3],
                        fill=(60, 52, 48))


def paint_plane(canvas, x: int, y: int, s: int):
    """Paper plane flying home for the González story."""
    canvas.polygon([(x + 10, y + 28), (x + 62, y + 12), (x + 36, y + 58),
                    (x + 30, y + 42)], fill=WHITE)
    canvas.line([(x + 30, y + 42), (x + 62, y + 12)], fill=(38, 102, 66), width=2)
    for yy in (y + 22, y + 34):
        canvas.line([(x + 6, yy), (x + 18, yy)], fill=WHITE, width=3)


def paint_ballot(canvas, x: int, y: int, s: int):
    """Ballot box crossed out for the Serbia boycott story."""
    canvas.rectangle([x + 14, y + 26, x + 58, y + 60], fill=WHITE,
                     outline=INK, width=3)
    canvas.rectangle([x + 26, y + 20, x + 46, y + 26], fill=INK)
    canvas.line([(x + 20, y + 32), (x + 52, y + 54)], fill=(176, 42, 48), width=5)
    canvas.line([(x + 52, y + 32), (x + 20, y + 54)], fill=(176, 42, 48), width=5)


def paint_medal(canvas, x: int, y: int, s: int):
    """Prize medal for the Nobel story."""
    canvas.polygon([(x + 26, y + 6), (x + 38, y + 6), (x + 46, y + 30),
                    (x + 34, y + 26)], fill=(30, 80, 160))
    canvas.polygon([(x + 46, y + 6), (x + 34, y + 6), (x + 26, y + 30),
                    (x + 38, y + 26)], fill=(176, 42, 48))
    cx, cy = x + s / 2, y + 44
    canvas.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], fill=GOLD,
                   outline=(146, 104, 20), width=2)
    letter = load_font("sans_bold", 24)
    w = canvas.textlength("N", font=letter)
    canvas.text((cx - w / 2, cy - 15), "N", font=letter, fill=INK)


def paint_stars(canvas, x: int, y: int, s: int):
    """Ring of twelve gold stars for the EU story."""
    cx, cy = x + s / 2, y + s / 2
    for k in range(12):
        angle = math.radians(-90 + k * 30)
        sx = cx + 22 * math.cos(angle)
        sy = cy + 22 * math.sin(angle)
        canvas.polygon(star_points(sx, sy, 6, 2.6), fill=GOLD)


def paint_gavel(canvas, x: int, y: int, s: int):
    """Judge's gavel for the Bolton sentencing story."""
    cx, cy = x + 36, y + 28
    angle = math.radians(-32)
    half_w, half_h = 17, 7
    corners = [(-half_w, -half_h), (half_w, -half_h),
               (half_w, half_h), (-half_w, half_h)]
    head = [(cx + dx * math.cos(angle) - dy * math.sin(angle),
             cy + dx * math.sin(angle) + dy * math.cos(angle))
            for dx, dy in corners]
    canvas.polygon(head, fill=(150, 105, 55))
    canvas.line([(x + 30, y + 36), (x + 52, y + 60)], fill=(120, 80, 40), width=6)
    canvas.rectangle([x + 12, y + 62, x + 60, y + 67], fill=INK)


GLYPHS = {
    "burst": paint_burst,
    "plane": paint_plane,
    "ballot": paint_ballot,
    "medal": paint_medal,
    "stars": paint_stars,
    "gavel": paint_gavel,
}


# --- page sections ------------------------------------------------------------
def draw_masthead(canvas):
    kicker = load_font("sans_bold", 20)
    title = load_font("serif_bold", 52)
    rule = load_font("sans", 18)
    draw_centered(canvas, 34, "WORLD NEWS  ·  ONE PAGE  ·  SIX STORIES", kicker, INK)
    draw_centered(canvas, 62, "The Day in Six Stories", title, INK)
    draw_centered(canvas, 132, "FRIDAY  ·  4 DECEMBER 2026", rule, MUTED)
    canvas.line([(30, 162), (SIDE - 30, 162)], fill=INK, width=4)
    canvas.line([(30, 170), (SIDE - 30, 170)], fill=INK, width=1)


def draw_card(canvas, story, x: int, y: int, w: int, h: int):
    canvas.rectangle([x, y, x + w - 1, y + h - 1], fill=CARD,
                     outline=EDGE, width=2)
    tile = story["tile"]
    pad = 14

    # Header row: numbered disc on the left, section tag on the right.
    badge = load_font("sans_bold", 18)
    tag_font = load_font("sans_bold", 17)
    canvas.ellipse([x + pad, y + 7, x + pad + 30, y + 37], fill=tile)
    digit = str(story["num"])
    dw = canvas.textlength(digit, font=badge)
    canvas.text((x + pad + 15 - dw / 2, y + 11), digit, font=badge, fill=WHITE)
    tag = story["tag"]
    tw = canvas.textlength(tag, font=tag_font)
    canvas.text((x + w - pad - tw, y + 12), tag, font=tag_font, fill=tile)
    canvas.line([(x + pad, y + 44), (x + w - pad, y + 44)], fill=EDGE, width=1)

    # Pictogram tile on the left, headline beside it.
    tile_size = 72
    tx, ty = x + pad, y + 54
    canvas.rectangle([tx, ty, tx + tile_size, ty + tile_size], fill=tile)
    GLYPHS[story["glyph"]](canvas, tx, ty, tile_size)
    head_font = load_font("sans_bold", 27)
    head_lines = fit_lines(canvas, story["head"], head_font,
                           w - pad * 2 - tile_size - 12, 2)
    hy = ty - 2
    for line in head_lines:
        canvas.text((tx + tile_size + 12, hy), line, font=head_font, fill=INK)
        hy += 32

    # Summary below, then the source line pinned to the bottom.
    body_font = load_font("sans", 18)
    body_lines = fit_lines(canvas, story["body"], body_font, w - pad * 2, 4)
    by = y + 130
    for line in body_lines:
        canvas.text((x + pad, by), line, font=body_font, fill=INK)
        by += 22
    src_font = load_font("sans", 15)
    src = "Sources: " + story["src"]
    sw = canvas.textlength(src, font=src_font)
    canvas.text((x + w - pad - sw, y + h - 24), src, font=src_font, fill=MUTED)


def draw_footer(canvas):
    foot = load_font("sans", 16)
    draw_centered(canvas, 956, "All six stories were reported on 4 December 2026.",
                  foot, MUTED)
    draw_centered(canvas, 978, "Sources: Reuters · BBC · AP · Euronews · The Japan Times",
                  foot, MUTED)


def build_page() -> Image.Image:
    sheet = Image.new("RGB", (SIDE, SIDE), PAPER)
    canvas = ImageDraw.Draw(sheet)
    # Double frame around the whole page.
    canvas.rectangle([16, 16, SIDE - 17, SIDE - 17], outline=INK, width=3)
    canvas.rectangle([22, 22, SIDE - 23, SIDE - 23], outline=INK, width=1)
    draw_masthead(canvas)

    margin = 30
    gutter = 14
    top = 184
    card_w = (SIDE - margin * 2 - gutter) // 2
    card_h = 244
    for idx, story in enumerate(STORIES):
        row, col = divmod(idx, 2)
        cx = margin + col * (card_w + gutter)
        cy = top + row * (card_h + gutter)
        draw_card(canvas, story, cx, cy, card_w, card_h)

    draw_footer(canvas)
    return sheet


def main():
    page = build_page()
    page.save(OUT)
    print(f"wrote {OUT.name} {page.size[0]}x{page.size[1]}")


if __name__ == "__main__":
    main()
