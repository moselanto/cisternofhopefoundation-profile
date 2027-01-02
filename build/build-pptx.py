#!/usr/bin/env python3
"""Build dist/Cistern-of-Hope-Foundation-Profile.pptx (16:9, editable) from build/content.py.
Brand: Logo Kit v1.0. Office fonts per the kit's rule for documents: Georgia (headings) + Arial (body),
so the deck looks identical on any computer. Needs: pip install python-pptx pillow
"""
import os, sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import content as C
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "dist", "Cistern-of-Hope-Foundation-Profile.pptx")
H = RGBColor.from_string
GREEN, RED, ORANGE, YEL, BLUE = H("129E58"), H("DC272E"), H("DE8420"), H("E3AE10"), H("127FC0")
STRIPE = [H("DC272E"), H("E6912B"), H("ECBC1D"), H("129E58"), H("127FC0")]
CYC = [GREEN, RED, ORANGE, BLUE, YEL]
BLACK, PANEL, INK, MUT, LINE, SOFT, WHITE, LIGHT, DIM = H("0B0B0B"), H("161917"), H("1B1F1D"), H("5E6762"), H("E3E6E2"), H("F6F7F4"), H("FFFFFF"), H("C9CFCB"), H("8D948F")
HF, BF = "Georgia", "Arial"
prs = Presentation(); prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5); BL = prs.slide_layouts[6]
def cy(i): return CYC[i % 5]
def P(*a): return os.path.join(ROOT, "assets", "img", *a)
def rect(s, x, y, w, h, col, shape=MSO_SHAPE.RECTANGLE, line=None, adj=0.05):
    r = s.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h)); r.fill.solid(); r.fill.fore_color.rgb = col
    if line is not None: r.line.color.rgb = line; r.line.width = Pt(0.75)
    else: r.line.fill.background()
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE: r.adjustments[0] = adj
    r.shadow.inherit = False; return r
def text(s, x, y, w, h, paras, anchor=MSO_ANCHOR.TOP, align=PP_ALIGN.LEFT):
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h)); tf = tb.text_frame; tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0; tf.vertical_anchor = anchor
    for i, p in enumerate(paras):
        t, size, col = p[0], p[1], p[2]; font = p[3] if len(p) > 3 else BF; bold = p[4] if len(p) > 4 else False
        ital = p[5] if len(p) > 5 else False; after = p[6] if len(p) > 6 else 4
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph(); para.alignment = align; para.space_after = Pt(after)
        r = para.add_run(); r.text = t; f = r.font; f.size = Pt(size); f.color.rgb = col; f.name = font; f.bold = bold; f.italic = ital
    return tb
def photo(s, name, x, y, w, h, folder="photos", pos=(0.5, 0.5)):
    p = P(folder, name + ".jpg"); iw, ih = Image.open(p).size; box = w / h; ratio = iw / ih
    pic = s.shapes.add_picture(p, Inches(x), Inches(y), Inches(w), Inches(h))
    if ratio > box: cut = 1 - box / ratio; pic.crop_left = cut * pos[0]; pic.crop_right = cut * (1 - pos[0])
    else: cut = 1 - ratio / box; pic.crop_top = cut * pos[1]; pic.crop_bottom = cut * (1 - pos[1])
    return pic
def logo(s, name, x, y, w=None, h=None):
    kw = {}
    if w: kw["width"] = Inches(w)
    if h: kw["height"] = Inches(h)
    return s.shapes.add_picture(P("brand", name + ".png"), Inches(x), Inches(y), **kw)
def stripe(s, y=0, h=0.07):
    w = 13.333 / 5
    for i, col in enumerate(STRIPE): rect(s, i * w, y, w + 0.01, h, col)
def kicker(s, x, y, t, dark=False):
    for i, col in enumerate(STRIPE): rect(s, x + i * 0.07, y + 0.08, 0.07, 0.035, col)
    text(s, x + 0.45, y, 9, 0.3, [(t.upper(), 9.5, YEL if dark else GREEN, BF, True)])
def title(s, x, y, w, t, accent=None, dark=False, size=28):
    tb = text(s, x, y, w, 1.5, [(t, size, WHITE if dark else INK, HF, True, False, 0)])
    if accent:
        r = tb.text_frame.paragraphs[0].add_run(); r.text = " " + accent; f = r.font; f.size = Pt(size); f.name = HF; f.bold = True; f.color.rgb = YEL if dark else GREEN
    return tb
