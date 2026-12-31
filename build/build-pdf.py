#!/usr/bin/env python3
"""Build dist/Cistern-of-Hope-Foundation-Profile.pdf from index.html (A4 landscape, print CSS).
Needs: pip install playwright && python3 -m playwright install chromium
Alternative: open index.html in Chrome > Print > Save as PDF (A4 landscape, margins None, background graphics on).
"""
import asyncio, os
from playwright.async_api import async_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "dist", "Cistern-of-Hope-Foundation-Profile.pdf")
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(env=dict(os.environ))
        pg = await b.new_page(viewport={"width": 1400, "height": 1000})
        await pg.goto("file://" + os.path.join(ROOT, "index.html"), wait_until="networkidle")
        await pg.evaluate("document.fonts.ready")
        # report any page whose content overflows its A4 box
        over = await pg.evaluate("""() => [...document.querySelectorAll('.pg')].map((s,i)=>{const r=s.getBoundingClientRect();let worst=0;s.querySelectorAll('*').forEach(el=>{if(el.closest('.foot'))return;const q=el.getBoundingClientRect();if(q.height&&q.bottom>r.bottom-6)worst=Math.max(worst,Math.round(q.bottom-r.bottom+6));});return worst?('page '+(i+1)+' overflows '+worst+'px'):null}).filter(Boolean)""")
        print("\\n".join(over) or "No overflow")
        await pg.emulate_media(media="print")
        os.makedirs(os.path.dirname(OUT), exist_ok=True)
        await pg.pdf(path=OUT, width="297mm", height="210mm", print_background=True, prefer_css_page_size=True, margin={"top":"0","right":"0","bottom":"0","left":"0"})
        await b.close()
    print("Wrote", OUT, os.path.getsize(OUT) // 1024, "KB")
asyncio.run(main())
