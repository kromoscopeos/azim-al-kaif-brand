"""Build 4 editable A4 vector SVG menus (live text + named layers) from menu-data.json.

Edit menu-data.json and re-run this script anytime to update all 4 color schemes at once,
OR open any generated .svg directly in VectorCraft / Illustrator / Figma / Inkscape!
"""
from __future__ import annotations

import json
import xml.etree.ElementTree as ET
from html import escape
from pathlib import Path

BASE_DIR = Path(r"C:\Users\Percent\.gemini\antigravity\scratch\azim-al-kaif")
DATA_PATH = BASE_DIR / "menu-data.json"
LOGO_SVG_PATH = BASE_DIR / "logo-main-mono.svg"
OUT_DIR = BASE_DIR / "menus"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# A4 at 96dpi (794 x 1123 px -> exact 210mm x 297mm)
W, H = 794, 1123

SCHEMES = [
    {
        "id": "menu-01-burgundy",
        "title": "عازم الكيف — Main Burgundy & Cream Menu",
        "bg": "#622E32",
        "text": "#DFD0C3",
        "muted": "#C8B6A9",
        "accent": "#DFD0C3",
        "logo": "#DFD0C3",
        "frame": "#CBB9AC",
        "frame_soft": "#8B5E62",
        "divider": "#86575B",
        "sfda_bg": "#54262A",
    },
    {
        "id": "menu-02-mahogany-gold",
        "title": "عازم الكيف — Alternate Mahogany, Gold & Pearl Menu",
        "bg": "#3D1D22",
        "text": "#E6DCDC",
        "muted": "#BDB0B0",
        "accent": "#CDA66B",
        "logo": "#CDA66B",
        "frame": "#CDA66B",
        "frame_soft": "#745B43",
        "divider": "#664E3D",
        "sfda_bg": "#33171B",
    },
    {
        "id": "menu-03-parchment",
        "title": "عازم الكيف — Light Parchment & Burgundy Menu",
        "bg": "#F5EFE8",
        "text": "#2B1719",
        "muted": "#6C5658",
        "accent": "#622E32",
        "logo": "#622E32",
        "frame": "#622E32",
        "frame_soft": "#C3AEAB",
        "divider": "#D6C5C1",
        "sfda_bg": "#ECE3D9",
    },
    {
        "id": "menu-04-monochrome",
        "title": "عازم الكيف — Pure Monochrome Menu",
        "bg": "#FFFFFF",
        "text": "#000000",
        "muted": "#444444",
        "accent": "#000000",
        "logo": "#000000",
        "frame": "#000000",
        "frame_soft": "#B5B5B5",
        "divider": "#CFCFCF",
        "sfda_bg": "#F5F5F5",
    },
]


# Official SAMA Saudi Riyal Symbol (viewBox 0 0 1124.14 1256.39)
SAR_PATH_1 = "M699.62,1113.02h0c-20.06,44.48-33.32,92.75-38.4,143.37l424.51-90.24c20.06-44.47,33.31-92.75,38.4-143.37l-424.51,90.24Z"
SAR_PATH_2 = "M1085.73,895.8c20.06-44.47,33.32-92.75,38.4-143.37l-330.68,70.33v-135.2l292.27-62.11c20.06-44.47,33.32-92.75,38.4-143.37l-330.68,70.27V66.13c-50.67,28.45-95.67,66.32-132.25,110.99v403.35l-132.25,28.11V0c-50.67,28.44-95.67,66.32-132.25,110.99v525.69l-295.91,62.88c-20.06,44.47-33.33,92.75-38.42,143.37l334.33-71.05v170.26l-358.3,76.14c-20.06,44.47-33.32,92.75-38.4,143.37l375.04-79.7c30.53-6.35,56.77-24.4,73.83-49.24l68.78-101.97v-.02c7.14-10.55,11.3-23.27,11.3-36.97v-149.98l132.25-28.11v270.4l424.53-90.28Z"


def sar_icon(x: float, y_baseline: float, fill: str, height: float = 12.2) -> str:
    """Place official SAMA Saudi Riyal vector symbol aligned cleanly on the text baseline."""
    s = height / 1256.39
    ty = y_baseline - height + 1.5
    return (
        f'    <g transform="translate({x:.2f} {ty:.2f}) scale({s:.6f})" fill="{fill}">'
        f'<path d="{SAR_PATH_1}"/><path d="{SAR_PATH_2}"/></g>'
    )