n = 0
def new(dark=False, soft=False):
    global n; n += 1; s = prs.slides.add_slide(BL); f = s.background.fill; f.solid(); f.fore_color.rgb = BLACK if dark else (SOFT if soft else WHITE); stripe(s); return s
def footer(s, label, dark=False):
    rect(s, 0.6, 6.95, 12.13, 0.01, H("2A2D2B") if dark else LINE)
    logo(s, "logo-compact-white" if dark else "logo-compact", 0.6, 7.05, h=0.24)
    text(s, 7.2, 7.07, 5.53, 0.3, [(f"Organisational Profile {C.EDITION}  |  {label}   {n:02d}", 9, DIM if dark else MUT)], align=PP_ALIGN.RIGHT)
def card(s, x, y, w, h, head, body, accent=GREEN, dark=False, hs=13, bs=10, side=False):
    rect(s, x, y, w, h, PANEL if dark else WHITE, MSO_SHAPE.ROUNDED_RECTANGLE, H("2A2D2B") if dark else LINE)
    if side: rect(s, x, y + 0.08, 0.07, h - 0.16, accent)
    else: rect(s, x + 0.08, y, w - 0.16, 0.06, accent)
    text(s, x + 0.22, y + 0.18, w - 0.42, h - 0.3, [(head, hs, WHITE if dark else INK, HF, True, False, 3), (body, bs, LIGHT if dark else MUT)])
def notes(s, t): s.notes_slide.notes_text_frame.text = t
O, F, CF, CH = C.ORG, C.FOUNDER, C.COFOUNDER, C.CHAIR
# 0 front cover (matches the PDF front cover)
s = new(); PH_H = 5.2
photo(s, "front-cover-outreach-slide", 0, 0, 13.333, PH_H, "photos", (0.5, 0.5))
def _fade(shape, stops):
    from lxml import etree
    A = '{http://schemas.openxmlformats.org/drawingml/2006/main}'
    for gs, al in zip(shape.fill._xPr.findall(f'.//{A}gs'), stops):
        old = gs[0]; clr = etree.Element(f'{A}srgbClr'); clr.set('val', '0B0B0B')
        a = etree.SubElement(clr, f'{A}alpha'); a.set('val', al); gs.replace(old, clr)
logo(s, "logo-horizontal-white", 0.72, 0.5, w=3.35)
text(s, 10.6, 0.42, 1.95, 0.9, [("2027", 25, WHITE, HF, True, False, 0), ("E D I T I O N", 7.5, WHITE, BF, True)], align=PP_ALIGN.RIGHT)
rect(s, 12.62, 0.5, 0.035, 0.78, YEL)
for i, col in enumerate(STRIPE): rect(s, i * 13.333 / 5, PH_H, 13.333 / 5 + 0.01, 0.09, col)
rect(s, 0.72, 5.72, 0.36, 0.025, GREEN)
text(s, 1.2, 5.6, 6.0, 0.3, [("O R G A N I S A T I O N A L   P R O F I L E   2 0 2 7", 8, GREEN, BF, True)])
text(s, 0.68, 5.86, 7.6, 1.15, [("Together for a", 31, INK, HF, True, False, 0), ("lasting change.", 31, GREEN, HF, True, False, 0)])
text(s, 0.72, 6.98, 7.9, 0.3, [(f"CISTERN OF HOPE FOUNDATION   \u2022   NAIROBI, KENYA   \u2022   REG. NO. {C.REG_NO}", 8, MUT, BF, False)])
rect(s, 8.7, 5.72, 0.012, 1.35, LINE)
s.shapes.add_picture(P("brand", "qr-website.png"), Inches(9.1), Inches(5.83), Inches(1.08), Inches(1.08))
text(s, 10.38, 5.9, 2.75, 1.0, [("S C A N   T O   V I S I T", 7.5, ORANGE, BF, True, False, 3), (f"www.{O['web']}", 10.5, INK, BF, True, False, 2), (O["email"], 9, MUT)])
notes(s, "Organisational Profile 2027. Cistern of Hope Foundation, Nairobi, Kenya. Together for a lasting change.")

