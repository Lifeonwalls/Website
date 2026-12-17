"""Build three pages for lifeonwalls.co.uk (December 2026):

  1. Blog:    /thrive-health-and-wellbeing-centre-salford/
  2. Blog:    /london-in-bloom-2026-fair-street-living-wall/
  3. Project: /university-of-salford-vertical-greening/

Usage: python3 -I build.py <template_raw.html> <out_dir>

<template_raw.html> is the raw content of the live "living wall winter care"
page (4821): its site header, navigation, footer, fonts and GSAP motion are kept
byte for byte; only the BlogPosting JSON-LD and the <main> article are swapped.
Copy is from the client's Google Docs, kept verbatim apart from UK spelling
(metres), the manufacturer's name (Jakob) and links; the "In short" summaries,
key-fact lists, FAQs, captions and schema are additions consistent with it.
"""
import html
import json
import re
import sys

TEMPLATE, OUT = sys.argv[1], sys.argv[2]
BASE = 'https://lifeonwalls.co.uk'
UP = BASE + '/wp-content/uploads/2026/12/'
e = html.escape

# ---------- shared styles (same as the winter care post) ----------
EYEBROW = 'font-size:12px;letter-spacing:.24em;text-transform:uppercase;color:#3F4E0A;margin-bottom:18px'
H2 = ('font-family:var(--d);font-weight:300;font-size:clamp(30px,4.2vw,60px);line-height:1.05;'
      'letter-spacing:-.015em;max-width:22ch;text-wrap:pretty;margin-bottom:clamp(24px,3vw,40px)')
H3 = ('font-family:var(--d);font-weight:400;font-size:clamp(24px,2.4vw,34px);line-height:1.15;'
      'margin:clamp(30px,4vw,50px) 0 16px')
P = 'color:#3A4034;max-width:66ch;text-wrap:pretty;margin-bottom:18px'
SEC = 'padding:clamp(60px,8vw,110px) clamp(18px,4vw,56px)'
ALT = 'border-top:1px solid rgba(63,78,10,.16);background:#EDF1E3;'
WRAP = 'max-width:1200px;margin:0 auto'
TWO = ('display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));'
       'gap:clamp(30px,5vw,80px);align-items:start')
BTN1 = ('display:inline-flex;align-items:center;min-height:48px;padding:0 26px;background:#9BB222;'
        'color:#0B0F0B;border-radius:999px;font-size:13px;letter-spacing:.1em;text-transform:uppercase;font-weight:600')
BTN2 = ('display:inline-flex;align-items:center;min-height:48px;padding:0 26px;border:1px solid rgba(63,78,10,.22);'
        'color:#12160F;border-radius:999px;font-size:13px;letter-spacing:.1em;text-transform:uppercase;font-weight:600')
LINK = 'color:#3F4E0A;border-bottom:1px solid #9BB222'
P_FAQ = 'color:#3A4034;max-width:66ch;text-wrap:pretty;margin:14px 0 0'
H2_CTA = H2.replace('margin-bottom:clamp(24px,3vw,40px)', 'margin-bottom:0')

# ---------- images (WordPress media library, uploaded 16 Dec 2026) ----------
# key: (file stem, width, height, alt, sub-sizes WordPress generated)
L4x3 = [(768, 576), (1024, 768), (1536, 1152)]
P3x4 = [(768, 1024)]
IMG = {
    'sunset':   ('salford-thrive-roof-garden-webnet-climbing-plants-sunset', 1600, 1200, 'Stainless steel Webnet by Life on Walls around the wellbeing roof garden of the Thrive Health and Wellbeing Centre, University of Salford, with young climbing plants at sunset', L4x3),
    'dusk':     ('salford-thrive-roof-garden-webnet-at-dusk', 1600, 1200, 'Stainless steel Webnet by Life on Walls on the roof garden of the Thrive Health and Wellbeing Centre in Salford, lit at dusk with newly planted climbers', L4x3),
    'cables':   ('salford-thrive-north-facade-tensile-cable-installation', 1600, 1200, 'Installation of 11-metre vertical stainless steel tensile cables on the north façade of the Thrive Health and Wellbeing Centre, University of Salford', L4x3),
    'mewp':     ('salford-thrive-centre-tensile-cable-installation-mewp', 1050, 1400, 'Mobile elevating work platform beside the terracotta façade of the Thrive Health and Wellbeing Centre in Salford during tensile cable installation', P3x4),
    'base':     ('salford-thrive-north-facade-cables-climber-planting', 1050, 1400, 'Installer fixing tensile cables at the base of the north façade of the Thrive Health and Wellbeing Centre, with newly planted climbers in the bed below', P3x4),
    'crossing': ('salford-thrive-tensile-cable-crossing-detail', 1050, 1400, 'Close-up of stainless steel tensile cables crossing at a wall fixing on the terracotta north façade of the Thrive Health and Wellbeing Centre, Salford', P3x4),
    'closeup':  ('salford-thrive-roof-garden-webnet-mesh-close-up', 1050, 1400, 'Close-up of stainless steel Webnet with ferrules on the roof garden frame of the Thrive Health and Wellbeing Centre, with timber planters below', P3x4),
    'skyline':  ('salford-thrive-roof-garden-stainless-steel-webnet', 1050, 1400, 'Stainless steel Webnet by Life on Walls enclosing the planted edge of the Thrive Health and Wellbeing Centre roof garden, with the city skyline beyond', P3x4),
    'frame':    ('salford-thrive-webnet-roof-frame-detail', 1050, 1400, 'Stainless steel Webnet fixed to the galvanised steel roof frame of the Thrive Health and Wellbeing Centre, overlooking the street in Salford', P3x4),
    'atrium':   ('salford-thrive-centre-atrium-indoor-planting', 1050, 1400, 'Planted central atrium and staircase inside the Thrive Health and Wellbeing Centre at the University of Salford', P3x4),
    'fair':     ('fair-street-living-wall-rain-garden-london', 1280, 765, 'Fair Street Living Wall at London Bridge, a 30-metre rainwater-fed living wall designed and built by Green Lease, now Life on Walls', [(768, 459), (1024, 612)]),
    'summer':   ('fair-street-living-wall-window-boxes-summer', 640, 480, 'Fair Street Living Wall in summer beneath balconies with red and pink window boxes, London Bridge', []),
    'autumn':   ('fair-street-living-wall-london-bridge-autumn-2026', 1600, 1200, 'Fair Street Living Wall in autumn 2026, still green beneath the balcony, with fallen leaves across the square at London Bridge', L4x3),
}


def url(k): return UP + IMG[k][0] + '.webp'


def srcset(k):
    stem, w, h, _, subs = IMG[k]
    parts = [f'{UP}{stem}-{sw}x{sh}.webp {sw}w' for sw, sh in subs] + [f'{UP}{stem}.webp {w}w']
    return ', '.join(parts)


def img(k, sizes, eager=False, style='width:100%;height:auto'):
    stem, w, h, alt, subs = IMG[k]
    # LiteSpeed lazy-loads every <img> unless told not to: keep the hero eager for LCP.
    load = 'fetchpriority="high" data-no-lazy="1" class="skip-lazy"' if eager else 'loading="lazy"'
    ss = f' srcset="{srcset(k)}" sizes="{sizes}"' if subs else ''
    return (f'<img {load} decoding="async" src="{url(k)}"{ss} alt="{e(alt)}" '
            f'width="{w}" height="{h}"' + (f' style="{style}"' if style else '') + ' />')


