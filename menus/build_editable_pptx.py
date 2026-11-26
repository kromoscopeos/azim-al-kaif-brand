"""Generate a normal-person-friendly 4-slide A4 Portrait editable PowerPoint (.pptx) menu.

Opens cleanly in Microsoft PowerPoint, Google Slides, Apple Keynote, LibreOffice, or Canva.
Every item name, calorie count, and price is a plain clickable text box.
"""
from __future__ import annotations

import json
import subprocess
from pathlib import Path
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Mm, Pt

BASE_DIR = Path(r"C:\Users\Percent\.gemini\antigravity\scratch\azim-al-kaif")
DATA_PATH = BASE_DIR / "menu-data.json"
PNG_PACK = BASE_DIR / "exports" / "png-pack"
OUT_PPTX = BASE_DIR / "menus" / "azim-al-kaif-menu-editable.pptx"
SAR_TMP = Path(r"C:\Users\Percent\.gemini\antigravity\brain\1768f2b1-25a5-4f0d-af1b-1871ec9d017c\scratch\sar-icons")
SAR_TMP.mkdir(parents=True, exist_ok=True)

SAR_PATH_1 = "M699.62,1113.02h0c-20.06,44.48-33.32,92.75-38.4,143.37l424.51-90.24c20.06-44.47,33.31-92.75,38.4-143.37l-424.51,90.24Z"
SAR_PATH_2 = "M1085.73,895.8c20.06-44.47,33.32-92.75,38.4-143.37l-330.68,70.33v-135.2l292.27-62.11c20.06-44.47,33.32-92.75,38.4-143.37l-330.68,70.27V66.13c-50.67,28.45-95.67,66.32-132.25,110.99v403.35l-132.25,28.11V0c-50.67,28.44-95.67,66.32-132.25,110.99v525.69l-295.91,62.88c-20.06,44.47-33.33,92.75-38.42,143.37l334.33-71.05v170.26l-358.3,76.14c-20.06,44.47-33.32,92.75-38.4,143.37l375.04-79.7c30.53-6.35,56.77-24.4,73.83-49.24l68.78-101.97v-.02c7.14-10.55,11.3-23.27,11.3-36.97v-149.98l132.25-28.11v270.4l424.53-90.28Z"

SCHEMES = [
    {
        "id": "burgundy",
        "bg": "#622E32",
        "text": "#DFD0C3",
        "muted": "#C8B6A9",
        "accent": "#DFD0C3",
        "frame": "#CBB9AC",
        "frame_soft": "#8B5E62",
        "divider": "#86575B",
        "sfda_bg": "#54262A",
        "logo_png": PNG_PACK / "azim-al-kaif-cream-transparent.png",
    },
    {
        "id": "mahogany-gold",
        "bg": "#3D1D22",
        "text": "#E6DCDC",
        "muted": "#BDB0B0",
        "accent": "#CDA66B",
        "frame": "#CDA66B",
        "frame_soft": "#745B43",
        "divider": "#664E3D",
        "sfda_bg": "#33171B",
        "logo_png": PNG_PACK / "azim-al-kaif-gold-transparent.png",
    },
    {
        "id": "parchment",
        "bg": "#F5EFE8",
        "text": "#2B1719",
        "muted": "#6C5658",
        "accent": "#622E32",
        "frame": "#622E32",
        "frame_soft": "#C3AEAB",
        "divider": "#D6C5C1",
        "sfda_bg": "#ECE3D9",
        "logo_png": PNG_PACK / "azim-al-kaif-burgundy-transparent.png",
    },
    {
        "id": "monochrome",
        "bg": "#FFFFFF",
        "text": "#000000",
        "muted": "#444444",
        "accent": "#000000",
        "frame": "#000000",
        "frame_soft": "#B5B5B5",
        "divider": "#CFCFCF",
        "sfda_bg": "#F5F5F5",
        "logo_png": PNG_PACK / "azim-al-kaif-black-transparent.png",
    },
]