# 1 cover
s = new(True); photo(s, "cover-school-uniforms", 6.45, 0.07, 6.883, 7.43)
g = rect(s, 6.45, 0.07, 0.9, 7.43, BLACK); g.fill.gradient(); g.fill.gradient_angle = 0
try:
    from lxml import etree
    A = '{http://schemas.openxmlformats.org/drawingml/2006/main}'
    gss = g.fill._xPr.findall(f'.//{A}gs')
    for gs, al in zip(gss, ('100000', '0')):
        old = gs[0]; clr = etree.Element(f'{A}srgbClr'); clr.set('val', '0B0B0B')
        a = etree.SubElement(clr, f'{A}alpha'); a.set('val', al)
        gs.replace(old, clr)
except Exception as ex: print('gradient', ex)
logo(s, "logo-stacked", 0.65, 0.55, w=2.3)
text(s, 0.65, 2.95, 5.4, 0.35, [(f"ORGANISATIONAL PROFILE  \u00b7  {C.EDITION.upper()}", 11, YEL, BF, True)])
tb = text(s, 0.65, 3.4, 5.6, 2.0, [("Restoring hope.", 32, WHITE, HF, True, False, 0), ("Promoting dignity.", 32, WHITE, HF, True, False, 0), ("Building self-reliance.", 32, GREEN, HF, True, False, 0)])
text(s, 0.65, 5.4, 4.9, 0.8, [(O["descriptor"], 13, LIGHT)])
wb = rect(s, 0.65, 6.2, 3.55, 0.42, BLACK, MSO_SHAPE.ROUNDED_RECTANGLE); wb.line.color.rgb = YEL; wb.line.width = Pt(1.25); wb.adjustments[0] = 0.5
text(s, 0.65, 6.24, 3.55, 0.34, [(f"www.{O['web']}", 12.5, WHITE, BF, True)], align=PP_ALIGN.CENTER)
text(s, 0.65, 6.85, 5.2, 0.3, [(f"NAIROBI, KENYA  \u00b7  FOUNDED 2021  \u00b7  REG. NO. {C.REG_NO}", 8.5, WHITE, BF, True)])
notes(s, "Cistern of Hope Foundation is a community-led organisation in Nairobi, Kenya, working to eradicate poverty through dignity, empowerment and self-reliance.")
# 2 message from the founder
s = new(); photo(s, "justus-kubai-message", 0.6, 0.6, 3.5, 4.4, "leaders", (0.5, 0.1)); rect(s, 0.6, 5.0, 3.5, 0.06, GREEN)
text(s, 0.6, 5.2, 3.5, 1.4, [("Justus Kubai", 17, INK, HF, True, False, 2), ("FOUNDER & EXECUTIVE DIRECTOR", 8.5, RED, BF, True, False, 2), (O["name"], 10, MUT)])
kicker(s, 4.7, 0.55, "Message from the Founder"); title(s, 4.7, 0.9, 8, "A simple but powerful", "belief.", size=26)
paras = [(C.FOUNDER_MESSAGE[0], 13, GREEN, HF, False, True, 6)] + [(t, 10.8, INK, BF, i == len(C.FOUNDER_MESSAGE) - 2, False, 5) for i, t in enumerate(C.FOUNDER_MESSAGE[1:])]
text(s, 4.7, 1.75, 8.0, 4.3, paras)
rect(s, 4.7, 6.08, 8.0, 0.01, H("DFE3DF"))
text(s, 4.7, 6.15, 8.0, 0.7, [("Justus Kubai", 12.5, INK, HF, True, True, 0), (f"Founder & Executive Director, {O['name']}   \u00b7   {O['motto']}", 9, MUT)])
footer(s, "Message from the Founder")
notes(s, "Message from the Founder, Mr. Justus Kubai.")
# 2 who we are
s = new(soft=True); kicker(s, 0.6, 0.55, "Who we are"); title(s, 0.6, 0.9, 6.3, "Poverty should not define a person\u2019s", "future.")
text(s, 0.6, 2.35, 6.2, 1.3, [(O["why"], 13.5, INK)])
for i, (h, b) in enumerate([("VISION", O["vision"]), ("MISSION", O["mission"]), ("MOTTO", O["motto"])]):
    y = 3.75 + i * 1.03; rect(s, 0.6, y, 6.2, 0.92, WHITE, MSO_SHAPE.ROUNDED_RECTANGLE, LINE); rect(s, 0.6, y + 0.06, 0.07, 0.8, cy(i))
    text(s, 0.85, y + 0.12, 5.8, 0.8, [(h, 9, cy(i), BF, True, False, 1), (b, 12, INK, HF)])