def fig(k, cap, sizes='(min-width:1000px) 560px, 100vw', crop=None):
    inner = img(k, sizes)
    if crop:  # fixed aspect box, cropped
        inner = (f'<span style="display:block;aspect-ratio:{crop};overflow:hidden;background:#E1E8D2">'
                 + img(k, sizes, style='width:100%;height:100%;object-fit:cover') + '</span>')
    return (f'<figure data-reveal style="margin:0">{inner}'
            f'<figcaption style="font-size:13px;color:#5A6055;margin-top:10px">{cap}</figcaption></figure>')


COLLAGE_CSS = ('<style>.low-root .lsw-col{display:grid;grid-template-columns:2fr 1fr 1fr 1fr;gap:clamp(8px,1.2vw,16px)}'
               '.low-root .lsw-col>span{position:relative;display:block;overflow:hidden;background:#E1E8D2;border-radius:2px}'
               '.low-root .lsw-col>span:first-child{aspect-ratio:4/3}'
               '.low-root .lsw-col img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}'
               '@media (max-width:760px){.low-root .lsw-col{grid-template-columns:repeat(3,minmax(0,1fr))}'
               '.low-root .lsw-col>span:first-child{grid-column:1/-1}.low-root .lsw-col>span{aspect-ratio:3/4}}</style>')


def collage(big, small, cap):
    """One large landscape photo and three portraits in a row; one shared caption."""
    cells = f'<span>{img(big, "(min-width:1240px) 590px, (min-width:761px) 48vw, 100vw", style="")}</span>'
    cells += ''.join(f'<span>{img(k, "(min-width:1240px) 290px, (min-width:761px) 24vw, 33vw", style="")}</span>' for k in small)
    return (COLLAGE_CSS + f'<figure data-reveal style="margin:clamp(30px,4vw,56px) 0 0"><div class="lsw-col">{cells}</div>'
            f'<figcaption style="font-size:13px;color:#5A6055;margin-top:10px">{cap}</figcaption></figure>')


def p(t): return f'<p data-fade style="{P}">{t}</p>'


def h3(t, top=True):
    st = H3 if top else H3.replace('margin:clamp(30px,4vw,50px) 0 16px', 'margin:0 0 16px')
    return f'<h3 data-fade style="{st}">{t}</h3>'


def a(href, text, ext=False):
    x = ' target="_blank" rel="noopener"' if ext else ''
    return f'<a href="{href}"{x} style="{LINK}">{text}</a>'


def hero(k, crumb, eyebrow, title, sub):
    return f'''<section data-hero data-screen-label="Hero" style="color:#F2F1EA;position:relative;min-height:min(80svh,700px);display:flex;align-items:flex-end;overflow:hidden;isolation:isolate;background:#0B0F0B">
  <div data-hero-media style="position:absolute;inset:0;z-index:-2">{img(k, '100vw', eager=True, style='width:100%;height:100%;object-fit:cover')}</div>
  <div style="position:absolute;inset:0;z-index:-1;background:linear-gradient(180deg,rgba(11,15,11,.78) 0%,rgba(11,15,11,.5) 40%,rgba(11,15,11,.93) 100%)"></div>
  <div style="max-width:1500px;margin:0 auto;width:100%;padding:clamp(130px,18vh,220px) clamp(18px,4vw,56px) clamp(40px,5vw,70px);display:flex;flex-direction:column;gap:clamp(18px,2.4vw,28px)">
    <nav data-fade aria-label="Breadcrumb" style="font-size:11.5px;letter-spacing:.16em;text-transform:uppercase;color:#B4B7AC">{crumb}</nav>
    <p data-fade style="display:flex;align-items:center;gap:14px;font-size:12px;letter-spacing:.24em;text-transform:uppercase;color:#C6DE4E"><span style="display:inline-block;width:38px;height:1px;background:#9BB222"></span>{eyebrow}</p>
    <h1 data-split style="font-family:var(--d);font-weight:300;font-size:clamp(34px,5vw,80px);line-height:1.04;letter-spacing:-.02em;max-width:22ch;text-wrap:balance">{title}</h1>
    <p data-fade style="font-size:clamp(17px,1.35vw,21px);color:#DDDED7;max-width:60ch;text-wrap:pretty">{sub}</p>
  </div>
</section>'''


def crumbs(*items):
    out = []
    for name, href in items:
        out.append(f'<a href="{href}" style="color:#B4B7AC">{name}</a>' if href else name)
    return ' <span style="color:#9BB222">/</span> '.join(out)


def summary(short, paras, toc, byline):
    return f'''<section id="summary" data-screen-label="Summary" style="{SEC}">
  <div style="{WRAP};{TWO}">
    <div>
      <p data-fade style="{EYEBROW}">In short</p>
      <p data-fade style="{P};font-size:clamp(18px,1.3vw,20px);color:#12160F">{short}</p>
      {''.join(p(x) for x in paras)}
    </div>
    <nav data-fade aria-label="On this page" style="background:#EDF1E3;border:1px solid rgba(63,78,10,.16);padding:clamp(24px,3vw,40px)">
      <p style="{EYEBROW}">On this page</p>
      <ol style="list-style:none;padding:0;display:grid;gap:12px">{''.join(f'<li><a href="#{i}" style="{LINK};font-size:16px">{t}</a></li>' for i, t in toc)}</ol>
      <p style="font-size:14px;color:#5A6055;margin-top:22px">{byline}</p>
    </nav>
  </div>
</section>'''


def facts_dl(rows, dark=False):
    c1, c2, ln = ('#C6DE4E', '#F2F1EA', '#9BB222') if dark else ('#3F4E0A', '#12160F', 'rgba(63,78,10,.22)')
    li = ''.join(f'<div style="border-top:1px solid {ln};padding:14px 0;display:grid;gap:4px">'
                 f'<dt style="font-size:11.5px;letter-spacing:.16em;text-transform:uppercase;color:{c1}">{k}</dt>'
                 f'<dd style="margin:0;color:{c2};font-size:17px">{v}</dd></div>' for k, v in rows)
    return (f'<dl data-stagger style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));'
            f'gap:0 clamp(24px,3vw,44px);margin:0">{li}</dl>')


def faq_section(n, title, faqs, more):
    items = ''.join(
        f'      <details style="border-bottom:1px solid rgba(63,78,10,.22);padding:20px 0"><summary style="list-style:none;cursor:pointer;display:flex;justify-content:space-between;gap:20px;align-items:center"><h3 style="font-family:var(--d);font-weight:400;font-size:clamp(20px,1.8vw,25px);line-height:1.25;color:#12160F;margin:0">{e(q)}</h3><span class="lswc-plus" aria-hidden="true" style="font-size:26px;color:#3F4E0A;transition:transform .2s ease;flex:0 0 auto">+</span></summary><p style="{P_FAQ}">{e(ans)}</p></details>\n'
        for q, ans in faqs)
    return f'''<section id="faq" data-screen-label="FAQ" style="{ALT}{SEC}">
  <div style="{WRAP}">
    <p data-fade style="{EYEBROW}">{n} — FAQ</p>
    <h2 data-split style="{H2}">{title}</h2>
    <div data-stagger style="border-top:1px solid rgba(63,78,10,.22)">
{items}    </div>
    <p data-fade style="font-size:15px;color:#5A6055;margin-top:24px">{more}</p>
  </div>
</section>'''