def load_logo_group() -> tuple[str, list[str]]:
    """Extract transform and path strings from logo-main-mono.svg."""
    tree = ET.parse(LOGO_SVG_PATH)
    root = tree.getroot()
    ns = "{http://www.w3.org/2000/svg}"
    g = root.find(f"{ns}g")
    transform = g.attrib.get("transform", "") if g is not None else ""
    paths = [p.attrib["d"] for p in root.iter(f"{ns}path") if "d" in p.attrib]
    return transform, paths


def render_column(
    cats: list[dict],
    x_right: float,
    x_left: float,
    y_start: float,
    sc: dict[str, str],
    col_id: str,
) -> str:
    """Render one column of categories and items as live editable SVG <text>."""
    out: list[str] = [f'  <g id="{col_id}">']
    y = y_start

    for cat in cats:
        cat_ar = escape(cat["ar"])
        cat_en = escape(cat["en"])
        # Category header line (uses installed Amiri Bold for zero-fallback VectorCraft/PDF rendering)
        out.append(
            f'    <text x="{x_right}" y="{y}" text-anchor="end" direction="rtl" '
            f'font-family="Amiri" font-size="19.5" font-weight="700" '
            f'fill="{sc["accent"]}">{cat_ar}</text>'
        )
        out.append(
            f'    <text x="{x_left}" y="{y - 1}" text-anchor="start" '
            f'font-family="Georgia" font-size="9.5" font-weight="700" '
            f'letter-spacing="1.2" fill="{sc["muted"]}">{cat_en}</text>'
        )
        out.append(
            f'    <line x1="{x_left}" y1="{y + 7}" x2="{x_right}" y2="{y + 7}" '
            f'stroke="{sc["accent"]}" stroke-width="1.3"/>'
        )
        y += 26

        for item in cat["items"]:
            name = escape(item["name"])
            cal = escape(item["cal"])
            price_num = escape(item["price"].replace("ريال", "").strip())
            out.append(
                f'    <text x="{x_right}" y="{y}" text-anchor="end" direction="rtl" '
                f'font-family="Amiri" font-size="15.5" font-weight="700" '
                f'fill="{sc["text"]}">{name}</text>'
            )
            out.append(
                f'    <text x="{x_left + 58}" y="{y}" text-anchor="start" direction="rtl" '
                f'font-family="Amiri" font-size="12" '
                f'fill="{sc["muted"]}">{cal}</text>'
            )
            # Official SAMA Saudi Riyal symbol on left of price number (RTL convention: [⃀] 10)
            out.append(sar_icon(x_left, y, sc["accent"], height=12.2))
            out.append(
                f'    <text x="{x_left + 16}" y="{y}" text-anchor="start" '
                f'font-family="Amiri" font-size="15.5" font-weight="700" '
                f'fill="{sc["accent"]}">{price_num}</text>'
            )
            out.append(
                f'    <line x1="{x_left}" y1="{y + 6}" x2="{x_right}" y2="{y + 6}" '
                f'stroke="{sc["divider"]}" stroke-width="0.6" stroke-dasharray="2 3"/>'
            )
            y += 23

        y += 12

    out.append("  </g>")
    return "\n".join(out)


