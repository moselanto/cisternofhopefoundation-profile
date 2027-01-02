#!/usr/bin/env python3
"""Build index.html (web profile + PDF source) from build/content.py. Brand: Logo Kit v1.0."""
import html, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import content as C
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e = html.escape
PDF = "dist/Cistern-of-Hope-Foundation-Profile.pdf"
PPTX = "dist/Cistern-of-Hope-Foundation-Profile.pptx"
def c(i): return f"c{i % 5 + 1}"
def ph(name, alt="", cls="ph", folder="photos", style=""):
    st = f' style="{style}"' if style else ""
    return f'<img class="{cls}" src="assets/img/{folder}/{name}.jpg" alt="{e(alt)}"{st}>'
def foot(n, title, dark=False):
    logo = "logo-compact-white" if dark else "logo-compact"
    return f'<div class="foot"><img src="assets/img/brand/{logo}.png" alt=""><span>Organisational Profile {e(C.EDITION)} &nbsp;|&nbsp; {e(title)}<span class="pnum">{len(P)+1:02d}</span></span></div>'
P = []
F, CF, CH, O = C.FOUNDER, C.COFOUNDER, C.CHAIR, C.ORG
# 0 front cover
P.append(f"""<section class="pg front" id="front">
<div class="fc-photo"><img src="assets/img/photos/front-cover-outreach.jpg" alt="December 2026 outreach: the Foundation standing with Mama Anne and her family"></div>
<div class="fc-top"><img class="fc-logo" src="assets/img/brand/logo-horizontal-white.png" alt="{e(O['name'])}"><span class="fc-ed">2027 Edition</span></div>
<p class="fc-cap">December 2026 outreach &middot; Standing with Mama Anne and her family</p>
<div class="fc-stripe"></div>
<div class="fc-band"><div class="fc-title"><div class="fc-kick">{e(O['name'])} &middot; Nairobi, Kenya</div>
<h1>Organisational Profile <span>2027</span></h1>
<p class="fc-tag">Restoring hope <i>&bull;</i> Promoting dignity <i>&bull;</i> Building self-reliance</p></div>
<div class="fc-info"><img src="assets/img/brand/qr-website.png" alt="QR code linking to cisternofhopefoundation.org"><div><b>www.{e(O['web'])}</b><span>{e(O['email'])}</span><span>Reg. No. {e(C.REG_NO)}</span><em>{e(O['motto'])}</em></div></div></div>
</section>""")