def related(n, cards):
    c = ''.join(
        f'<a href="{href}" data-reveal style="display:grid;gap:12px;align-content:start;color:#12160F">'
        f'<span style="display:block;aspect-ratio:4/3;overflow:hidden;background:#E1E8D2"><img loading="lazy" decoding="async" src="{src}" alt="{e(alt)}" width="{w}" height="{h}" style="width:100%;height:100%;object-fit:cover" /></span>'
        f'<span style="font-size:11.5px;letter-spacing:.16em;text-transform:uppercase;color:#3F4E0A">{tag}</span>'
        f'<span style="font-family:var(--d);font-size:clamp(21px,1.9vw,26px);line-height:1.15">{t}</span></a>'
        for href, src, w, h, alt, tag, t in cards)
    return f'''<section data-screen-label="Related" style="border-top:1px solid rgba(63,78,10,.16);{SEC}">
  <div style="{WRAP}">
    <p data-fade style="{EYEBROW}">{n} — Related</p>
    <h2 data-split style="{H2}">Keep reading.</h2>
    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:clamp(20px,2.4vw,40px)">{c}</div>
  </div>
</section>'''


def cta(title, text, b1, b2):
    return f'''<section data-screen-label="CTA" style="border-top:1px solid rgba(63,78,10,.16);{ALT}{SEC}">
  <div style="{WRAP};display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:clamp(28px,4vw,70px);align-items:end">
    <div><p data-fade style="{EYEBROW}">— Next step</p><h2 data-split style="{H2_CTA}">{title}</h2></div>
    <div data-fade>
      <p style="color:#5A6055;max-width:46ch;margin-bottom:24px;text-wrap:pretty">{text}</p>
      <p style="display:flex;flex-wrap:wrap;gap:12px"><a class="lh-lswc-1" href="{b1[0]}" style="{BTN1}">{b1[1]}</a><a class="lh-lswc-2" href="{b2[0]}" style="{BTN2}">{b2[1]}</a></p>
    </div>
  </div>
</section>'''


ORG = {'@id': BASE + '/#organization'}
REL_MIDDLESEX = (BASE + '/middlesex-university-living-wall/', BASE + '/wp-content/uploads/2026/09/middlesex-university-ritterman-building-living-wall-768x511.webp', 768, 511,
                 'Rain-fed living wall by Life on Walls on the Ritterman Building at Middlesex University, London', 'Project · Education', 'Middlesex University rain-fed living wall')
REL_WATERWISE = (BASE + '/the-landscaper-make-living-walls-waterwise/', BASE + '/wp-content/uploads/2026/11/the-landscaper-make-living-walls-waterwise-spread-768x542.webp', 768, 542,
                 'The Landscaper magazine spread on waterwise living walls by Life on Walls', 'In the press', 'Make living walls waterwise')
REL_WINTER = (BASE + '/living-wall-winter-care/', BASE + '/wp-content/uploads/2026/11/outdoor-living-wall-soho-railway-arch-768x345.webp', 768, 345,
              'Outdoor living wall by Life on Walls beneath a railway bridge in Soho, London', 'Blog · Maintenance', 'How to care for living walls in winter')

PAGES = {}

# =====================================================================
# 1. BLOG: Thrive Health and Wellbeing Centre, University of Salford
# =====================================================================
S_SLUG = 'thrive-health-and-wellbeing-centre-salford'
S_URL = f'{BASE}/{S_SLUG}/'
S_PROJECT = f'{BASE}/university-of-salford-vertical-greening/'
S_TITLE = "Life on Walls contributes to the University of Salford's new £54 million Thrive Health and Wellbeing Centre"
S_DESC = ('Life on Walls installed 330 m² of stainless steel Webnet and 11 m tensile cables for climbing plants at '
          'the Thrive Health and Wellbeing Centre in Salford.')
S_DATE = '2026-12-16'

s_details = [
    ('Project', 'Thrive Health and Wellbeing Centre, University of Salford'),
    ('Client', 'University of Salford'),
    ('Main contractor', 'Kier Construction'),
    ('Architect', 'AHR Architects'),
    ("Life on Walls' contribution", 'Specialist wire structures for vertical greenery'),
    ('Installation area', '330 m² of Webnet and 11-metre-high vertical tensile cables on the north façade'),
    ('System specification', 'Jakob stainless steel Webnet'),
    ('Planting', 'A selection of climbing <em>Lonicera</em>'),
]
s_faqs = [
    ('What did Life on Walls deliver at the Thrive Health and Wellbeing Centre?',
     'Life on Walls created and installed specialist stainless steel wire structures for vertical greenery: approximately 330 m² of Jakob stainless steel Webnet and 11-metre-high vertical tensile cables on the north façade. The structures provide a framework for climbing Lonicera at the University of Salford’s new £54 million health and wellbeing building.'),
    ('What is stainless steel Webnet used for in vertical greening?',
     'Stainless steel Webnet is a flexible cable mesh that gives climbing plants a durable framework to grow across. Unlike a conventional living wall, it supports planting without modules across the whole façade, so greenery can be introduced into architectural spaces and left to establish and mature over time.'),
    ('Which plants will grow on the wire structures in Salford?',
     'The Webnet and tensile cables at the Thrive Health and Wellbeing Centre are planted with a selection of climbing Lonicera (honeysuckle). The climbers are planted below the structures and will grow along the stainless steel framework, developing across the architecture as they establish.'),
    ('Who designed and built the Thrive Health and Wellbeing Centre?',
     'The Thrive Health and Wellbeing Centre was designed by AHR Architects and delivered by Kier Construction for the University of Salford. The approximately 5,500-square-metre building was handed over in December 2026, ahead of its planned opening in January 2027. Life on Walls supplied and installed the wire structures for vertical greenery.'),
    ('When should vertical greening be planned into a building?',
     'Ideally from the outset of the design. Planning planting infrastructure early allows the team to resolve structural requirements, planting conditions, access and long-term maintenance, so features such as living walls, planted architectural elements or wire systems for climbing plants are practical as well as visually appealing.'),
]
s_toc = [('wire-structures', 'Supporting the roof garden'), ('project-details', 'Project details'),
         ('biophilic-design', 'Biophilic design'), ('greener-buildings', 'Greener, healthier buildings'), ('faq', 'FAQ')]