photo(s, "who-child-doorway", 7.2, 0.55, 5.53, 6.2); footer(s, "Who we are")
# 3 journey
s = new(); kicker(s, 0.6, 0.55, "Our journey"); title(s, 0.6, 0.9, 7.2, "From a local response to a growing", "movement of hope.")
text(s, 0.6, 2.4, 7.0, 1.2, [(O["origin"], 12.5, INK)]); photo(s, "journey-covid-food-pack", 8.2, 0.55, 4.53, 2.95)
seg = 12.13 / 5
for i in range(5): rect(s, 0.6 + i * seg, 4.1, seg, 0.05, STRIPE[i])
for i, (y, t, d) in enumerate(C.JOURNEY):
    x = 0.6 + i * 2.45; o = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(3.98), Inches(0.29), Inches(0.29)); o.fill.solid(); o.fill.fore_color.rgb = WHITE; o.line.color.rgb = cy(i); o.line.width = Pt(4)
    text(s, x, 4.45, 2.3, 2.4, [(y, 19, INK, HF, True, False, 2), (t, 11, cy(i), BF, True, False, 3), (d, 9.8, MUT)])
footer(s, "Our journey")
# 4 founder
s = new(soft=True); kicker(s, 0.6, 0.5, "Founder & leadership"); title(s, 0.6, 0.82, 11, "Led with vision, governed with", "accountability.", size=24)
rect(s, 0.6, 1.6, 6.6, 2.55, WHITE, MSO_SHAPE.ROUNDED_RECTANGLE, LINE); rect(s, 0.68, 1.6, 6.44, 0.06, GREEN)
photo(s, F["photo"], 0.8, 1.82, 1.7, 2.12, "leaders", (0.5, 0.2))
text(s, 2.7, 1.82, 4.35, 2.3, [(F["role"].upper(), 8.5, RED, BF, True, False, 1), (F["name"], 18, INK, HF, True, False, 4), (F["bio"], 10, INK)])
rect(s, 7.4, 1.6, 5.33, 2.55, WHITE, MSO_SHAPE.ROUNDED_RECTANGLE, LINE); rect(s, 7.48, 1.6, 5.17, 0.06, RED)
photo(s, CF["photo"], 7.6, 1.82, 1.35, 1.69, "leaders", (0.5, 0.2))
text(s, 9.1, 1.78, 3.5, 2.35, [(CF["role"].upper(), 8, RED, BF, True, False, 1), (CF["name"], 14, INK, HF, True, False, 2), (CF["bio"], 8.2, MUT)])
kicker(s, 0.6, 4.35, "Board of Directors")
for i, (P_, col) in enumerate(zip(C.BOARD, (BLUE, YEL, ORANGE))):
    x = 0.6 + i * 4.1; y = 4.68
    rect(s, x, y, 3.96, 2.1, WHITE, MSO_SHAPE.ROUNDED_RECTANGLE, LINE); rect(s, x + 0.08, y, 3.8, 0.06, col)
    photo(s, P_["photo"], x + 0.15, y + 0.22, 1.1, 1.38, "leaders", (0.5, 0.2))
    text(s, x + 1.38, y + 0.16, 2.5, 1.92, [(P_["role"].upper(), 7.5, RED, BF, True, False, 1), (P_["name"], 12, INK, HF, True, False, 2), (P_["bio"], 7.6, MUT)])