def rgb(hex_str: str) -> RGBColor:
    h = hex_str.lstrip("#")
    return RGBColor(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def ensure_sar_png(color_hex: str, key: str) -> Path:
    svg_path = SAR_TMP / f"sar-{key}.svg"
    png_path = SAR_TMP / f"sar-{key}.png"
    svg_path.write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1124.14 1256.39" width="112" height="126">'
        f'<g fill="{color_hex}"><path d="{SAR_PATH_1}"/><path d="{SAR_PATH_2}"/></g></svg>',
        encoding="utf-8",
    )
    subprocess.run(
        ["vectorcraft-cli", "convert", str(svg_path), str(png_path), "--scale", "2"],
        check=True,
        stdout=subprocess.DEVNULL,
    )
    return png_path


def add_text(
    slide,
    left_mm: float,
    top_mm: float,
    width_mm: float,
    height_mm: float,
    text: str,
    font_name: str,
    size_pt: float,
    color_hex: str,
    bold: bool = False,
    align=PP_ALIGN.RIGHT,
    rtl: bool = True,
):
    tb = slide.shapes.add_textbox(Mm(left_mm), Mm(top_mm), Mm(width_mm), Mm(height_mm))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Mm(0.5)
    tf.margin_right = Mm(0.5)
    tf.margin_top = Mm(0)
    tf.margin_bottom = Mm(0)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = align
    pPr = p._p.get_or_add_pPr()
    pPr.set("rtl", "1" if rtl else "0")
    algn_map = {PP_ALIGN.RIGHT: "r", PP_ALIGN.LEFT: "l", PP_ALIGN.CENTER: "ctr"}
    pPr.set("algn", algn_map.get(align, "r"))
    run = p.add_run()
    run.text = text
    run.font.name = font_name
    run.font.size = Pt(size_pt)
    run.font.bold = bold
    run.font.color.rgb = rgb(color_hex)
    from lxml import etree
    rPr = run._r.get_or_add_rPr()
    for tag in ("a:latin", "a:cs"):
        el = rPr.find(qn(tag))
        if el is None:
            el = etree.SubElement(rPr, qn(tag))
        el.set("typeface", font_name)
    return tb


def add_rect(slide, left_mm, top_mm, width_mm, height_mm, fill_hex=None, line_hex=None, line_pt=0.8):
    sh = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Mm(left_mm), Mm(top_mm), Mm(width_mm), Mm(height_mm))
    if fill_hex:
        sh.fill.solid()
        sh.fill.fore_color.rgb = rgb(fill_hex)
    else:
        sh.fill.background()
    if line_hex:
        sh.line.color.rgb = rgb(line_hex)
        sh.line.width = Pt(line_pt)
    else:
        sh.line.fill.background()
    return sh


def build_column(slide, cats, x_left_mm: float, col_w_mm: float, y_start_mm: float, sc: dict, sar_png: Path):
    y = y_start_mm
    for cat in cats:
        # Category Arabic (right) & English (left)
        add_text(slide, x_left_mm + 26, y, col_w_mm - 26, 7.2, cat["ar"], "Amiri", 14.5, sc["accent"], bold=True, align=PP_ALIGN.RIGHT, rtl=True)
        add_text(slide, x_left_mm, y + 0.8, 34, 6.0, cat["en"], "Georgia", 7.2, sc["muted"], bold=True, align=PP_ALIGN.LEFT, rtl=False)
        # Category underline
        add_rect(slide, x_left_mm, y + 7.2, col_w_mm, 0.35, fill_hex=sc["accent"])
        y += 8.5

        for item in cat["items"]:
            price_num = item["price"].replace("ريال", "").strip()
            # Official Saudi Riyal PNG icon on far left of price
            slide.shapes.add_picture(str(sar_png), Mm(x_left_mm), Mm(y + 1.1), width=Mm(3.0), height=Mm(3.35))
            # Price number right next to SAR icon
            add_text(slide, x_left_mm + 3.6, y, 11.5, 5.6, price_num, "Amiri", 11.5, sc["accent"], bold=True, align=PP_ALIGN.LEFT, rtl=False)
            # Calories
            add_text(slide, x_left_mm + 15.5, y, 22, 5.6, item["cal"], "Amiri", 8.8, sc["muted"], bold=False, align=PP_ALIGN.LEFT, rtl=True)
            # Item name on right
            add_text(slide, x_left_mm + 37, y, col_w_mm - 37, 5.6, item["name"], "Amiri", 11.5, sc["text"], bold=True, align=PP_ALIGN.RIGHT, rtl=True)
            # Hairline separator
            add_rect(slide, x_left_mm, y + 5.7, col_w_mm, 0.14, fill_hex=sc["divider"])
            y += 6.1

        y += 3.2