s_body = f'''<article data-lswc>
{hero('dusk', crumbs(('Home', BASE + '/'), ('Blog', BASE + '/blog/'), ('Thrive Health and Wellbeing Centre', None)),
      f'Project news · <time datetime="{S_DATE}">16 December 2026</time> · 4 min read', S_TITLE,
      'Specialist wire structures support the integration of greenery into a landmark health and wellbeing development.')}

{summary("Life on Walls designed and installed specialist stainless steel wire structures at the University of Salford’s new £54 million Thrive Health and Wellbeing Centre: approximately 330 m² of Jakob stainless steel Webnet and 11-metre-high tensile cables on the north façade. Planted with climbing <em>Lonicera</em>, they will carry greenery across the building and its wellbeing roof garden.",
         ["Life on Walls is proud to have contributed to the University of Salford's new £54 million Thrive Health and Wellbeing Centre, a landmark development designed to bring together healthcare education, clinical services, research, and community wellbeing.",
          'Delivered by Kier Construction and designed by AHR Architects, the approximately 5,500-square-metre building was handed over in December 2026, ahead of its planned opening in January 2027.',
          'With biophilic design at the heart of the project, the centre incorporates extensive indoor planting, natural light, outdoor terraces, and a dedicated wellbeing roof garden.'],
         s_toc, f'By the Life on Walls team. See the full <a href="{S_PROJECT}" style="{LINK}">University of Salford project page</a>.')}

<section id="wire-structures" data-screen-label="Wire structures" style="{ALT}{SEC}">
  <div style="{WRAP}">
    <p data-fade style="{EYEBROW}">01 — Our contribution</p>
    <h2 data-split style="{H2}">Supporting the roof garden with bespoke wire structures</h2>
    <div style="{TWO}">
      <div>
        {p('As part of this exciting development, Life on Walls was involved in creating and installing specialist wire structures to support the integration of greenery within the project.')}
        {p('Designed for the health and well-being of the students, the wire structures cover approximately 330 m² and provide a framework for climbing plants and vertical greenery.')}
        {p(f'The installation demonstrates how carefully designed support structures can introduce planting into architectural spaces without requiring a conventional {a(BASE + "/living-wall-systems/", "living wall system")}.')}
        {p('By combining durable materials with a considered approach to planting and maintenance, these structures can help create attractive green features that develop and mature over time.')}
        {p(f'For the systems we used, the installation in detail and more photographs, read our {a(S_PROJECT, "University of Salford vertical greening case study")}.')}
      </div>
      {fig('skyline', 'Stainless steel Webnet around the planted edge of the wellbeing roof garden.', crop='3/4')}
    </div>
    <div style="margin-top:clamp(30px,4vw,56px)">{fig('cables', 'Fixing the 11-metre vertical tensile cables on the north façade.', sizes='(min-width:1240px) 1200px, 100vw')}</div>
  </div>
</section>

<section id="project-details" data-screen-label="Project details" style="border-top:1px solid rgba(63,78,10,.16);background:#0B0F0B;color:#F2F1EA;{SEC}">
  <div style="{WRAP}">
    <p data-fade style="font-size:12px;letter-spacing:.24em;text-transform:uppercase;color:#C6DE4E;margin-bottom:18px">02 — Key facts</p>
    <h2 data-split style="{H2};color:#F2F1EA">Project details</h2>
    {facts_dl(s_details, dark=True)}
  </div>
</section>

<section id="biophilic-design" data-screen-label="Biophilic design" style="{SEC}">
  <div style="{WRAP}">
    <p data-fade style="{EYEBROW}">03 — The building</p>
    <h2 data-split style="{H2}">Biophilic design with wellbeing at its heart</h2>
    <div style="{TWO}">
      <div>
        {p('The Thrive Health and Wellbeing Centre has been designed to create a welcoming environment for students, healthcare professionals, patients, and the wider community.')}
        {p('Its biophilic design incorporates natural materials, extensive greenery across three floors, and a light-filled central atrium featuring a mature ficus tree.')}
        {p('The building also includes a dedicated wellbeing roof garden, supported by founding partner Bupa, which will provide an accessible outdoor space for therapeutic activities, community engagement, and research into the relationship between nature and wellbeing.')}
        {p('The integration of greenery is a key element of the centre\'s wider ambition to create a calm, supportive, and restorative environment.')}
      </div>
      {fig('atrium', 'The planted central atrium inside the centre.', crop='3/4')}
    </div>
  </div>
</section>

<section id="greener-buildings" data-screen-label="Greener buildings" style="{ALT}{SEC}">
  <div style="{WRAP}">
    <p data-fade style="{EYEBROW}">04 — Our view</p>
    <h2 data-split style="{H2}">Creating greener, healthier buildings</h2>
    <div style="max-width:66ch">
        {p(f'For Life on Walls, the project highlights the importance of incorporating planting infrastructure into {a(BASE + "/living-wall-design/", "building design")} from the outset.')}
        {p(f'Whether through conventional living walls, planted architectural features, or specialist wire systems for climbing plants, vertical greenery offers opportunities to introduce nature into spaces where ground-level planting may be limited. Our guide to the {a(BASE + "/types-of-living-walls/", "types of living walls")} compares the options.')}
        {p(f'Careful consideration of structural requirements, planting conditions, access, and long-term {a(BASE + "/living-wall-maintenance/", "maintenance")} helps ensure these features are practical as well as visually appealing.')}
        {p('We\'re delighted to have contributed to this landmark development and to have worked alongside the wider project team in bringing its green spaces to life.')}
    </div>
    {collage('sunset', ('base', 'crossing', 'closeup'), 'On site at the Thrive Health and Wellbeing Centre: young climbers along the roof-garden Webnet at sunset, fixing tensile cables above the new planting on the north façade, a cable crossing at a wall fixing, and the Webnet mesh over the timber planters.')}
  </div>
</section>

{faq_section('05', 'Thrive Health and Wellbeing Centre: common questions', s_faqs,
             f'More answers on systems, irrigation and plant selection are in our {a(BASE + "/living-wall-faqs/", "living wall FAQ")}.')}

{related('06', [
    (S_PROJECT, url('sunset').replace('.webp', '-768x576.webp'), 768, 576, IMG['sunset'][3], 'Project · Education', 'University of Salford: vertical greening'),
    REL_MIDDLESEX, REL_WATERWISE])}

{cta('Looking to incorporate vertical greenery into your next project?',
     'Life on Walls provides bespoke living wall systems, planting support structures, technical expertise, and professional installation services for commercial and architectural projects.',
     (BASE + '/living-wall-systems/', 'Explore our living wall solutions'), (BASE + '/contact-us/', 'Discuss your project'))}
</article>'''

S_GRAPH = [
    {'@type': 'BlogPosting', '@id': S_URL + '#article', 'mainEntityOfPage': S_URL, 'url': S_URL,
     'headline': S_TITLE, 'description': S_DESC,
     'image': [url(k) for k in ('dusk', 'cables', 'skyline', 'sunset', 'atrium', 'base', 'crossing', 'closeup')],
     'datePublished': S_DATE + 'T10:00:00+00:00', 'dateModified': S_DATE + 'T10:00:00+00:00',
     'inLanguage': 'en-GB', 'author': ORG, 'publisher': ORG, 'articleSection': 'Project news',
     'about': [{'@type': 'Place', 'name': 'Thrive Health and Wellbeing Centre, University of Salford',
                'address': {'@type': 'PostalAddress', 'addressLocality': 'Salford', 'addressRegion': 'Greater Manchester', 'addressCountry': 'GB'}},
               {'@type': 'Thing', 'name': 'Vertical greening'}, {'@type': 'Thing', 'name': 'Stainless steel Webnet'},
               {'@type': 'Thing', 'name': 'Biophilic design'}],
     'mentions': [{'@type': 'CollegeOrUniversity', 'name': 'University of Salford'},
                  {'@type': 'Organization', 'name': 'Kier Construction'},
                  {'@type': 'Organization', 'name': 'AHR Architects'},
                  {'@type': 'Organization', 'name': 'Bupa'}],
     'keywords': 'Thrive Health and Wellbeing Centre, University of Salford, vertical greening, stainless steel Webnet, Jakob Webnet, tensile cables, climbing plants, Lonicera, green façade, biophilic design, roof garden'},
    {'@type': 'FAQPage', '@id': S_URL + '#faq',
     'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': ans}} for q, ans in s_faqs]},
]
PAGES['salford-blog'] = dict(slug=S_SLUG, title=S_TITLE, body=s_body, graph=S_GRAPH,
    seo_title='Thrive Health and Wellbeing Centre: Vertical Greening',
    seo_description=S_DESC, focus='Thrive Health and Wellbeing Centre', bctitle='Thrive Health and Wellbeing Centre',
    excerpt='Life on Walls installed 330 m² of stainless steel Webnet and 11-metre tensile cables for climbing plants at the University of Salford’s new £54 million Thrive Health and Wellbeing Centre.',
    og_image='dusk', featured=5068)