def build_menu_svg(data: dict, sc: dict[str, str], logo_tf: str, logo_paths: list[str]) -> str:
    # Logo placed centered in header: 146x146 box centered at x=397, y=42..188
    logo_scale = 0.146
    logo_tx = 397.0 - 500.0 * logo_scale
    logo_ty = 40.0
    logo_paths_xml = "\n".join(f'        <path d="{d}"/>' for d in logo_paths)

    right_col_xml = render_column(data["right_column"], x_right=736, x_left=416, y_start=244, sc=sc, col_id="right-column")
    left_col_xml = render_column(data["left_column"], x_right=378, x_left=58, y_start=244, sc=sc, col_id="left-column")

    # SFDA Footer
    cal_rows_xml: list[str] = []
    cy = 1002
    for idx, row in enumerate(data["daily_calories"]):
        col_x_r = 724 if idx % 2 == 0 else 564
        col_x_l = 582 if idx % 2 == 0 else 422
        row_y = cy + (idx // 2) * 24
        cal_rows_xml.append(
            f'    <text x="{col_x_r}" y="{row_y}" text-anchor="end" direction="rtl" '
            f'font-family="Amiri" font-size="11.5" fill="{sc["text"]}">{escape(row["age"])}</text>'
        )
        cal_rows_xml.append(
            f'    <text x="{col_x_l}" y="{row_y}" text-anchor="start" '
            f'font-family="Amiri" font-size="11.5" font-weight="700" fill="{sc["accent"]}">{escape(row["range"])}</text>'
        )

    allergen_line_1 = " • ".join(data["allergens"][:7])
    allergen_line_2 = " • ".join(data["allergens"][7:])
    note_parts = data["allergen_note"].split(". ", 1)
    note_line_1 = note_parts[0] + ("." if len(note_parts) > 1 else "")
    note_line_2 = note_parts[1] if len(note_parts) > 1 else ""

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="210mm" height="297mm" role="img" aria-label="{escape(sc['title'])}">
  <title>{escape(sc['title'])}</title>

  <g id="background">
    <rect width="{W}" height="{H}" fill="{sc['bg']}"/>
  </g>

  <g id="frame" fill="none">
    <rect x="24" y="24" width="{W - 48}" height="{H - 48}" stroke="{sc['frame']}" stroke-width="1.8"/>
    <rect x="32" y="32" width="{W - 64}" height="{H - 64}" stroke="{sc['frame_soft']}" stroke-width="0.9"/>
    <line x1="58" y1="214" x2="736" y2="214" stroke="{sc['divider']}" stroke-width="1"/>
    <line x1="397" y1="230" x2="397" y2="938" stroke="{sc['divider']}" stroke-width="1"/>
    <line x1="58" y1="950" x2="736" y2="950" stroke="{sc['divider']}" stroke-width="1"/>
  </g>

  <g id="header">
    <g id="logo" transform="translate({logo_tx:.2f} {logo_ty:.2f}) scale({logo_scale})">
      <g fill="{sc['logo']}" fill-rule="evenodd" transform="{logo_tf}">
{logo_paths_xml}
      </g>
    </g>
    <text x="397" y="202" text-anchor="middle" direction="rtl" font-family="Amiri" font-size="14.5" fill="{sc['muted']}">{escape(data['subtitle_ar'])}</text>
  </g>

{right_col_xml}

{left_col_xml}

  <g id="sfda-footer">
    <!-- Daily Calories Box (Right) -->
    <rect x="408" y="962" width="328" height="106" rx="6" fill="{sc['sfda_bg']}" stroke="{sc['divider']}" stroke-width="0.9"/>
    <text x="724" y="982" text-anchor="end" direction="rtl" font-family="Amiri" font-size="13.5" font-weight="700" fill="{sc['accent']}">احتياجك اليومي من السعرات الحرارية</text>
    <text x="422" y="981" text-anchor="start" font-family="Georgia" font-size="8.8" font-weight="700" letter-spacing="1" fill="{sc['muted']}">DAILY CALORIES</text>
{chr(10).join(cal_rows_xml)}

    <!-- SFDA Allergen Notice Box (Left) -->
    <rect x="58" y="962" width="336" height="106" rx="6" fill="{sc['sfda_bg']}" stroke="{sc['divider']}" stroke-width="0.9"/>
    <text x="382" y="982" text-anchor="end" direction="rtl" font-family="Amiri" font-size="12.8" font-weight="700" fill="{sc['accent']}">حقائق حول حساسية الطعام — الهيئة العامة للغذاء والدواء</text>
    <text x="70" y="981" text-anchor="start" font-family="Georgia" font-size="8.8" font-weight="700" letter-spacing="1" fill="{sc['muted']}">SFDA</text>
    <text x="382" y="1002" text-anchor="end" direction="rtl" font-family="Amiri" font-size="10.8" fill="{sc['muted']}">{escape(note_line_1)}</text>
    <text x="382" y="1018" text-anchor="end" direction="rtl" font-family="Amiri" font-size="10.8" fill="{sc['muted']}">{escape(note_line_2)}</text>
    <text x="382" y="1038" text-anchor="end" direction="rtl" font-family="Amiri" font-size="10.5" fill="{sc['text']}">{escape(allergen_line_1)}</text>
    <text x="382" y="1054" text-anchor="end" direction="rtl" font-family="Amiri" font-size="10.5" fill="{sc['text']}">{escape(allergen_line_2)}</text>
  </g>
</svg>
"""


def main() -> None:
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    logo_tf, logo_paths = load_logo_group()

    for sc in SCHEMES:
        svg_text = build_menu_svg(data, sc, logo_tf, logo_paths)
        out_svg = OUT_DIR / f"{sc['id']}.svg"
        out_svg.write_text(svg_text, encoding="utf-8")
        print(f"Wrote {out_svg}")


if __name__ == "__main__":
    main()
