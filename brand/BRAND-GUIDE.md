# Calgary Roofers: logo and brand kit

Flat roofing in Calgary. The mark is a layered roof slab: an orange membrane on top, insulation and deck layers below.

## Files
| Folder | What it is | Use for |
|---|---|---|
| `svg/` | Master logos and icons (text is outlined, no font needed) | Website, print, anything scalable |
| `png/` | Ready-made PNGs (1200w, 600w, icon 128/256/512) | Email, documents, slides |
| `favicon/` | favicon.ico, 16/32/48 PNG, apple-touch-icon, 192/512 icons, icon.svg | Browser tabs, phone home screens |
| `social/` | avatar (400px), og-image (1200x630) | Google Business Profile photo, Facebook, link previews |

Always start from the SVG. Do not retype the name in a font: the lettering is drawn as shapes so it looks the same everywhere.

## Which version to use
- **logo-horizontal-color**: default. Light backgrounds, website header, documents.
- **logo-horizontal-onDark**: dark navy or photo backgrounds, footer.
- **logo-stacked-***: square spaces, signs, vehicle doors, social cards.
- **icon-color / icon-orange-tile**: app icons, profile photos, favicon.
- **mono-navy / mono-white**: one-colour jobs only (stamps, embroidery, fax, single-colour print).

## Colours
| Name | Hex | Use |
|---|---|---|
| Navy | `#0F2A43` | Wordmark "CALGARY", icon tile, headings |
| Orange | `#F97316` | "ROOFERS", icon top slab, accents (site buttons use a deeper `#EA580C` for text contrast) |
| Slate | `#5B6B7B` | Tagline on light backgrounds |
| Night | `#0B1A2B` | Dark backgrounds |
| Cloud | `#DBE4EE` / `#9FB2C6` | Icon layers |

## Type
Logo lettering: Poppins Bold (name) and Poppins Medium (tagline), already converted to shapes. For documents and web copy use Poppins or Inter for headings and Inter or system sans for body text.

## Clear space and minimum size
- Keep clear space around the logo equal to the height of the icon tile's top slab (about one quarter of the icon).
- Horizontal logo: never smaller than 160px wide on screen (the tagline disappears below that, so use the icon alone).
- Icon alone: never smaller than 16px.

## Do not
- Stretch, rotate, recolour or add shadows or outlines.
- Put the colour logo on orange or busy photos. Use onDark or mono-white on a dark overlay.
- Change the tagline text without regenerating from `make_logo.py`.
- Add words like "licensed", "insured" or "#1" to the logo. Claims go in page copy and only once the operator confirms them.

## Rebuilding
`python3 brand/make_logo.py` regenerates every file here (needs Python 3, fontTools and `rsvg-convert`; Poppins font files are read from the system).