# =====================================================================
# 2. BLOG: London in Bloom 2026 Gold, Fair Street Living Wall
# =====================================================================
L_SLUG = 'london-in-bloom-2026-fair-street-living-wall'
L_URL = f'{BASE}/{L_SLUG}/'
L_TITLE = 'Life on Walls celebrates London in Bloom 2026 Gold with landmark Fair Street Living Wall'
L_DESC = ('Team London Bridge wins London in Bloom 2026 Gold. Its Fair Street Living Wall, a 30 m rainwater-fed '
          'living wall, was designed and built by Life on Walls.')
L_DATE = '2026-12-16'
TLB_DIR = 'https://www.teamlondonbridge.co.uk/directory/fair-st-living-wall/'
TLB_NEWS = 'https://www.teamlondonbridge.co.uk/news/team-london-bridge-awarded-gold-and-bid-category-winners-at-london-in-bloom-awards-2/'

l_facts = [
    ('Installed', '2013, as part of the Drain London sustainable urban drainage programme'),
    ('Extended', '2015, to 30 metres in length: London\'s longest green wall at the time, according to Team London Bridge'),
    ('Watering', 'The first living wall in London to incorporate its innovative tank-based rainwater system'),
    ('How it works', 'Rainwater from the building\'s roof runs through drainpipes into vertically stacked planting beds'),
    ('Planting', 'A variety of vegetation, including ivy and mosses'),
    ('Concept', 'Green Infrastructure Consultancy'),
    ('Design and build', 'Green Lease, now trading as Life on Walls'),
    ('Award', 'Team London Bridge: RHS London in Bloom 2026 Gold (fourth in a row) and BID Category Winner'),
]
l_faqs = [
    ('What did Team London Bridge win at London in Bloom 2026?',
     'At the RHS London in Bloom 2026 Awards, Team London Bridge secured its fourth consecutive Gold award and was named a Business Improvement District (BID) Category Winner. The award recognises its wider urban greening programme, which includes the Fair Street Living Wall designed and built by Green Lease, now Life on Walls.'),
    ('What is the Fair Street Living Wall?',
     'The Fair Street Living Wall is a vertical rain garden near London Bridge. It was installed in 2013 as part of the Drain London sustainable urban drainage programme and extended in 2015 to 30 metres, making it London’s longest green wall at the time, according to Team London Bridge. Green Lease, now Life on Walls, designed and built it.'),
    ('How is the Fair Street Living Wall watered?',
     'Rather than relying solely on mains-fed irrigation, the wall captures rainwater from the building’s roof and channels it through drainpipes into vertically stacked planting beds. It was the first living wall in London to incorporate this tank-based rainwater system, combining planting with sustainable urban drainage principles.'),
    ('Which plants grow on the Fair Street Living Wall?',
     'The rainwater-fed system supports a variety of vegetation, including ivy and mosses. More than a decade after its original installation, the wall shows how appropriate planting, long-term maintenance and adaptable infrastructure help a living wall keep performing in a dense urban setting.'),
    ('Can a living wall be watered with rainwater?',
     'Yes. Fair Street shows how rainwater collection can be integrated directly into the planting system so a living wall makes productive use of the water available. Water management, plant health, structural requirements and ongoing care all need to be considered together for long-term performance.'),
]
l_toc = [('fair-street', 'Fair Street Living Wall'), ('key-facts', 'Key facts'),
         ('water-efficiency', 'Water efficiency and longevity'), ('london-bridge', 'A greener London Bridge'), ('faq', 'FAQ')]