def main() -> None:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    prs = Presentation()
    prs.slide_width = Mm(210)
    prs.slide_height = Mm(297)
    blank = prs.slide_layouts[6]

    for sc in SCHEMES:
        sar_png = ensure_sar_png(sc["accent"], sc["id"])
        slide = prs.slides.add_slide(blank)

        # Background
        add_rect(slide, 0, 0, 210, 297, fill_hex=sc["bg"])
        # Double frame
        add_rect(slide, 6.5, 6.5, 197, 284, line_hex=sc["frame"], line_pt=1.4)
        add_rect(slide, 8.5, 8.5, 193, 280, line_hex=sc["frame_soft"], line_pt=0.7)

        # Header Logo + Subtitle
        slide.shapes.add_picture(str(sc["logo_png"]), Mm(86), Mm(11), width=Mm(38), height=Mm(38))
        add_text(slide, 20, 49.5, 170, 6.5, data["subtitle_ar"], "Amiri", 11, sc["muted"], align=PP_ALIGN.CENTER, rtl=True)
        add_rect(slide, 15, 57, 180, 0.25, fill_hex=sc["divider"])

        # Center vertical divider
        add_rect(slide, 104.9, 61, 0.25, 188, fill_hex=sc["divider"])

        # Columns (Right = Arabic primary reading column, Left = secondary column)
        build_column(slide, data["right_column"], x_left_mm=110, col_w_mm=85, y_start_mm=63, sc=sc, sar_png=sar_png)
        build_column(slide, data["left_column"], x_left_mm=15, col_w_mm=85, y_start_mm=63, sc=sc, sar_png=sar_png)

        # SFDA Footer separator
        add_rect(slide, 15, 252, 180, 0.25, fill_hex=sc["divider"])

        # Daily Calories Box (Right)
        add_rect(slide, 108, 255, 87, 28, fill_hex=sc["sfda_bg"], line_hex=sc["divider"], line_pt=0.6)
        add_text(slide, 134, 256.5, 58, 5.5, "احتياجك اليومي من السعرات الحرارية", "Amiri", 9.8, sc["accent"], bold=True, align=PP_ALIGN.RIGHT, rtl=True)
        add_text(slide, 110.5, 256.8, 25, 4.8, "DAILY CALORIES", "Georgia", 6.2, sc["muted"], bold=True, align=PP_ALIGN.LEFT, rtl=False)
        for idx, row in enumerate(data["daily_calories"]):
            ry = 264.5 + (idx // 2) * 7.5
            bx = 152 if idx % 2 == 0 else 110.5
            add_text(slide, bx + 18, ry, 22, 5.5, row["age"], "Amiri", 8.4, sc["text"], align=PP_ALIGN.RIGHT, rtl=True)
            add_text(slide, bx, ry, 18, 5.5, row["range"], "Amiri", 8.4, sc["accent"], bold=True, align=PP_ALIGN.LEFT, rtl=False)

        # SFDA Allergen Box (Left)
        add_rect(slide, 15, 255, 89, 28, fill_hex=sc["sfda_bg"], line_hex=sc["divider"], line_pt=0.6)
        add_text(slide, 29, 256.5, 72.5, 5.5, "حقائق حول حساسية الطعام — الهيئة العامة للغذاء والدواء", "Amiri", 9.2, sc["accent"], bold=True, align=PP_ALIGN.RIGHT, rtl=True)
        add_text(slide, 17.5, 256.8, 12, 4.8, "SFDA", "Georgia", 6.2, sc["muted"], bold=True, align=PP_ALIGN.LEFT, rtl=False)
        add_text(slide, 17.5, 262.5, 84, 9.5, data["allergen_note"], "Amiri", 7.8, sc["muted"], align=PP_ALIGN.RIGHT, rtl=True)
        allergens_str = " • ".join(data["allergens"])
        add_text(slide, 17.5, 272.5, 84, 9.5, allergens_str, "Amiri", 7.6, sc["text"], align=PP_ALIGN.RIGHT, rtl=True)

    prs.save(OUT_PPTX)
    print(f"Wrote {OUT_PPTX}")


if __name__ == "__main__":
    main()
