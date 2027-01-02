# Cistern of Hope Foundation Profile

Organisational profile for **Cistern of Hope Foundation** (https://cisternofhopefoundation.org), built by Pimofy Digital. Current version: **1.0.0** (see `CHANGELOG.md`).

## Download
- **PDF profile (A4 landscape, 18 pages):** [dist/Cistern-of-Hope-Foundation-Profile.pdf](dist/Cistern-of-Hope-Foundation-Profile.pdf) - to email or share with donors and partners.
- **PowerPoint presentation (16:9, 16 slides, editable):** [dist/Cistern-of-Hope-Foundation-Profile.pptx](dist/Cistern-of-Hope-Foundation-Profile.pptx) - to present in meetings. Speaker notes on slide 1.
- **Web profile:** https://moselanto.github.io/cisternofhopefoundation-profile/ (GitHub Pages: Settings > Pages > Deploy from a branch > `main` / `/ (root)`), with Download PDF and Download PowerPoint buttons.
- Direct download links (work even without Pages): https://github.com/moselanto/cisternofhopefoundation-profile/raw/main/dist/Cistern-of-Hope-Foundation-Profile.pdf and https://github.com/moselanto/cisternofhopefoundation-profile/raw/main/dist/Cistern-of-Hope-Foundation-Profile.pptx

These links always point to the latest version. Rebuild and commit both files with every change.

## Contents
1 Front cover (PDF and web only) - 2 Title page - 3 Contents & at a glance - 4 Message from the Founder - 5 Who we are (vision, mission, motto) - 6 Our journey 2021-2030 - 7 Founder, Co-Founder & Board of Directors - 8 Governance & management team - 9 Values & approach - 10-11 Programme portfolio (13 areas, with photos) - 12 Impact in numbers - 13 Education: three boys back to school - 14 Enterprise & livelihoods - 15 Menstrual dignity - 16 December 2026 outreach - 17 Accountability & safeguarding - 18 Partner with us & contact. (The PowerPoint starts at the title page and has no contents page.)

## Structure
| Path | What |
|---|---|
| `build/content.py` | **All text and figures** (one source for web, PDF and PowerPoint) |
| `build/build-html.py` | Writes `index.html` from `content.py` |
| `build/build-pdf.py` | Prints `index.html` to `dist/...pdf` with headless Chromium (Playwright) and reports any page that overflows |
| `build/build-pptx.py` | Writes `dist/...pptx` with python-pptx (Georgia + Calibri, so it looks the same on any PC) |
| `build/build-all.py` | Runs all three |
| `assets/css/profile.css` | Brand styles: screen, phone and A4 landscape print |
| `assets/fonts/` | Noto Serif + Ubuntu, the logo kit's typefaces (Open Font Licence / Ubuntu Font Licence, licences included) |
| `assets/img/brand/` | Official logos from Logo Kit v1.0: stacked, horizontal, compact, symbol, each in colour and white (transparent PNG) |
| `assets/img/` | Photos, leader portraits and partner logos, all from the website |
| `docs/FACTS-NEEDED.md` | Items to confirm with the Foundation before the next edition |

## Update
```
pip install playwright python-pptx pillow && python3 -m playwright install chromium
# edit build/content.py (and photos in assets/img/), then:
python3 build/build-all.py
```
Bump `VERSION` in `build/content.py`, add a `CHANGELOG.md` entry, and commit `index.html` and both files in `dist/` together.

## Brand (Logo Kit v1.0, October 2026)
- **Colours:** Cistern Green `#129E58` (lead), Hope Red `#DC272E`, Sunrise Orange `#E6912B` (`#DE8420` on white), Harvest Yellow `#ECBC1D` (`#E3AE10` on white), Water Blue `#127FC0`, Night Black `#0B0B0B`, White. The five colours appear together as the stripe at the top of every page, and in turn as accents.
- **Type:** Noto Serif Bold for display headings (the logo-name typeface) and Ubuntu for labels and body. The PowerPoint uses Georgia + Arial, as the kit specifies for Office documents, so it looks the same on any computer.
- **Logo use:** full-colour logo on white or Night Black only; white logo on photos or green. Never stretch, recolour, rotate or add effects (kit page 08). Minimum size: stacked 30 mm, horizontal 45 mm.
- Motto: "Together for a lasting change."