l_body = f'''<article data-lswc>
{hero('fair', crumbs(('Home', BASE + '/'), ('Blog', BASE + '/blog/'), ('London in Bloom 2026', None)),
      f'Award news · <time datetime="{L_DATE}">16 December 2026</time> · 4 min read', L_TITLE,
      "A pioneering rainwater-fed living wall designed and built by Green Lease forms part of Team London Bridge's award-winning urban greening programme.")}

{summary('Team London Bridge won Gold at the RHS London in Bloom 2026 Awards, its fourth in a row, and was named BID Category Winner. Its greening programme includes the Fair Street Living Wall: a 30-metre vertical rain garden, installed in 2013 and fed by rainwater from the roof, that was designed and built by Green Lease, now Life on Walls.',
         ["Life on Walls is proud to celebrate Team London Bridge's success at the RHS London in Bloom 2026 Awards, where the organisation secured its fourth consecutive Gold award and was named a Business Improvement District (BID) Category Winner.",
          'The recognition celebrates the collective efforts of Team London Bridge and its partners to create greener, more biodiverse, and climate-resilient urban spaces.',
          'Among the area\'s established green infrastructure projects is the Fair Street Living Wall, an innovative vertical rain garden originally designed and built by Green Lease, now trading as Life on Walls.'],
         l_toc, 'By the Life on Walls team, who designed and built the Fair Street Living Wall as Green Lease.')}

<section id="fair-street" data-screen-label="Fair Street" style="{ALT}{SEC}">
  <div style="{WRAP}">
    <p data-fade style="{EYEBROW}">01 — The wall</p>
    <h2 data-split style="{H2}">Fair Street Living Wall: A pioneering vertical rain garden in London</h2>
    <div style="{TWO}">
      <div>
        {p('Installed in 2013 as part of the Drain London sustainable urban drainage programme, Fair Street Living Wall was designed to bring greenery into the urban environment while making practical use of rainwater.')}
        {p('The installation was extended in 2015 to reach an impressive 30 metres in length, making it London\'s longest green wall at the time, according to Team London Bridge.')}
        {p('It was also the first living wall in London to incorporate its innovative tank-based rainwater system.')}
        {p('Rather than relying solely on mains-fed irrigation, the design captures rainwater from the building\'s roof and channels it through drainpipes into vertically stacked planting beds.')}
        {p('The system supports a variety of vegetation, including ivy and mosses, demonstrating how a living wall can combine planting with sustainable urban drainage principles.')}
        {p('The project was originally conceived by the Green Infrastructure Consultancy, with Green Lease (now Life on Walls) responsible for designing and building the living wall system.')}
      </div>
      {fig('summer', 'Fair Street Living Wall in summer, beneath the balcony window boxes.', sizes='(min-width:1000px) 560px, 100vw')}
    </div>
  </div>
</section>

<section id="key-facts" data-screen-label="Key facts" style="border-top:1px solid rgba(63,78,10,.16);background:#0B0F0B;color:#F2F1EA;{SEC}">
  <div style="{WRAP}">
    <p data-fade style="font-size:12px;letter-spacing:.24em;text-transform:uppercase;color:#C6DE4E;margin-bottom:18px">02 — Key facts</p>
    <h2 data-split style="{H2};color:#F2F1EA">Fair Street Living Wall at a glance</h2>
    {facts_dl(l_facts, dark=True)}
  </div>
</section>

<section id="water-efficiency" data-screen-label="Water efficiency" style="{SEC}">
  <div style="{WRAP}">
    <p data-fade style="{EYEBROW}">03 — Our approach</p>
    <h2 data-split style="{H2}">Designing living walls for water efficiency and longevity</h2>
    <div style="{TWO}">
      <div>
        {p('Fair Street demonstrates an approach that remains central to Life on Walls today: combining greenery with practical engineering and efficient resource management.')}
        {p(f'By integrating rainwater collection directly into the planting system, the project shows how vertical greening can make productive use of available water while introducing vegetation into densely developed urban areas. We explore this further in {a(BASE + "/the-landscaper-make-living-walls-waterwise/", "Make living walls waterwise")}, and in our {a(BASE + "/middlesex-university-living-wall/", "rain-fed living wall at Middlesex University")}.')}
        {p(f'More than a decade after its original installation, Fair Street also highlights the importance of long-term {a(BASE + "/living-wall-maintenance/", "maintenance")}, appropriate planting, and adaptable infrastructure.')}
        {p('For Life on Walls, creating successful living walls means considering more than their initial appearance. Water management, plant health, structural requirements, and ongoing care all play an important role in supporting long-term performance.')}
      </div>
      {fig('autumn', 'Fair Street Living Wall in autumn 2026, more than a decade after installation.', crop='4/3')}
    </div>
  </div>
</section>

<section id="london-bridge" data-screen-label="London Bridge" style="{ALT}{SEC}">
  <div style="{WRAP}">
    <p data-fade style="{EYEBROW}">04 — The award</p>
    <h2 data-split style="{H2}">Celebrating a greener, more resilient London Bridge</h2>
    {p("Team London Bridge's Gold and BID Category success in 2026 recognises a much wider programme of urban greening initiatives across the neighbourhood.")}
    {p("Projects including Druid Street Gardens, Potters Fields Park, Gibbon's Rents, and Putting Down Roots have contributed to greener public spaces, with climate-resilient planting particularly important following London's challenging, hot, and dry summer.")}
    {p('The award also highlights the value of long-term collaboration between local organisations, designers, landscape professionals, contractors, and community partners.')}
    {p("We're delighted that Fair Street Living Wall, a project designed and built by Life on Walls, remains part of this wider green infrastructure network, and proud to see Team London Bridge's continued commitment to sustainable urban greening recognised.")}
    {p('Congratulations to Team London Bridge and all the partners involved in this fantastic achievement!')}
    <h3 data-fade style="{H3}">Discover more</h3>
    <ul data-stagger style="list-style:none;padding:0;margin:0;display:grid;gap:12px;max-width:66ch">
      <li>{a(TLB_DIR, 'Explore the Fair Street Living Wall project', ext=True)} <span style="color:#5A6055">(Team London Bridge)</span></li>
      <li>{a(TLB_NEWS, "Read Team London Bridge's London in Bloom 2026 award announcement", ext=True)}</li>
    </ul>
  </div>
</section>

{faq_section('05', 'Fair Street and London in Bloom: common questions', l_faqs,
             f'More answers on irrigation, load and plant selection are in our {a(BASE + "/living-wall-faqs/", "living wall FAQ")}.')}

{related('06', [REL_WATERWISE, REL_MIDDLESEX, REL_WINTER])}

{cta('Planning a water-efficient living wall or green infrastructure project?',
     'At Life on Walls, we combine specialist living wall design, installation, irrigation expertise, and ongoing maintenance to deliver bespoke solutions for commercial buildings and urban spaces.',
     (BASE + '/contact-us/', 'Discuss your project'), (BASE + '/living-wall-maintenance/', 'Maintenance services'))}
</article>'''

L_GRAPH = [
    {'@type': 'BlogPosting', '@id': L_URL + '#article', 'mainEntityOfPage': L_URL, 'url': L_URL,
     'headline': L_TITLE, 'description': L_DESC,
     'image': [url(k) for k in ('fair', 'autumn', 'summer')],
     'datePublished': L_DATE + 'T10:30:00+00:00', 'dateModified': L_DATE + 'T10:30:00+00:00',
     'inLanguage': 'en-GB', 'author': ORG, 'publisher': ORG, 'articleSection': 'Award news',
     'about': [{'@type': 'LandmarksOrHistoricalBuildings', 'name': 'Fair Street Living Wall', 'url': TLB_DIR,
                'address': {'@type': 'PostalAddress', 'streetAddress': 'Fair Street', 'addressLocality': 'London', 'addressCountry': 'GB'}},
               {'@type': 'Event', 'name': 'RHS London in Bloom 2026 Awards', 'startDate': '2026', 'eventStatus': 'https://schema.org/EventScheduled', 'location': {'@type': 'Place', 'name': 'London', 'address': {'@type': 'PostalAddress', 'addressLocality': 'London', 'addressCountry': 'GB'}}},
               {'@type': 'Thing', 'name': 'Rainwater-fed living walls'}, {'@type': 'Thing', 'name': 'Sustainable urban drainage'}],
     'mentions': [{'@type': 'Organization', 'name': 'Team London Bridge', 'url': 'https://www.teamlondonbridge.co.uk/'},
                  {'@type': 'Organization', 'name': 'Green Infrastructure Consultancy'}],
     'citation': [TLB_DIR, TLB_NEWS],
     'keywords': 'Fair Street Living Wall, London in Bloom 2026, Team London Bridge, rainwater-fed living wall, vertical rain garden, sustainable urban drainage, Drain London, Green Lease, living wall London Bridge'},
    {'@type': 'FAQPage', '@id': L_URL + '#faq',
     'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': ans}} for q, ans in l_faqs]},
]
PAGES['london-in-bloom-blog'] = dict(slug=L_SLUG, title=L_TITLE, body=l_body, graph=L_GRAPH,
    seo_title='London in Bloom 2026 Gold: Fair Street Living Wall',
    seo_description=L_DESC, focus='Fair Street Living Wall', bctitle='London in Bloom 2026',
    excerpt='Team London Bridge wins RHS London in Bloom 2026 Gold and BID Category Winner. Its Fair Street Living Wall, a 30-metre rainwater-fed vertical rain garden, was designed and built by Green Lease, now Life on Walls.',
    og_image='fair', featured=5077)

# =====================================================================
# 3. PROJECT: University of Salford (portfolio page)
# =====================================================================
P_SLUG = 'university-of-salford-vertical-greening'
P_URL = S_PROJECT
P_TITLE = 'University of Salford: Vertical Greening and Stainless Steel Wire Structures'
P_DESC = ('University of Salford vertical greening by Life on Walls: 330 m² of stainless steel Webnet and 11 m '
          'tensile cables for climbing plants at the Thrive Centre.')