footer(s, "Founder & leadership")
# 5 governance & team
s = new(); kicker(s, 0.6, 0.55, "Governance"); title(s, 0.6, 0.9, 4.8, "How the Foundation is", "governed.")
text(s, 0.6, 2.0, 4.6, 0.9, [("Our Constitution, adopted on 21 June 2024, provides for annual general meetings, quarterly Board meetings and monthly staff meetings.", 11, MUT)])
tiers = [("Members", "Annual general meeting", BLUE, False), ("Board of Directors", f"Chair: {CH['name']} \u00b7 Secretary: {C.SECRETARY['name']} \u00b7 Treasurer: {C.TREASURER['name']}", RED, False), ("Executive Director", f"{F['name']}, Founder", GREEN, True), ("Management & Operations", "Meets monthly to review progress", ORANGE, False)]
for i, (h, b, col, lead) in enumerate(tiers):
    y = 3.1 + i * 0.95; rect(s, 0.6, y, 4.4, 0.72, GREEN if lead else WHITE, MSO_SHAPE.ROUNDED_RECTANGLE, None if lead else LINE)
    if not lead: rect(s, 0.6, y + 0.06, 0.07, 0.6, col)
    text(s, 0.6, y + 0.1, 4.4, 0.6, [(h, 12.5, WHITE if lead else INK, HF, True, False, 0), (b, 9, WHITE if lead else MUT)], align=PP_ALIGN.CENTER)
    if i < 3: rect(s, 2.78, y + 0.72, 0.04, 0.23, H("C9CEC9"))
kicker(s, 5.6, 0.55, "Management team")
for i, m in enumerate(C.MANAGEMENT):
    x = 5.6 + i * 1.445; photo(s, m["photo"], x, 0.95, 1.33, 1.66, "leaders", (0.5, 0.22)); rect(s, x, 2.61, 1.33, 0.05, cy(i))
    text(s, x - 0.04, 2.72, 1.41, 1.6, [(m["name"], 10, INK, HF, True, False, 1), (m["role"], 7.8, MUT)], align=PP_ALIGN.CENTER)
