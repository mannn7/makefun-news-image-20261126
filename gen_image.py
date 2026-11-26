#!/usr/bin/env python3
"""Draw the 26 November 2026 world-news infographic (1024x1024 PNG).

Newspaper front-page style: masthead with the date, six story blocks in a
2x3 grid, each with a region tag, a headline, a short summary and a small
hand-drawn icon. Flat colours and DejaVu fonts only, so the file stays
small and the text stays crisp at any size.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 236)
INK = (26, 26, 26)
RED = (155, 28, 28)
RULE = (26, 26, 26)
FAINT = (120, 110, 96)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = ImageFont.truetype(FONT_DIR + "DejaVuSerif-Bold.ttf", 54)
SERIF = ImageFont.truetype(FONT_DIR + "DejaVuSerif.ttf", 20)
SANS_B = ImageFont.truetype(FONT_DIR + "DejaVuSans-Bold.ttf", 27)
SANS = ImageFont.truetype(FONT_DIR + "DejaVuSans.ttf", 19)
SANS_S = ImageFont.truetype(FONT_DIR + "DejaVuSans.ttf", 15)
TAG_B = ImageFont.truetype(FONT_DIR + "DejaVuSans-Bold.ttf", 15)
KICKER = ImageFont.truetype(FONT_DIR + "DejaVuSans-Bold.ttf", 24)

# (tag, tag colour, headline, summary, icon)
STORIES = [
    ("TRADE", (163, 51, 39),
     "Washington unveils sweeping new tariffs on 14 economies",
     "USTR proposes duties of 15-35% on China, the EU, Japan, India and "
     "others over excess factory capacity. Allies push back.",
     "tariff"),
    ("ASIA \u00b7 SECURITY", (31, 58, 95),
     "Kim Jong Un orders wider tactical nuclear deployment",
     "After touring nuclear plants, the North Korean leader calls the bomb "
     "\u201cabsolutely inviolable\u201d and vows to expand production.",
     "atom"),
    ("EUROPE", (31, 78, 121),
     "EU leaders split over \u20ac45bn loan for Ukraine",
     "In Brussels, the 27 debate a \u20ac1.6 trillion seven-year budget and a "
     "loan Kyiv would repay only from Russian reparations.",
     "stars"),
    ("AFRICA \u00b7 HEALTH", (15, 118, 110),
     "Congo Ebola outbreak passes 12,000 cases",
     "12,021 confirmed infections and 5,904 deaths \u2014 the fastest-growing "
     "Ebola outbreak on record \u2014 as fighting hampers responders.",
     "virus"),
    ("MIDDLE EAST \u00b7 ENERGY", (180, 83, 9),
     "Two tankers hit mines near the Strait of Hormuz",
     "Iran\u2019s Revolutionary Guards say the ships caught fire crossing the "
     "strait by an unauthorised route. Oil routes on edge.",
     "ship"),
    ("UNITED STATES \u00b7 WEATHER", (107, 33, 168),
     "Macy\u2019s parade postponed \u2014 a first in 100 years",
     "The 100th Thanksgiving Day parade in New York moves to Saturday as a "
     "nor\u2019easter brings high winds and coastal flooding.",
     "balloon"),
]


def wrap(draw, text, font, max_w):
    """Greedy word wrap using real font metrics."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_tracked(draw, cx, y, text, font, fill, tracking=5):
    """Draw centred text with extra letter spacing."""
    widths = [draw.textlength(ch, font=font) for ch in text]
    total = sum(widths) + tracking * (len(text) - 1)
    x = cx - total / 2
    for ch, w in zip(text, widths):
        draw.text((x, y), ch, font=font, fill=fill)
        x += w + tracking