p_details = [
    ('Location', 'University of Salford, Greater Manchester'),
    ('Project', 'Thrive Health and Wellbeing Centre'),
    ('Client', 'University of Salford'),
    ('Main contractor', 'Kier Construction'),
    ('Architect', 'AHR Architects'),
    ('Life on Walls scope', 'Specialist wire structures for vertical greening'),
    ('Installation', '330 m² stainless steel Webnet'),
    ('Additional system', '11 m high tensile cables, north façade'),
    ('Material', 'Jakob stainless steel Webnet'),
    ('Planting', 'Climbing <em>Lonicera</em>'),
    ('Completion', 'December 2026'),
]
p_faqs = [
    ('What vertical greening did Life on Walls install at the University of Salford?',
     'At the Thrive Health and Wellbeing Centre, Life on Walls created and installed 330 m² of Jakob stainless steel Webnet and 11-metre-high vertical tensile cables on the north façade. The wire structures support climbing Lonicera (honeysuckle), which will establish and develop across the building over time.'),
    ('How is a stainless steel wire trellis different from a living wall?',
     'A living wall holds plants in modules across the whole façade. Stainless steel Webnet and cable trellis structures instead give climbing plants a durable framework to grow along, so a building can be greened without planting modules across the entire façade, while long-term maintenance can still be planned in.'),
    ('When was the Thrive Health and Wellbeing Centre completed?',
     'The 5,500 m² building, designed by AHR Architects and built by Kier Construction, was completed in December 2026 and is scheduled to open in January 2027. It brings together healthcare education, research, clinical services and community wellbeing at the University of Salford.'),
]

GALLERY = [  # (image, caption, aspect ratio, columns of 4)
    ('sunset', 'Webnet and young climbers on the wellbeing roof garden at sunset.', '16/9', 4),
    ('dusk', 'The roof garden Webnet lit at dusk.', '4/3', 2),
    ('cables', 'Fixing the 11 m vertical tensile cables on the north façade.', '4/3', 2),
    ('skyline', 'Stainless steel Webnet along the planted roof edge.', '3/4', 1),
    ('closeup', 'Webnet close-up: stainless steel cables joined by ferrules.', '3/4', 1),
    ('frame', 'Webnet fixed to the galvanised roof frame.', '3/4', 1),
    ('mewp', 'Working from a mobile elevating work platform.', '3/4', 1),
    ('base', 'Tensile cables fixed at the base, with climbers planted below.', '3/4', 1),
    ('atrium', 'The planted central atrium inside the centre.', '3/4', 1),
    ('crossing', 'Cable crossing detail on the terracotta façade.', '4/3', 2),
]


def gallery():
    sz = {4: '(min-width:1240px) 1200px, 100vw', 2: '(min-width:760px) 600px, 100vw', 1: '(min-width:760px) 300px, 50vw'}
    cells = ''.join(
        f'<figure data-reveal class="g{span}" style="margin:0;grid-column:span {span}">'
        f'<span style="display:block;aspect-ratio:{ratio};overflow:hidden;background:#E1E8D2">{img(k, sz[span], style="width:100%;height:100%;object-fit:cover")}</span>'
        f'<figcaption style="margin-top:10px;font-size:13px;color:#5A6055">{cap}</figcaption></figure>'
        for k, cap, ratio, span in GALLERY)
    return (f'<div class="lsw-gal" style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));grid-auto-flow:dense;gap:clamp(14px,2vw,28px);align-items:start">{cells}</div>')


p_body = f'''<article data-lswc>
{hero('sunset', crumbs(('Home', BASE + '/'), ('Portfolio', BASE + '/living-wall-projects/'), ('University of Salford', None)),
      'Education · Vertical greening · Salford', 'University of Salford: Vertical Greening &amp; Stainless Steel Wire Structures',
      '330 m² of stainless steel Webnet and 11-metre-high tensile cable structures supporting climbing greenery at the new Thrive Health and Wellbeing Centre.')}

<section data-screen-label="Facts" style="border-bottom:1px solid rgba(63,78,10,.16)">
  <dl style="max-width:1500px;margin:0 auto;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(50%,180px),1fr))">{''.join(f'<div data-fade style="padding:24px clamp(18px,2.5vw,34px);border-right:1px solid rgba(63,78,10,.16)"><dt style="font-size:11.5px;letter-spacing:.16em;text-transform:uppercase;color:#3F4E0A">{k}</dt><dd style="margin:8px 0 0;font-family:var(--d);font-size:clamp(19px,1.6vw,25px)">{v}</dd></div>' for k, v in [('Client', 'University of Salford'), ('Sector', 'Education, health'), ('Location', 'Salford'), ('Scope', 'Wire structures for climbers'), ('Completed', 'December 2026')])}</dl>
</section>

<section id="overview" data-screen-label="Overview" style="{SEC}">
  <div style="{WRAP};{TWO}">
    <div>
      <p data-fade style="{EYEBROW}">In short</p>
      <p data-fade style="{P};font-size:clamp(18px,1.3vw,20px);color:#12160F">Life on Walls created and installed 330 m² of Jakob stainless steel Webnet and 11-metre-high vertical tensile cables at the University of Salford’s Thrive Health and Wellbeing Centre. The wire structures carry climbing <em>Lonicera</em> across the roof garden and north façade, adding greenery without a conventional living wall build-up.</p>
      <h2 data-split style="{H2};margin-top:clamp(30px,4vw,50px)">Project overview</h2>
      {p("Life on Walls contributed to the University of Salford's new £54 million Thrive Health and Wellbeing Centre, delivering specialist <strong>stainless steel wire structures for vertical greening</strong>.")}
      {p('Designed by AHR Architects and constructed by Kier Construction, the 5,500 m² building brings together healthcare education, research, clinical services, and community wellbeing. Completed in December 2026, the centre is scheduled to open in January 2027.')}
      {p('With biophilic design at its heart, the development incorporates indoor planting, outdoor terraces, and a dedicated wellbeing roof garden.')}
    </div>
    {fig('skyline', 'Stainless steel Webnet enclosing the planted edge of the wellbeing roof garden.', crop='3/4')}
  </div>
</section>

<section id="solution" data-screen-label="Solution" style="{ALT}{SEC}">
  <div style="{WRAP}">
    <p data-fade style="{EYEBROW}">01 — Our solution</p>
    <h2 data-split style="{H2}">Our solution</h2>
    <div style="{TWO}">
      <div>
        {p('Life on Walls created and installed <strong>330 m² of Jakob stainless steel Webnet</strong>, alongside <strong>11-metre-high vertical tensile cables on the building\'s north façade</strong>.')}
        {p('These specialist wire support systems provide a durable framework for climbing <em>Lonicera</em> (honeysuckle), allowing the planting to establish and develop across the architectural structure over time.')}
        {p(f'Unlike conventional planted {a(BASE + "/living-wall-systems/", "living wall systems")}, stainless steel Webnet and cable trellis structures support climbing plants without requiring planting modules across the entire façade.')}
        {p('The result is a flexible vertical greening solution that integrates planting into the building\'s architecture while allowing long-term maintenance requirements to be considered.')}
        <h3 data-fade style="{H3}">What we delivered</h3>
        <ul data-stagger style="list-style:none;margin:0;padding:0;display:grid;gap:12px;max-width:66ch;color:#3A4034">
          <li style="display:flex;gap:12px"><span style="color:#3F4E0A">—</span><span>330 m² of Jakob stainless steel Webnet around the wellbeing roof garden</span></li>
          <li style="display:flex;gap:12px"><span style="color:#3F4E0A">—</span><span>11-metre-high vertical tensile cables on the north façade</span></li>
          <li style="display:flex;gap:12px"><span style="color:#3F4E0A">—</span><span>A support framework for climbing <em>Lonicera</em> (honeysuckle)</span></li>
          <li style="display:flex;gap:12px"><span style="color:#3F4E0A">—</span><span>Design, supply and installation by Life on Walls</span></li>
        </ul>
      </div>
      {fig('cables', 'Installing the 11-metre vertical tensile cables on the north façade.', crop='4/3')}
    </div>
  </div>
</section>

<section id="project-details" data-screen-label="Project details" style="border-top:1px solid rgba(63,78,10,.16);background:#0B0F0B;color:#F2F1EA;{SEC}">
  <div style="{WRAP}">
    <p data-fade style="font-size:12px;letter-spacing:.24em;text-transform:uppercase;color:#C6DE4E;margin-bottom:18px">02 — Project details</p>
    <h2 data-split style="{H2};color:#F2F1EA">Project details</h2>
    {facts_dl(p_details, dark=True)}
  </div>
</section>

<section id="long-term" data-screen-label="Long-term greenery" style="{SEC}">
  <div style="{WRAP};{TWO};align-items:center">
    <div>
      <p data-fade style="{EYEBROW}">03 — The approach</p>
      <h2 data-split style="{H2}">Designed to support long-term greenery</h2>
      {p('The project demonstrates how <strong>bespoke wire trellis systems and climbing plant supports</strong> can introduce greenery to commercial buildings without a conventional living wall build-up.')}
      {p(f'By integrating durable stainless steel support structures into the building design, the installation creates a framework for climbing vegetation to develop naturally, contributing to the project\'s wider biophilic design ambitions. Read the story behind the project in our {a(S_URL, "Thrive Health and Wellbeing Centre article")}.')}
    </div>
    {fig('dusk', 'The roof garden Webnet lit at dusk, with newly planted climbers.', crop='4/3')}
  </div>
</section>

<section id="gallery" data-screen-label="Gallery" style="{ALT}{SEC}">
  <div style="{WRAP}">
    <p data-fade style="{EYEBROW}">04 — Gallery</p>
    <h2 data-split style="{H2}">The structures on site.</h2>
    {gallery()}
  </div>
</section>

{faq_section('05', 'University of Salford project: common questions', p_faqs,
             f'More answers are in our {a(BASE + "/living-wall-faqs/", "living wall FAQ")}, or see the {a(BASE + "/living-wall-projects/", "full portfolio")}.')}

{related('06', [
    (S_URL, url('dusk').replace('.webp', '-768x576.webp'), 768, 576, IMG['dusk'][3], 'Blog · Project news', 'Life on Walls at the Thrive Health and Wellbeing Centre'),
    REL_MIDDLESEX,
    (BASE + '/marriott-grosvenor-square-living-facade/', BASE + '/wp-content/uploads/2026/03/Mariott-768x576.webp', 768, 576, 'Large-scale living façade in the Marriott Grosvenor Square courtyard', 'Project · Hospitality', 'Marriott Grosvenor Square living façade')])}

{cta('Have a similar project?',
     'Life on Walls designs, supplies, and installs bespoke vertical greening solutions, including aluminium living wall systems, stainless steel cable trellis systems, and specialist planting support structures.',
     (BASE + '/contact-us/', 'Discuss your project'), (BASE + '/living-wall-projects/', 'Full portfolio'))}
</article>'''