# 1 cover
P.append(f"""<section class="pg cover" id="cover"><div class="bg">{ph('cover-school-uniforms','The Executive Director with three boys in their new school uniforms at school',cls='')}</div><div class="shade"></div>
<div class="in"><img class="logo" src="assets/img/brand/logo-stacked.png" alt="{e(O['name'])}: Together for a lasting change">
<div><div class="ed">Organisational Profile &middot; {e(C.EDITION)}</div><h1>Restoring hope.<br>Promoting dignity.<br><span>Building self-reliance.</span></h1><p class="sub">{e(O['descriptor'])}</p><a class="web" href="https://{e(O['web'])}">www.{e(O['web'])}</a></div>
<div class="meta">Nairobi, Kenya <i>&bull;</i> Founded 2021 <i>&bull;</i> Reg. No. {e(C.REG_NO)}</div></div></section>""")
# 2 contents
toc = [("Message from the Founder",4),("Who we are",5),("Our journey",6),("Founder & leadership",7),("Governance & team",8),("Values & approach",9),("Programme portfolio",10),("Impact in numbers",12),("Education: back to school",13),("Enterprise & livelihoods",14),("Dignity for girls",15),("December 2026 outreach",16),("Accountability & safeguarding",17),("Partner with us & contact",18)]
P.append(f"""<section class="pg" id="contents"><div class="grid two split" style="grid-template-columns:1fr 1fr;gap:12mm">
<div><div class="kicker">Contents</div><h2>Inside this profile</h2><ul class="toc">{''.join(f'<li class="{c(i)}"><span>{n:02d}</span>{e(t)}</li>' for i,(t,n) in enumerate(toc))}</ul>
<div class="rule"></div><p class="muted" style="font-size:9.4pt">{e(O['origin'])}</p></div>
<div><div class="kicker">At a glance</div><div class="facts">{''.join(f'<div class="fact {c(i)}"><b>{e(a)}</b><span>{e(b)}</span></div>' for i,(a,b) in enumerate(C.GLANCE))}</div>
<div style="height:64mm;margin-top:4.5mm" class="fill">{ph('story-community','Community members gathered at a Foundation activity')}</div></div></div>{foot(2,'Contents')}</section>""")
# 3 message from the founder
P.append(f"""<section class="pg" id="message"><div class="grid two split" style="grid-template-columns:74mm 1fr;gap:13mm;align-items:start">
<div><img src="assets/img/leaders/justus-kubai-message.jpg" alt="{e(F['name'])}, Founder and Executive Director" style="width:74mm;height:93mm;object-fit:cover;object-position:50% 10%;border-radius:3mm;display:block;background:#fff;border-bottom:1.1mm solid var(--green)">
<div class="rule" style="margin:5mm 0 3mm"></div><h3 style="font-size:15pt;margin:0">Justus Kubai</h3><p style="font-size:8pt;letter-spacing:.14em;text-transform:uppercase;color:var(--red);font-weight:700;margin:1.5mm 0 1mm">Founder &amp; Executive Director</p><p class="muted" style="font-size:9pt;margin:0">{e(O['name'])}</p></div>
<div><div class="kicker">Message from the Founder</div><h2>A simple but powerful <em>belief.</em></h2>
<div class="msg">{''.join(f'<p>{e(p)}</p>' for p in C.FOUNDER_MESSAGE)}</div>
<div class="sig"><b>Justus Kubai</b><span>Founder &amp; Executive Director, {e(O['name'])}</span><i>{e(O['motto'])}</i></div></div></div>{foot(0,'Message from the Founder')}</section>""")
# 3 who we are
P.append(f"""<section class="pg soft" id="who"><div class="grid two split" style="grid-template-columns:1.05fr 1fr;gap:11mm">
<div><div class="kicker">Who we are</div><h2>Poverty should not define a person&rsquo;s <em>future.</em></h2><p class="lede">{e(O['why'])}</p>
<div class="grid vmm" style="gap:3.5mm;margin-top:6mm"><div class="card c1"><h3>Vision</h3><p>{e(O['vision'])}</p></div><div class="card c2"><h3>Mission</h3><p>{e(O['mission'])}</p></div><div class="card c3"><h3>Motto</h3><p>{e(O['motto'])}</p></div></div></div>
<div style="height:163mm" class="fill">{ph('who-child-doorway','A young child laughing in the doorway of a mud-walled home')}</div></div>{foot(3,'Who we are')}</section>""")
# 4 journey
P.append(f"""<section class="pg" id="journey"><div class="grid two split" style="grid-template-columns:1.25fr 1fr;gap:10mm;margin-bottom:9mm">
<div><div class="kicker">Our journey</div><h2>From a local response to a growing <em>movement of hope.</em></h2><p class="lede">{e(O['origin'])}</p></div>
<div style="height:64mm" class="fill">{ph('journey-covid-food-pack','A food pack of maize flour, rice, cooking oil, vegetables and fruit, as distributed to families during COVID-19')}</div></div>
<div class="tl">{''.join(f'<div class="it {c(i)}"><div class="yr">{e(y)}</div><h3>{e(t)}</h3><p>{e(d)}</p></div>' for i,(y,t,d) in enumerate(C.JOURNEY))}</div>{foot(4,'Our journey')}</section>""")
# 5 founder
def bcard(p, col, w=26, hgt=32, fs=8):
    return f'<div class="card person" style="border-top:1.1mm solid var(--{col});padding:4.2mm"><img src="assets/img/leaders/{p['photo']}.jpg" alt="{e(p['name'])}" style="width:{w}mm;height:{hgt}mm"><div><div class="role">{e(p['role'])}</div><h3 style="font-size:11.5pt;margin:0 0 1.2mm">{e(p['name'])}</h3><p class="muted" style="font-size:{fs}pt;line-height:1.45;margin:0">{e(p['bio'])}</p></div></div>'