def icon(img, draw, kind, cx, cy, colour):
    """Small 56x56 line icon centred at (cx, cy)."""
    s = 26  # half-size
    if kind == "tariff":
        # percent sign + rising bars
        draw.text((cx - 16, cy - 26), "%", font=ImageFont.truetype(
            FONT_DIR + "DejaVuSans-Bold.ttf", 30), fill=colour)
        for i, h in enumerate((10, 16, 22)):
            x0 = cx + 2 + i * 9
            draw.rectangle([x0, cy + 22 - h, x0 + 6, cy + 22], fill=colour)
    elif kind == "atom":
        # three ellipses rotated 0/60/120 degrees, composited from a temp layer
        size = 2 * s + 8
        base = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        bd = ImageDraw.Draw(base)
        bd.ellipse([4, s - 7, size - 4, s + 7],
                   outline=colour + (255,), width=2)
        for ang in (0, 60, 120):
            rot = base.rotate(ang, resample=Image.BICUBIC,
                              center=(size // 2, size // 2))
            img.paste(rot, (cx - size // 2, cy - size // 2), rot)
        draw.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=colour)
    elif kind == "stars":
        import math
        for i in range(12):
            a = math.radians(i * 30 - 90)
            x = cx + int(20 * math.cos(a))
            y = cy + int(20 * math.sin(a))
            draw.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(212, 160, 23))
        draw.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=colour)
    elif kind == "virus":
        import math
        for i in range(8):
            a = math.radians(i * 45)
            x1 = cx + int(14 * math.cos(a))
            y1 = cy + int(14 * math.sin(a))
            x2 = cx + int(24 * math.cos(a))
            y2 = cy + int(24 * math.sin(a))
            draw.line([x1, y1, x2, y2], fill=colour, width=3)
            draw.ellipse([x2 - 3, y2 - 3, x2 + 3, y2 + 3], fill=colour)
        draw.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], fill=colour)
    elif kind == "ship":
        draw.polygon([(cx - 24, cy + 6), (cx + 24, cy + 6),
                      (cx + 16, cy + 20), (cx - 16, cy + 20)], fill=colour)
        for i, h in enumerate((14, 18, 12)):
            x0 = cx - 18 + i * 13
            draw.rectangle([x0, cy + 6 - h, x0 + 10, cy + 6], fill=colour)
        draw.line([cx - 26, cy + 24, cx + 26, cy + 24], fill=colour, width=2)
    elif kind == "balloon":
        draw.ellipse([cx - 16, cy - 24, cx + 16, cy + 2], fill=colour)
        draw.line([cx - 10, cy + 2, cx - 6, cy + 16], fill=colour, width=2)
        draw.line([cx + 10, cy + 2, cx + 6, cy + 16], fill=colour, width=2)
        draw.rectangle([cx - 7, cy + 16, cx + 7, cy + 24], fill=colour)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    draw_tracked(d, W // 2, 30, "THE WORLD IN ONE DAY", KICKER, RED)
    title = "THURSDAY, 26 NOVEMBER 2026"
    tw = d.textlength(title, font=SERIF_B)
    d.text(((W - tw) / 2, 62), title, font=SERIF_B, fill=INK)
    sub = "Six stories that defined the day"
    sw = d.textlength(sub, font=SERIF)
    d.text(((W - sw) / 2, 128), sub, font=SERIF, fill=FAINT)
    d.line([(36, 158), (W - 36, 158)], fill=RULE, width=3)
    d.line([(36, 164), (W - 36, 164)], fill=RULE, width=1)

    # ---- story grid: 2 cols x 3 rows ----
    margin, gutter = 36, 20
    col_w = (W - 2 * margin - gutter) // 2
    row_h, row_gap = 238, 16
    top = 182
    for idx, (tag, colour, headline, summary, kind) in enumerate(STORIES):
        col, row = idx % 2, idx // 2
        x = margin + col * (col_w + gutter)
        y = top + row * (row_h + row_gap)
        d.line([(x, y), (x + col_w, y)], fill=RULE, width=2)

        # tag chip
        tw = d.textlength(tag, font=TAG_B)
        d.rounded_rectangle([x, y + 12, x + tw + 20, y + 38],
                            radius=6, fill=colour)
        d.text((x + 10, y + 16), tag, font=TAG_B, fill=(255, 255, 255))

        # icon, top right
        icon(img, d, kind, x + col_w - 30, y + 26, colour)

        # headline
        lines = wrap(d, headline, SANS_B, col_w - 8)
        hy = y + 48
        for ln in lines:
            d.text((x + 2, hy), ln, font=SANS_B, fill=INK)
            hy += 33

        # summary
        slines = wrap(d, summary, SANS, col_w - 8)
        sy = hy + 6
        for ln in slines:
            d.text((x + 2, sy), ln, font=SANS, fill=(58, 52, 44))
            sy += 25

    # ---- footer ----
    fy = top + 3 * row_h + 2 * row_gap + 14
    d.line([(36, fy), (W - 36, fy)], fill=RULE, width=1)
    f1 = "Sources: Reuters \u00b7 AP \u00b7 CNN \u00b7 Euronews \u00b7 UN News \u00b7 European Commission"
    f2 = "Compiled from reporting published on Thursday, 26 November 2026"
    for i, ft in enumerate((f1, f2)):
        fw = d.textlength(ft, font=SANS_S)
        d.text(((W - fw) / 2, fy + 10 + i * 20), ft, font=SANS_S, fill=FAINT)

    img.save("entry.png", format="PNG", optimize=True)
    print("saved entry.png")


if __name__ == "__main__":
    main()