for i, (h, b) in enumerate(C.GOVERNANCE):
    card(s, 5.6 + (i % 2) * 3.6, 4.4 + (i // 2) * 1.22, 3.45, 1.08, h, b, cy(i + 3), hs=11.5, bs=9.3)
footer(s, "Governance & team")
# 6 values & approach
s = new(soft=True); kicker(s, 0.6, 0.55, "Values & approach"); title(s, 0.6, 0.9, 10, "How we want to", "work.")
for i, (h, b) in enumerate(C.VALUES):
    card(s, 0.6 + (i % 3) * 4.08, 1.75 + (i // 3) * 1.32, 3.9, 1.17, h, b, cy(i), hs=13.5, bs=10)
kicker(s, 0.6, 4.55, "From support to self-reliance")
for i, (h, b) in enumerate(C.APPROACH):
    x = 0.6 + i * 1.745; rect(s, x, 4.9, 1.62, 1.92, BLACK, MSO_SHAPE.ROUNDED_RECTANGLE); rect(s, x + 0.06, 4.9, 1.5, 0.06, cy(i))
    text(s, x + 0.13, 5.03, 1.38, 1.75, [(f"{i+1:02d}", 15, cy(i), HF, True, False, 2), (h, 10.5, WHITE, BF, True, False, 2), (b, 8.3, LIGHT)])
footer(s, "Values & approach")
# 7-8 programmes
def ptile(s, i, x, y, w, h):
    t, d = C.PROGRAMMES[i]; rect(s, x, y, w, h, WHITE, MSO_SHAPE.ROUNDED_RECTANGLE, LINE, 0.03)
    photo(s, f"programme-{i+1:02d}", x, y, w, 1.25); rect(s, x, y + 1.25, w, 0.05, cy(i))
    text(s, x + 0.15, y + 1.4, w - 0.3, h - 1.5, [(f"{i+1:02d}", 12, cy(i), HF, True, False, 0), (t, 10, INK, BF, True, False, 2), (d, 8.2, MUT)])
W4, TH = 2.92, 2.95
s = new(); rect(s, 0.6, 0.45, W4, TH, BLACK, MSO_SHAPE.ROUNDED_RECTANGLE, None, 0.03)
kicker(s, 0.78, 0.7, "Programmes", True)
text(s, 0.78, 1.15, 2.6, 2.1, [("Thirteen connected programme areas, one poverty-eradication mission.", 15, WHITE, HF, True, False, 6), ("Guided by our Strategic Framework 2026-2030.", 9.5, LIGHT)])
cells = [(0, 1), (0, 2), (0, 3), (1, 0), (1, 1), (1, 2), (1, 3)]
for i, (r, c_) in enumerate(cells): ptile(s, i, 0.6 + c_ * (W4 + 0.15), 0.45 + r * (TH + 0.15), W4, TH)
footer(s, "Programme portfolio")
s = new()
cells = [(0, 0), (0, 1), (0, 2), (0, 3), (1, 0), (1, 1)]
for k, (r, c_) in enumerate(cells): ptile(s, 7 + k, 0.6 + c_ * (W4 + 0.15), 0.45 + r * (TH + 0.15), W4, TH)
x = 0.6 + 2 * (W4 + 0.15); photo(s, "gallery-shared-meal", x, 0.45 + TH + 0.15, 2 * W4 + 0.15, TH)
ov = rect(s, x, 0.45 + TH + 0.15 + TH - 0.95, 2 * W4 + 0.15, 0.95, BLACK); ov.fill.transparency = 0.25
try:
    from lxml import etree
    sf = ov.fill._xPr.find('.//{http://schemas.openxmlformats.org/drawingml/2006/main}srgbClr'); a = etree.SubElement(sf, '{http://schemas.openxmlformats.org/drawingml/2006/main}alpha'); a.set('val', '75000')
except Exception: pass
text(s, x + 0.25, 0.45 + 2 * TH + 0.15 - 0.8, 5.6, 0.7, [("Reach people. Restore hope. Create opportunity. Build resilience. Sustain change.", 13, WHITE, HF, True, True)], anchor=MSO_ANCHOR.MIDDLE)
footer(s, "Programme portfolio")
# 9 impact
s = new(True); kicker(s, 0.6, 0.55, "Our impact", True); title(s, 0.6, 0.9, 8, "Turning hope into", "meaningful change.", True)
text(s, 0.6, 1.95, 7.8, 0.7, [("Impact is measured by the difference our work makes in people\u2019s lives. These are the figures recorded in our own programme records.", 11.5, LIGHT)])
for i, (v, l) in enumerate(C.IMPACT):
    x = 0.6 + (i % 4) * 2.02; y = 2.95 + (i // 4) * 1.85; rect(s, x, y, 1.85, 0.05, STRIPE[[3, 0, 1, 4, 2][i % 5]])
    text(s, x, y + 0.15, 1.88, 1.65, [(v, 30 if len(v) < 6 else 21, WHITE, HF, True, False, 3), (l, 9.5, LIGHT)])
text(s, 0.6, 6.55, 7.9, 0.3, [(C.IMPACT_NOTE, 8.5, DIM)])
photo(s, "gallery-school-pads-celebration", 8.95, 0.55, 3.78, 6.2, pos=(0.4, 0.5)); footer(s, "Impact in numbers", True)
# 10 education
s = new(); photo(s, "story-04-before", 0.6, 0.45, 2.95, 6.3); photo(s, "story-04-after", 3.75, 0.45, 2.95, 6.3)
for x, lab, fill, tc in ((0.75, "BEFORE", WHITE, RED), (3.9, "AFTER", GREEN, WHITE)):
    rect(s, x, 0.62, 1.0, 0.32, fill, MSO_SHAPE.ROUNDED_RECTANGLE, None, 0.5); text(s, x, 0.67, 1.0, 0.25, [(lab, 9, tc, BF, True)], align=PP_ALIGN.CENTER)
E = C.STORIES_EDU; kicker(s, 7.05, 1.2, "Impact story \u00b7 Education")
text(s, 7.05, 1.6, 5.7, 5, [(E["title"], 26, INK, HF, True, False, 8), (E["date"].upper(), 10, GREEN, BF, True, False, 8)] + [(t, 12.5, INK, BF, False, False, 8) for t in E["text"]] + [("Every child deserves the chance to learn, grow and pursue a better future.", 13.5, GREEN, HF, False, True)])
footer(s, "Education")
def stories(sl, items, top, h_img, cols, start=0):
    w = (12.13 - (cols - 1) * 0.25) / cols
    for i, (nm, img, t) in enumerate(items):
        x = 0.6 + i * (w + 0.25); rect(sl, x, top, w, 6.75 - top, WHITE, MSO_SHAPE.ROUNDED_RECTANGLE, LINE, 0.03)
        photo(sl, img, x, top, w, h_img); rect(sl, x, top + h_img, w, 0.05, cy(i + start))
        text(sl, x + 0.18, top + h_img + 0.18, w - 0.36, 6.55 - top - h_img, [(nm, 13.5, INK, HF, True, False, 3), (t, 9.8, MUT)])
# 11 enterprise
s = new(soft=True); kicker(s, 0.6, 0.55, "Impact stories \u00b7 Enterprise & livelihoods"); title(s, 0.6, 0.9, 11, "Enterprise that", "outlasts the funding.")
text(s, 0.6, 1.62, 11.5, 0.6, [("We measure progress not simply by the number of people trained, but by the extent to which those we support sustain and grow viable economic activities.", 11.5, MUT)])
stories(s, C.STORIES_ENT, 2.35, 2.45, 4); footer(s, "Enterprise & livelihoods")
# 12 dignity
s = new(); kicker(s, 0.6, 0.55, "Impact stories \u00b7 Dignity"); title(s, 0.6, 0.9, 12, "So that a period never keeps a girl", "from learning.")
text(s, 0.6, 1.62, 11.6, 0.6, [("Every month we provide sanitary pads to around 200 girls, reducing absenteeism, discomfort and stigma, and supporting continued participation in school and community life.", 11.5, MUT)])
stories(s, C.STORIES_DIGNITY, 2.35, 2.8, 3, 1); footer(s, "Dignity for girls")
# 13 december
s = new(soft=True); kicker(s, 0.6, 0.55, "December 2026 outreach"); title(s, 0.6, 0.9, 12, "Standing with widows and children", "who need it most.")
stories(s, C.DECEMBER, 1.7, 2.7, 3, 2); footer(s, "December 2026 outreach")
# 14 accountability
s = new(); kicker(s, 0.6, 0.55, "Accountability & safeguarding"); title(s, 0.6, 0.9, 5.0, "Trust is one of our most", "important assets.")
text(s, 0.6, 2.4, 4.9, 1.2, [("We accept responsibility for the resources entrusted to us, the people we serve, and the way we document, communicate and learn from our work.", 11.5, MUT)])
kicker(s, 0.6, 3.65, "What we measure"); text(s, 0.6, 3.98, 4.9, 0.6, [("  \u00b7  ".join(C.MEL), 10.5, INK, BF, True)])
kicker(s, 0.6, 4.6, "Institutional policies"); text(s, 0.6, 4.93, 4.9, 1.9, [(", ".join(C.POLICIES) + ".", 10, INK)])
for i, (h, b) in enumerate(C.ACCOUNTABILITY):
    card(s, 5.9 + (i % 2) * 3.46, 0.55 + (i // 2) * 1.75, 3.33, 1.6, h, b, cy(i), hs=12.5, bs=9.3)
photo(s, "hero-accountability", 5.9, 4.15, 6.83, 2.6); footer(s, "Accountability & safeguarding")
# 16 partner with us + contact
s = new(True); kicker(s, 0.6, 0.55, "Partner with us", True); title(s, 0.6, 0.9, 7, "Help us close the gap between need and", "capacity.", True, 26)
text(s, 0.6, 2.35, 7, 0.9, [("The demand for support is greater than the resources currently available to us. Responsible partnerships allow us to reach more children, young people, women and widows.", 11.5, LIGHT)])
for i, (h, b) in enumerate(C.PATHWAYS):
    card(s, 0.6 + (i % 2) * 3.55, 3.3 + (i // 2) * 1.17, 3.4, 1.05, h, b, cy(i), True, 11.5, 8.8, side=True)
logo(s, "logo-horizontal", 8.3, 0.6, w=4.0)
rows = [("CALL / WHATSAPP", O["phone"]), ("EMAIL", O["email"]), ("WEBSITE", O["web"]), ("OFFICE", O["office"]), ("POSTAL", O["postal"]), ("REGISTRATION", f"Reg. No. {C.REG_NO}"), ("FACEBOOK", "Cistern of Hope Foundation")]
for i, (k, v) in enumerate(rows):
    y = 1.85 + i * 0.55; text(s, 8.3, y, 1.6, 0.4, [(k, 8.5, YEL, BF, True)]); text(s, 9.95, y - 0.03, 3.0, 0.5, [(v, 11.5, WHITE)]); rect(s, 8.3, y + 0.42, 4.43, 0.01, H("2A2D2B"))
text(s, 8.3, 5.85, 4.4, 0.5, [(O["motto"], 17, H("E6912B"), BF, True)]); footer(s, "Partner with us", True)
os.makedirs(os.path.dirname(OUT), exist_ok=True); prs.save(OUT); print("Wrote", OUT, n, "slides", os.path.getsize(OUT) // 1024, "KB")