P.append(f"""<section class="pg soft" id="founder"><div class="kicker">Founder &amp; leadership</div><h2 style="margin-bottom:4mm">Led with vision, governed with <em>accountability.</em></h2>
<div class="grid two split" style="grid-template-columns:1.15fr 1fr;gap:5mm">
<div class="card person" style="padding:5mm;border-top:1.1mm solid var(--green)"><img src="assets/img/leaders/{F['photo']}.jpg" alt="{e(F['name'])}" style="width:40mm;height:50mm"><div><div class="role">{e(F['role'])}</div><h3 style="font-size:16pt;margin:0 0 1.5mm">{e(F['name'])}</h3><div class="rule" style="margin:2mm 0"></div><p style="font-size:9.4pt;line-height:1.5;margin:0">{e(F['bio'])}</p></div></div>
{bcard(CF,'red',34,43,8.3)}</div>
<div class="kicker" style="margin-top:5mm">Board of Directors</div>
<div class="grid three" style="grid-template-columns:repeat(3,1fr);gap:5mm">{''.join(bcard(p,col) for p,col in zip(C.BOARD,('blue','yel','orange')))}</div>{foot(0,'Founder & leadership')}</section>""")
# 6 governance & team
P.append(f"""<section class="pg" id="structure"><div class="grid two split" style="grid-template-columns:1fr 1.4fr;gap:10mm">
<div><div class="kicker">Governance</div><h2>How the Foundation is <em>governed.</em></h2><p class="muted" style="font-size:9.6pt">Our Constitution, adopted on 21 June 2024, provides for annual general meetings, quarterly Board meetings and monthly staff meetings.</p>
<div class="org" style="margin-top:5mm"><div class="box c4"><b>Members</b><span>Annual general meeting</span></div><div class="ln"></div><div class="box c2"><b>Board of Directors</b><span>Chair: {e(CH['name'])} &middot; Secretary: {e(C.SECRETARY['name'])} &middot; Treasurer: {e(C.TREASURER['name'])}</span></div><div class="ln"></div><div class="box lead"><b>Executive Director</b><span>{e(F['name'])}, Founder</span></div><div class="ln"></div><div class="box c3"><b>Management &amp; Operations</b><span>Meets monthly to review progress</span></div></div></div>
<div><div class="kicker">Management team</div><div class="grid mgmt" style="grid-template-columns:repeat(5,1fr);gap:3mm">{''.join(f'<div class="mini {c(i)}"><img src="assets/img/leaders/{m["photo"]}.jpg" alt="{e(m["name"])}"><b>{e(m["name"])}</b><span>{e(m["role"])}</span></div>' for i,m in enumerate(C.MANAGEMENT))}</div>
<div class="grid two" style="gap:3.5mm;margin-top:6mm">{''.join(f'<div class="card bar {c(i+3)}" style="padding:3.4mm 4.4mm"><h3 style="font-size:10.2pt">{e(a)}</h3><p class="muted" style="font-size:8.4pt;margin:0">{e(b)}</p></div>' for i,(a,b) in enumerate(C.GOVERNANCE))}</div></div></div>{foot(6,'Governance & team')}</section>""")
# 7 values
P.append(f"""<section class="pg soft" id="values"><div class="kicker">Values &amp; approach</div><h2>How we want to <em>work.</em></h2>
<div class="grid three val" style="gap:4mm">{''.join(f'<div class="card {c(i)}"><h3>{e(a)}</h3><p>{e(b)}</p></div>' for i,(a,b) in enumerate(C.VALUES))}</div>
<div class="kicker" style="margin-top:8mm">From support to self-reliance</div><div class="steps">{''.join(f'<div class="step {c(i)}"><i>{i+1:02d}</i><b>{e(a)}</b><span>{e(b)}</span></div>' for i,(a,b) in enumerate(C.APPROACH))}</div>{foot(7,'Values & approach')}</section>""")
# 8-9 programmes (two pages, with photos)
def tile(i):
    t, d = C.PROGRAMMES[i]
    return f'<div class="pt {c(i)}">{ph(f"programme-{i+1:02d}", t, cls="")}<div><i>{i+1:02d}</i><b>{e(t)}</b><span>{e(d)}</span></div></div>'
