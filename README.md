# عازم الكيف (Azim Al-Kaif) — Brand Identity & Asset Handoff Specification

**English** | [النسخة العربية (Arabic README)](README.ar.md)

> **For AI Agents, Designers, and Print Shops:** Read this document before generating any design, website, packaging, menu, or social media post for **عازم الكيف**. All assets in this package are final, verified, and ready for direct use.

---

## 1. Brand Overview
- **Brand Name (Arabic)**: `عازم الكيف`
- **Brand Name (English)**: `Azim Al-Kaif`
- **Category**: Specialty Turkish & Saudi Coffee Cafe (Saudi Arabia)
- **Visual Direction**: Heritage Levantine / Ottoman coffeehouse luxury — deep wine-burgundy & warm antique cream, high-contrast classical Arabic typography, clean architectural framing, and authentic hospitality.

---

## 2. Official Color Schemes (Exact HEX Tokens)
See `brand-tokens.json` for machine-readable values.

### Scheme 01 — MAIN (Heritage Burgundy & Cream)
- **Background**: `#622E32` (Deep Burgundy)
- **Primary Text / Logo / Accents**: `#DFD0C3` (Warm Antique Cream)
- **Muted / Secondary Text**: `#C8B6A9`
- **Dividers / Inner Frames**: `#86575B` / `#8B5E62`
- **Card / Footer Tint**: `#54262A`

### Scheme 02 — ALTERNATE (Deep Mahogany, Gold & Pearl)
- **Background**: `#3D1D22` (Deep Mahogany Espresso)
- **Accent / Headings / Logo / Borders**: `#CDA66B` (Cezve Gold)
- **Body Text**: `#E6DCDC` (Pearl White)
- **Muted Text**: `#BDB0B0`
- **Card / Footer Tint**: `#33171B`

### Scheme 03 — LIGHT (Parchment & Burgundy)
- **Background**: `#F5EFE8` (Light Parchment Cream)
- **Primary Accent / Headings / Logo**: `#622E32` (Deep Burgundy)
- **Body Text**: `#2B1719` (Dark Roast)
- **Muted Text**: `#6C5658`

### Scheme 04 — MONOCHROME (Print / Stamp / Minimal)
- **Background**: `#FFFFFF`
- **Foreground**: `#000000`

### Legacy / Accent Reference (Alameed Red & White)
- **Alameed Heritage Red**: `#A61C20` — **MUST ONLY be paired with Pure White (`#FFFFFF`)** (never yellow/gold).

---

## 3. Three-Level Typography Hierarchy
1. **Level 1 — Brand Mark (Logo Only)**: Always embed the provided SVG/PNG files from `logos/` — **NEVER re-type `عازم الكيف` in a standard font or attempt to redraw the Arabic calligraphy from scratch.**
2. **Level 2 — Strong Arabic Display / Category Headers**: **`Aref Ruqaa`** (Bold, 700) — used on web/HTML for category titles (`القهوة التركية`, `الشاي`, `الموكا والسبنش لاتيه`) and hero taglines. *(In offline vector/PDF tools where Aref Ruqaa is not installed, fall back cleanly to `Amiri` Bold.)*
3. **Level 3 — Body Copy, Items, Prices & Compliance**: **`Amiri`** (Regular 400 & Bold 700) for all Arabic text; **`Cormorant Garamond`** (SemiBold 600, tracked uppercase — fallback `Georgia`) for English subtitles.

---

## 4. Strict Guardrails (DO / DON'T)
- **DO** use `logos/svg/logo-main*.svg` or `logos/png-3000px/*.png` directly — never regenerate or trace over them.
- **DO** use the official SAMA **Saudi Riyal Symbol** (`logos/svg/saudi-riyal-symbol.svg`) as an inline vector icon to the **left** of numeric prices in Arabic RTL layouts (never rely on raw Unicode `⃀` in fonts that lack the glyph, and never write `ريال` next to the symbol).
- **DO** enforce correct Arabic grammar: `القهوة التركية` and `القهوة التركية مع الحليب` (feminine), while `شاي تركي` / `تركي صغير` under `الشاي` remains masculine.
- **DO** keep SFDA compliance notices (`احتياجك اليومي من السعرات الحرارية` + `حقائق حول حساسية الطعام`) and calorie counts on every Saudi menu.
- **DON'T** add yellow/mustard accents on top of red (`#A61C20`).
- **DON'T** allow category headers to wrap onto two lines — keep Arabic + English headers aligned on a single baseline.

---

## 5. Package Directory Map
- `brand-tokens.json` — All colors, typography, and SAMA Saudi Riyal vector path in JSON.
- `logos/svg/` — Clean 148-anchor heritage cezve emblem SVGs (Main, Alternate, Light, Transparent, Monochrome), secondary 45° diagonal calligraphic wordmarks, and official `saudi-riyal-symbol.svg`.
- `logos/png-3000px/` — 14 high-resolution `3000×3000 px` PNGs (7 transparent + 7 solid-background colorways).
- `menus/azim-al-kaif-menu-editable.pptx` — **Easiest for non-designers:** 4-slide A4 Portrait PowerPoint file (1 slide per color scheme) with plain clickable Arabic RTL text boxes & official Saudi Riyal icons; opens in Microsoft PowerPoint, Google Slides, Apple Keynote, LibreOffice, or Canva.
- `menus/menu-data.json` + `menus/build_editable_menus.py` — Single source of truth for all menu items, prices, and calories; edit JSON and run the script to regenerate all 4 color schemes at once.
- `menus/menu-01..04.{svg,ai,pdf,vectorcraft}` — Live-text editable A4 vector menus for Canva, Figma, Adobe Illustrator (`.ai`), VectorCraft, and print shops (`.pdf`).
- `menus/menu-4-schemes.html` — Interactive browser preview & A4 print view with live `Aref Ruqaa` + `Amiri` + `Cormorant Garamond`.
