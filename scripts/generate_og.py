#!/usr/bin/env python3
"""
Generate a clean 1200x630 Open Graph preview image (assets/img/og.png)
matching the portfolio-kit warm paper palette (#fcfaf6) and vermilion accent (#b93004).

Usage:
  python3 scripts/generate_og.py "Alex Kim"
  python3 scripts/generate_og.py "Alex Kim" "Software Engineer"
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_PNG = ROOT / "assets" / "img" / "og.png"
OUT_SVG = ROOT / "assets" / "img" / "og.svg"

name = sys.argv[1] if len(sys.argv) > 1 else "Alex Kim"
subtitle = sys.argv[2] if len(sys.argv) > 2 else ""

def write_svg():
    sub_block = (
        f'<text x="600" y="370" text-anchor="middle" font-family="Inter, Arial, sans-serif" '
        f'font-size="28" fill="#6b6862">{subtitle}</text>'
        if subtitle else ""
    )
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630">
  <rect width="1200" height="630" fill="#fcfaf6"/>
  <path d="M510 342 C555 336, 615 335, 690 339 C655 343, 590 346, 540 351" fill="none" stroke="#b93004" stroke-width="4.5" stroke-linecap="round"/>
  <text x="600" y="318" text-anchor="middle" font-family="Inter, Arial, sans-serif" font-size="56" font-weight="500" letter-spacing="-1" fill="#242424">{name}</text>
  {sub_block}
</svg>
"""
    OUT_SVG.write_text(svg, encoding="utf-8")

def main():
    write_svg()
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        print(f"Pillow not installed; wrote {OUT_SVG}. Install Pillow (`pip install pillow`) to render {OUT_PNG}.")
        return

    img = Image.new("RGB", (1200, 630), "#fcfaf6")
    draw = ImageDraw.Draw(img)

    font_candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
        "/System/Library/Fonts/Supplemental/Arial.ttf",
    ]
    font_main = font_sub = None
    for fp in font_candidates:
        if Path(fp).exists():
            font_main = ImageFont.truetype(fp, 56)
            font_sub = ImageFont.truetype(fp, 26)
            break
    if font_main is None:
        font_main = ImageFont.load_default()
        font_sub = ImageFont.load_default()

    bbox = draw.textbbox((0, 0), name, font=font_main)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    tx = (1200 - tw) / 2
    ty = (630 - th) / 2 - (24 if subtitle else 10)
    draw.text((tx, ty), name, fill="#242424", font=font_main)

    # Subtle vermilion accent stroke beneath name
    line_y = ty + th + 22
    draw.line([(600 - min(tw * 0.45, 160), line_y), (600 + min(tw * 0.45, 160), line_y)], fill="#b93004", width=4)

    if subtitle:
        sb = draw.textbbox((0, 0), subtitle, font=font_sub)
        sw = sb[2] - sb[0]
        draw.text(((1200 - sw) / 2, line_y + 24), subtitle, fill="#6b6862", font=font_sub)

    OUT_PNG.parent.mkdir(parents=True, exist_ok=True)
    img.save(OUT_PNG, "PNG")
    print(f"✅ Generated {OUT_PNG} ({name})")

if __name__ == "__main__":
    main()