intro = '<div class="pt intro"><div><div class="kicker">Programme portfolio</div><b>Thirteen connected programme areas, one poverty-eradication mission.</b></div><span>Guided by our Strategic Framework 2026-2030.</span></div>'
P.append(f"""<section class="pg" id="programmes"><div class="prog" style="height:170mm">{intro}{''.join(tile(i) for i in range(7))}</div>{foot(8,'Programme portfolio')}</section>""")
wide = f'<div class="pt wide">{ph("gallery-shared-meal","Children sharing a meal",cls="")}<p>Reach people. Restore hope. Create opportunity. Build resilience. Sustain change.</p></div>'
P.append(f"""<section class="pg" id="programmes-2"><div class="prog" style="height:170mm">{''.join(tile(i) for i in range(7,13))}{wide}</div>{foot(9,'Programme portfolio')}</section>""")
# 10 impact
P.append(f"""<section class="pg dark" id="impact"><div class="grid two split" style="grid-template-columns:1.6fr 1fr;gap:10mm">
<div><div class="kicker">Our impact</div><h2>Turning hope into <em>meaningful change.</em></h2><p style="color:#b9c0bb;max-width:150mm">Impact is measured by the difference our work makes in people&rsquo;s lives. These are the figures recorded in our own programme records.</p>
<div class="nums" style="margin-top:7mm">{''.join(f'<div class="num {c(i)}"><b>{e(a)}</b><span>{e(b)}</span></div>' for i,(a,b) in enumerate(C.IMPACT))}</div>
<p style="font-size:7.8pt;color:#8d948f;margin-top:7mm">{e(C.IMPACT_NOTE)}</p></div>
<div style="height:163mm" class="fill">{ph('gallery-school-pads-celebration','Schoolgirls celebrating with sanitary pads','ph','photos','object-position:40% 50%')}</div></div>{foot(10,'Impact in numbers',True)}</section>""")
# 11 education
S = C.STORIES_EDU
P.append(f"""<section class="pg" id="education"><div class="grid split" style="grid-template-columns:1fr 1fr 1.25fr;gap:7mm;height:168mm">
<div style="position:relative" class="fill">{ph('story-04-before','Before: a boy barefoot in a torn school uniform')}<span class="badge" style="position:absolute;left:4mm;top:4mm;background:#fff;color:var(--red)">Before</span></div>
<div style="position:relative" class="fill">{ph('story-04-after','After: the three boys in new uniforms outside their school')}<span class="badge" style="position:absolute;left:4mm;top:4mm;background:var(--green);color:#fff">After</span></div>
<div style="display:flex;flex-direction:column;justify-content:center"><div class="kicker">Impact story &middot; Education</div><h2>{e(S['title'])}</h2><div><span class="badge">{e(S['date'])}</span></div>{''.join(f'<p class="lede" style="font-size:11.2pt">{e(t)}</p>' for t in S['text'])}
<div class="quote" style="margin-top:4mm">Every child deserves the chance to learn, grow and pursue a better future.</div></div></div>{foot(11,'Education')}</section>""")
# 12 enterprise
P.append(f"""<section class="pg soft" id="enterprise"><div class="kicker">Impact stories &middot; Enterprise &amp; livelihoods</div><h2>Enterprise that <em>outlasts the funding.</em></h2>
<p class="muted" style="max-width:210mm">We measure progress not simply by the number of people trained, but by the extent to which those we support sustain and grow viable economic activities.</p>
<div class="grid four" style="margin-top:5mm">{''.join(f'<div class="sc {c(i)}">{ph(img,n,cls="")}<div><h3>{e(n)}</h3><p>{e(t)}</p></div></div>' for i,(n,img,t) in enumerate(C.STORIES_ENT))}</div>{foot(12,'Enterprise & livelihoods')}</section>""")
# 13 dignity
P.append(f"""<section class="pg" id="dignity"><div class="grid two split" style="grid-template-columns:1fr 2fr;gap:9mm">
<div><div class="kicker">Impact stories &middot; Dignity</div><h2>So that a period never keeps a girl <em>from learning.</em></h2><p class="lede" style="font-size:11.2pt">Every month we provide sanitary pads to around 200 girls, reducing absenteeism, discomfort and stigma, and supporting continued participation in school and community life.</p></div>
<div class="grid three">{''.join(f'<div class="sc {c(i+1)}">{ph(img,n,cls="",style="height:92mm")}<div><h3>{e(n)}</h3><p>{e(t)}</p></div></div>' for i,(n,img,t) in enumerate(C.STORIES_DIGNITY))}</div></div>{foot(13,'Dignity for girls')}</section>""")
# 14 december
P.append(f"""<section class="pg soft" id="december"><div class="kicker">December 2026 outreach</div><h2>Standing with widows and children <em>who need it most.</em></h2>
<div class="grid three" style="margin-top:3mm">{''.join(f'<div class="sc {c(i+2)}">{ph(img,n,cls="",style="height:72mm")}<div><h3>{e(n)}</h3><p>{e(t)}</p></div></div>' for i,(n,img,t) in enumerate(C.DECEMBER))}</div>
<p class="muted" style="font-size:7.8pt;margin-top:3.5mm">Shared with the consent of the families, and made possible by our partners.</p>{foot(14,'December 2026 outreach')}</section>""")
# 15 accountability
P.append(f"""<section class="pg" id="accountability"><div class="grid two split" style="grid-template-columns:1fr 1.3fr;gap:10mm">
<div><div class="kicker">Accountability &amp; safeguarding</div><h2>Trust is one of our most <em>important assets.</em></h2><p class="muted">We accept responsibility for the resources entrusted to us, the people we serve, and the way we document, communicate and learn from our work.</p>
<div class="kicker" style="margin-top:6mm">What we measure</div><div class="chips">{''.join(f'<span>{e(m)}</span>' for m in C.MEL)}</div>
<div class="kicker" style="margin-top:6mm">Institutional policies</div><div class="chips">{''.join(f'<span>{e(m)}</span>' for m in C.POLICIES)}</div></div>
<div class="grid two" style="gap:4mm;align-content:start">{''.join(f'<div class="card bar {c(i)}"><h3>{e(a)}</h3><p class="muted" style="font-size:8.9pt;margin:0">{e(b)}</p></div>' for i,(a,b) in enumerate(C.ACCOUNTABILITY))}
<div style="grid-column:span 2;height:54mm" class="fill">{ph('hero-accountability','Foundation activity')}</div></div></div>{foot(15,'Accountability & safeguarding')}</section>""")
# 17 partner with us + contact
P.append(f"""<section class="pg dark" id="contact"><div class="grid two split" style="grid-template-columns:1.25fr 1fr;gap:12mm">
<div><div class="kicker">Partner with us</div><h2>Help us close the gap between need and <em>capacity.</em></h2><p style="color:#b9c0bb">The demand for support is greater than the resources currently available to us. Responsible partnerships allow us to reach more children, young people, women and widows.</p>
<div class="grid two" style="gap:3.2mm;margin-top:5mm">{''.join(f'<div class="path {c(i)}"><h3>{e(a)}</h3><p>{e(b)}</p></div>' for i,(a,b) in enumerate(C.PATHWAYS))}</div></div>
<div><img src="assets/img/brand/logo-horizontal.png" alt="{e(O['name'])}" style="width:92mm;margin-bottom:7mm">
<div class="contact"><div><b>Call / WhatsApp</b><span>{e(O['phone'])}</span></div><div><b>Email</b><span>{e(O['email'])}</span></div><div><b>Website</b><span>{e(O['web'])}</span></div><div><b>Office</b><span>{e(O['office'])}</span></div><div><b>Postal</b><span>{e(O['postal'])}</span></div><div><b>Registration</b><span>Reg. No. {e(C.REG_NO)}</span></div><div><b>Facebook</b><span>Cistern of Hope Foundation</span></div></div>
<p style="font-family:var(--fb);font-weight:500;color:#E6912B;font-size:14pt;margin-top:8mm">{e(O['motto'])}</p></div></div>{foot(17,'Partner with us',True)}</section>""")
page = f"""<!doctype html><html lang="en-KE"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(O['name'])} | Organisational Profile {e(C.EDITION)}</title>
<meta name="description" content="{e(O['name'])} organisational profile: who we are, our journey, leadership, programmes, impact and how to partner with us.">
<meta property="og:title" content="{e(O['name'])} | Organisational Profile"><meta property="og:image" content="assets/img/brand/logo-stacked.png">
<link rel="icon" href="assets/img/favicon.png"><link rel="stylesheet" href="assets/css/profile.css"></head><body>
<div class="toolbar"><img src="assets/img/brand/logo-compact-white.png" alt="{e(O['name'])}"><nav><a href="{PDF}" download>Download PDF</a><a class="alt" href="{PPTX}" download>Download PowerPoint</a></nav></div>
{chr(10).join(P)}
</body></html>"""
open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(page)
print("Wrote index.html,", len(P), "pages")