P_GRAPH = [
    {'@type': 'CreativeWork', '@id': P_URL + '#project', 'name': 'University of Salford: Thrive Health and Wellbeing Centre vertical greening',
     'description': P_DESC, 'url': P_URL, 'mainEntityOfPage': P_URL, 'inLanguage': 'en-GB',
     'creator': ORG, 'publisher': ORG, 'dateCreated': '2026-12', 'datePublished': '2026-12-16',
     'image': [url(g[0]) for g in GALLERY],
     'locationCreated': {'@type': 'Place', 'name': 'Thrive Health and Wellbeing Centre, University of Salford',
                         'address': {'@type': 'PostalAddress', 'addressLocality': 'Salford', 'addressRegion': 'Greater Manchester', 'addressCountry': 'GB'}},
     'about': [{'@type': 'Thing', 'name': 'Vertical greening'}, {'@type': 'Thing', 'name': 'Stainless steel Webnet'},
               {'@type': 'Thing', 'name': 'Tensile cable trellis'}, {'@type': 'Thing', 'name': 'Climbing plants'}],
     'funder': {'@type': 'CollegeOrUniversity', 'name': 'University of Salford'},
     'contributor': [{'@type': 'Organization', 'name': 'Kier Construction'}, {'@type': 'Organization', 'name': 'AHR Architects'}],
     'material': 'Jakob stainless steel Webnet; stainless steel tensile cables',
     'keywords': 'University of Salford vertical greening, Thrive Health and Wellbeing Centre, stainless steel Webnet, Jakob Webnet, tensile cable trellis, climbing plant supports, green façade, Lonicera'},
    {'@type': 'FAQPage', '@id': P_URL + '#faq',
     'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': ans}} for q, ans in p_faqs]},
]
PAGES['salford-project'] = dict(slug=P_SLUG, title='University of Salford', body=p_body, graph=P_GRAPH,
    seo_title='University of Salford Vertical Greening | Case Study',
    seo_description=P_DESC, focus='University of Salford vertical greening', bctitle='University of Salford',
    excerpt='330 m² of stainless steel Webnet and 11-metre-high tensile cable structures supporting climbing greenery at the University of Salford’s Thrive Health and Wellbeing Centre.',
    og_image='sunset', featured=5067)

# ---------- splice into the site template ----------
tpl = open(TEMPLATE).read()
a0 = tpl.find('<script type="application/ld+json">{"@context":"https://schema.org","@graph":[{"@type":"BlogPosting"')
a1 = tpl.find('</script>', a0) + len('</script>')
m0 = tpl.find('<main id="main">')
m1 = tpl.find('</article>') + len('</article>')
assert a0 > 0 and m0 > a1 and tpl.count('<main id="main">') == 1 and tpl.count('</article>') == 1

GAL_CSS = ('<style>@media (max-width:760px){.low-root .lsw-gal{grid-template-columns:repeat(2,minmax(0,1fr))!important}'
           '.low-root .lsw-gal .g4,.low-root .lsw-gal .g2{grid-column:span 2!important}}</style>')

for key, pg in PAGES.items():
    ld = '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@graph': pg['graph']},
                                                              ensure_ascii=False, separators=(',', ':')) + '</script>'
    if key == 'salford-project':
        ld += GAL_CSS
    content = tpl[:a0] + ld + tpl[a1:m0] + '<main id="main">\n' + pg['body'] + tpl[m1:]
    words = len(re.sub(r'<[^>]+>', ' ', pg['body']).split())
    open(f'{OUT}/{key}.html', 'w').write(content)
    meta = {k: v for k, v in pg.items() if k not in ('body', 'graph')}
    meta['og_image'] = url(pg['og_image'])
    meta['url'] = f"{BASE}/{pg['slug']}/"
    meta['words'] = words
    open(f'{OUT}/{key}.meta.json', 'w').write(json.dumps(meta, indent=2, ensure_ascii=False))
    print(key, len(content), 'title', len(pg['seo_title']), 'desc', len(pg['seo_description']), 'words', words)
