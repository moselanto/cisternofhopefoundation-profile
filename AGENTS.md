# Rules for editing this repo

1. **Source of truth for facts** is the live site https://cisternofhopefoundation.org and the repo `moselanto/cisternofhopefoundation` (theme seeds, `docs/WORK-LOG.md`). Do not contradict them.
2. **Never invent** people, roles, figures, partners, registration numbers, donors, results or quotes. Unknown items are left out, and listed in `docs/FACTS-NEEDED.md`.
3. All text lives in `build/content.py`. Web, PDF and PowerPoint must say the same thing: after any change run `python3 build/build-all.py` and commit `index.html` and both `dist/` files together.
4. Impact figures must match the website's reported figures and keep the note that they are the reported programme position, not lifetime totals.
5. **Safeguarding:** use only photos and stories already published on the website with consent. No private details about a child; no sexual-history details in any story. First names only for people in stories.
6. Check the PDF build output says "No overflow" (a few px on the full-bleed cover is fine) and look at every page before release.
7. Record each change in `CHANGELOG.md` and bump the version.
8. **Brand:** follow Logo Kit v1.0 (colours, fonts and logo rules in README). Use only the logo files in `assets/img/brand/`; never redraw, recolour or stretch them.
