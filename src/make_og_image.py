#!/usr/bin/env python3
"""
make_og_image.py

Builds docs/og-image.png (1200 x 630), the social preview image for the
GitHub Pages site. Needs Pillow (pip install pillow).

Author: bestseo-tips (Albert Adaikkalam, https://bestseo.tips)
License: Apache 2.0. See LICENSE and NOTICE.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "og-image.png"
W, H = 1200, 630
INK, MUTED, GREEN, PAPER, RULE = (17, 17, 17), (88, 88, 88), (31, 122, 58), (255, 255, 255), (228, 228, 228)

FONT_DIRS = [Path("C:/Windows/Fonts"), Path("/Library/Fonts"), Path("/System/Library/Fonts/Supplemental"),
             Path("/usr/share/fonts/truetype/dejavu"), Path("/usr/share/fonts/truetype/liberation")]
REGULAR = ["arial.ttf", "Arial.ttf", "LiberationSans-Regular.ttf", "DejaVuSans.ttf"]
BOLD = ["arialbd.ttf", "Arial Bold.ttf", "LiberationSans-Bold.ttf", "DejaVuSans-Bold.ttf"]
MONO = ["consolab.ttf", "consola.ttf", "Menlo.ttc", "LiberationMono-Bold.ttf", "DejaVuSansMono-Bold.ttf"]


def font(names, size):
    for d in FONT_DIRS:
        for n in names:
            p = d / n
            if p.exists():
                return ImageFont.truetype(str(p), size)
    return ImageFont.load_default(size=size)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 18, H], fill=GREEN)

    x = 80
    d.text((x, 70), "OPEN RESEARCH + SOP + AGENT SKILL", font=font(MONO, 26), fill=GREEN)
    title_font = font(BOLD, 66)
    d.text((x, 120), "Meta Title and Description", font=title_font, fill=INK)
    d.text((x, 200), "Lengths, Measured", font=title_font, fill=INK)
    d.text((x, 292), "Google SERP, AI Overviews, AI Mode and Open Graph", font=font(REGULAR, 34), fill=MUTED)

    d.line([x, 368, W - 80, 368], fill=RULE, width=2)
    stats = [("50-55", "title chars (max 60)"), ("145-155", "description chars"), ("80", "snippet chars on AI cards")]
    col = (W - 160) // 3
    num, lab = font(MONO, 58), font(REGULAR, 26)
    for i, (n, label) in enumerate(stats):
        cx = x + i * col
        d.text((cx, 398), n, font=num, fill=INK)
        d.text((cx, 472), label, font=lab, fill=MUTED)

    d.line([x, 540, W - 80, 540], fill=RULE, width=2)
    foot = font(REGULAR, 26)
    d.text((x, 562), "Albert Adaikkalam  |  bestseo.tips  |  SOP v1.0.0", font=foot, fill=INK)
    OUT.parent.mkdir(exist_ok=True)
    img.save(OUT, optimize=True)
    print(f"Wrote {OUT} ({OUT.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
