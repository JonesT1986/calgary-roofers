#!/usr/bin/env python3
"""Builds calgary-roofers.com into ./public (a plain static site).

    python3 build.py

Settings:  src/site.json     (brand, phone, form address)
Content:   src/content.py    (services, pricing, FAQs, five towns)
           src/towns.json    (researched data for Langdon, High River, Bragg Creek)
Look:      src/style.css, src/logo.svg, src/logo-white.svg, src/icon.svg, src/brand/ (favicons, share image). Master logo kit and guide: brand/

Deploy the project folder with the Vercel CLI: `vercel` for a preview,
`vercel --prod` to go live. Vercel serves ./public as-is; there is no build step.
"""
import html, json, re, shutil, sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT / "src"))
import content as C  # noqa: E402

SITE = json.loads((ROOT / "src" / "site.json").read_text())
BRAND, CITY, DOMAIN = SITE["brand"], SITE["city"], SITE["domain"]
BASE = f"https://{DOMAIN}"
PHONE = SITE.get("phone", "").strip()
TODAY = date.today().isoformat()
PUB = ROOT / "public"
PAGES = []

U = "https://images.unsplash.com/photo-%s?auto=format&fit=crop&w=%d&q=75"
IMG = {  # same photos the site already uses
    "roof-replacement": "1633759593085-1eaeb724fc88", "roof-repair": "1643225523483-e2c434191bba",
    "hail-storm-damage": "1595810033299-5a6fcda2aa71", "metal-roofing": "1780445392484-5fb7d5610708",
    "emergency-roofing": "1786295866836-2949bbd847cd", "roof-inspection": "1632759145351-1d592919f522",
    "siding": "1773101883541-42a4881daef3", "eavestroughs-soffit-fascia": "1779755376652-22ca6eba86b8",
    "skylights": "1775425781779-d1f949de4003",
}
# Planning ranges carried over from the existing site. Not independently verified.
PRICES = [
    ("roof-replacement", "$9,000 – $22,000", "for a typical home"),
    ("roof-repair", "$300 – $1,800", "for most repairs"),
    ("hail-storm-damage", "$500 – $2,500", "out of pocket on most approved claims (your deductible)"),
    ("metal-roofing", "$18,000 – $45,000", "for a typical home"),
    ("emergency-roofing", "$300 – $1,200", "for most emergency tarping and temporary repairs"),
    ("roof-inspection", "$150 – $450", "for a typical inspection"),
    ("siding", "$12,000 – $40,000", "for a typical home"),
    ("eavestroughs-soffit-fascia", "$8 – $20", "per linear foot for seamless eavestroughs"),
    ("skylights", "$900 – $3,500", "per skylight installed"),
    ("flat-roofing", "$8 – $18", "per square foot for a new membrane"),
]
PRICES_HOME = [p for p in PRICES if p[0] in ("flat-roofing", "roof-repair", "roof-replacement", "hail-storm-damage", "roof-inspection", "emergency-roofing")]
PRICES_HOME.sort(key=lambda p: p[0] != "flat-roofing")
NAV = [("/", "Home"), ("/services/flat-roofing/", "Flat Roofing"), ("/services/", "All Services"), ("/pricing/", "Pricing"),
       ("/service-areas/", "Service Areas"), ("/faq/", "FAQ"), ("/contact/", "Free Quote")]


def e(s):
    return html.escape(s, quote=True)


def strip_tags(s):
    return re.sub(r"<[^>]+>", "", s)


def first_sentence(s):
    return strip_tags(s).split(". ")[0].rstrip(".") + "."


def load_towns():
    raw = (ROOT / "src" / "towns.json").read_text()
    for old, new in C.TOWN_REWORDS:
        raw = raw.replace(json.dumps(old)[1:-1], json.dumps(new)[1:-1])
    data = json.loads(raw)["towns"]
    towns = {}
    for slug, t in C.OTHER_TOWNS.items():
        towns[slug] = {"name": t["name"], "intro": t["intro"], "heading": f"What {t['name']} roofs deal with",
                       "local": t["local"], "areas_line": t["areas_line"], "faqs": t["faqs"]}
    for slug, t in data.items():
        c = t["copy"]
        towns[slug] = {"name": t["name"], "intro": c["intro"], "heading": c["local_section_heading"],
                       "local": c["local_section"], "areas_line": c["areas_line"],
                       "faqs": [(f["q"], f["a"]) for f in t["faqs"]]}
    return {slug: towns[slug] for slug in C.TOWN_ORDER}


TOWNS = load_towns()
SVC = {s["slug"]: s for s in C.SERVICES}


# ---------- shared pieces ----------

def schema(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>\n"


def faq_schema(faqs):
    return schema({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}}
        for q, a in faqs]})


def crumbs_schema(trail):
    return schema({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": name, "item": BASE + path}
        for i, (path, name) in enumerate(trail)]})


def head(title, meta, path):
    url = BASE + path
    return f"""<!DOCTYPE html>
<html lang="en-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(meta)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{e(BRAND)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(meta)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/brand/og-image-1200x630.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0f2a43">
<link rel="icon" href="/icon.svg" type="image/svg+xml">
<link rel="icon" href="/brand/favicon.ico" sizes="48x48">
<link rel="apple-touch-icon" href="/brand/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="stylesheet" href="/style.css">
</head>
<body>
"""


def cta_label():
    return f"Call {PHONE}" if PHONE else "Get a Free Quote"


def cta_href():
    return "tel:" + re.sub(r"[^0-9+]", "", PHONE) if PHONE else "/contact/"


def header(path):
    cur = ' aria-current="page"'
    links = "".join(f'<a href="{h}"{cur if h == path else ""}>{l}</a>' for h, l in NAV)
    return f"""<div class="util"><div class="wrap util-bar"><span>Flat roof repair and replacement · Free quotes · Calgary &amp; surrounding areas</span></div></div>
<header class="top">
  <div class="wrap bar">
    <a class="logo" href="/"><span class="mark">C</span>{e(BRAND)}</a>
    <nav class="nav">{links}</nav>
    <a class="call" href="{cta_href()}">{cta_label()}</a>
  </div>
</header>
"""


def footer(cta_heading):
    svc = ('<span class="sub">Flat roofing</span>' + "".join(f'<a href="/services/{s["slug"]}/">{s["name"]}</a>' for s in C.SERVICES if s["group"] == "flat")
           + '<span class="sub">Other roofing</span>' + "".join(f'<a href="/services/{s["slug"]}/">{s["name"]}</a>' for s in C.SERVICES if s["group"] != "flat"))
    areas = "".join(f'<a href="/service-areas/{s}/">{t["name"]}</a>' for s, t in TOWNS.items())
    return f"""<section class="cta-band">
  <div class="wrap">
    <h2>{e(cta_heading)}</h2>
    <p>Request a free quote and an independent local roofer will get back to you.</p>
    <div class="btns"><a class="btn big" href="/contact/">Get a Free Quote</a></div>
  </div>
</section>
<footer class="foot">
  <div class="wrap cols">
    <div><strong>{e(BRAND)}</strong><p>Flat roof repair and replacement for Calgary-area homes and buildings, plus other roofing, through independent local roofers.</p></div>
    <div><strong>Services</strong>{svc}</div>
    <div><strong>Areas</strong>{areas}</div>
  </div>
  <div class="wrap legal">
    <p>{e(BRAND)} is a referral service. We pass your request to an independent local roofing contractor, who provides the quote and does the work. The contractor is responsible for their own licensing, insurance, pricing and warranty. Prices shown are typical ranges, not quotes.</p>
    <p>© {date.today().year} {e(BRAND)} · <a href="/privacy/">Privacy</a> · <a href="/about/">About</a> · <a href="/contact/">Contact</a></p>
  </div>
</footer>
<a class="sticky-call" href="{cta_href()}">{cta_label()}</a>
</body>
</html>
"""


def quote_form():
    towns = "".join(f"<option>{t['name']}</option>" for t in TOWNS.values())
    needs = "".join(f"<option>{e(s['name'])}</option>" for s in C.SERVICES)
    return f"""<div id="quote"><form class="quote" method="POST" action="{e(SITE['formAction'])}">
  <h2 class="form-h">Free quote, no obligation</h2>
  <input type="hidden" name="site" value="{e(DOMAIN)}">
  <label>Name<input name="name" required autocomplete="name"></label>
  <label>Phone<input name="phone" type="tel" required autocomplete="tel"></label>
  <label>Email<input name="email" type="email" autocomplete="email"></label>
  <label>Service<select name="service">{needs}<option>Other</option></select></label>
  <label>Town<select name="town"><option>{CITY}</option>{towns}<option>Somewhere else nearby</option></select></label>
  <label>Details<textarea name="message" rows="3" placeholder="What's going on?"></textarea></label>
  <div class="hp" aria-hidden="true"><label>Leave this empty<input type="text" name="_gotcha" tabindex="-1" autocomplete="off"></label></div>
  <button class="btn" type="submit">Request My Quote</button>
  <p class="small">Your request goes to an independent local roofing contractor.</p>
</form></div>"""


def faq_block(faqs):
    # <details open>: same look as before, but every answer is visible on the page
    return '<div class="faq">' + "".join(
        f"<details open><summary>{e(q)}</summary><p>{a}</p></details>" for q, a in faqs) + "</div>"


def crumbs(trail):
    parts = " › ".join(f'<a href="{p}">{e(n)}</a>' for p, n in trail[:-1])
    return f'<nav class="crumbs wrap" aria-label="Breadcrumb">{parts} › <span>{e(trail[-1][1])}</span></nav>\n'


def hail_facts():
    facts = "".join(f"<div><b>{n}</b><span>{l}</span></div>" for n, l in C.HAIL_FACTS)
    return f'<div class="facts">{facts}</div>\n<p class="small">{C.HAIL_SOURCE}</p>'


def price_table(rows):
    body = "".join(
        f'<tr><td><a href="/services/{slug}/">{e(SVC[slug]["name"])}</a></td><td>{rng} <span class="small">{note}</span></td></tr>'
        for slug, rng, note in rows)
    return f'<table class="price"><thead><tr><th>Service</th><th>Typical range</th></tr></thead><tbody>{body}</tbody></table>'


def card(s):
    slug = s["slug"]
    if slug in IMG:
        top = f'<img src="{U % (IMG[slug], 1200)}" alt="{e(s["name"])} in {CITY}" loading="lazy" width="400" height="300">'
        cls = "card has-img"
    else:
        top = f'<div class="thumb" aria-hidden="true"><span>{e(s.get("thumb") or s["name"].split()[0])}</span></div>'
        cls = "card"
    return (f'<a class="{cls}" href="/services/{slug}/">{top}<div class="card-body"><h3>{e(s["name"])}</h3>'
            f'<p>{e(first_sentence(s["lead"]))}</p><span>Learn more →</span></div></a>')


def pills():
    return " ".join(f'<a class="pill" href="/service-areas/{s}/">{t["name"]}</a>' for s, t in TOWNS.items())


def write(path, title, meta, body, schemas="", cta=None):
    out = PUB / path.strip("/") / "index.html" if path != "/" else PUB / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(head(title, meta, path) + header(path) + body + schemas + footer(cta or f"Need roofing in {CITY}?"))
    PAGES.append(path)


def two_col(article):
    return f'<main>\n<section class="wrap two">\n<article class="prose">\n{article}\n</article>\n<aside>{quote_form()}</aside>\n</section>\n</main>\n'


# ---------- pages ----------

def build_home():
    flat_cards = "".join(card(s) for s in C.SERVICES if s["group"] == "flat")
    other_cards = "".join(card(s) for s in C.SERVICES if s["group"] != "flat")
    home_faqs = C.SITE_FAQS[:6]
    body = f"""<main>
<section class="hero hero-photo hero-flat">
  <div class="wrap hero-grid">
    <div>
      <p class="kicker">Calgary, Alberta</p>
      <h1>Flat roofing in Calgary: repair, replacement and leak help</h1>
      <p class="lead">Flat roofs fail differently from shingle roofs, and Calgary's freeze-thaw winters find every weak seam. Tell us about your roof and we pass your request to an independent local roofer for a free quote.</p>
      <div class="btns"><a class="btn big" href="#quote">Get a Free Quote</a></div>
      <p class="urgent">Water coming in now? See <a href="/services/emergency-roofing/">emergency roof repair in Calgary</a>.</p>
      <ul class="ticks"><li>Flat roof repair, leaks and ponding water</li><li>Torch-on, TPO and EPDM replacement</li><li>Homes, garages and commercial buildings</li><li>Calgary plus eight surrounding communities</li></ul>
    </div>
    {quote_form()}
  </div>
</section>
<section class="trustbar"><div class="wrap trust-grid"><div><strong>Free to request</strong><span>No obligation to hire</span></div><div><strong>Get it in writing</strong><span>Ask for materials listed by name</span></div><div><strong>Flat roof focus</strong><span>Leaks, ponding water, replacement</span></div><div><strong>Local roofers</strong><span>Independent Calgary-area contractors</span></div></div></section>

<section class="wrap section">
  <p class="eyebrow">Our focus</p>
  <h2>Flat roofing services in Calgary</h2>
  <p>Pick the problem or the system. Each page explains what the job involves and what to ask a roofer.</p>
  <div class="cards">{flat_cards}</div>
</section>

<section class="wrap section">
  <p class="eyebrow">Also covered</p>
  <h2>Other roofing in Calgary</h2>
  <div class="cards">{other_cards}</div>
</section>

<section class="band"><div class="wrap split">
  <div class="prose">
    <p class="eyebrow">Local know-how</p>
    <h2>Hail Alley is hard on flat roofs too</h2>
    <p>The August 5, 2024 hailstorm was the second-costliest insured disaster in Canadian history. On a flat roof, look for punctures, split seams and dented flashing or vents. On shingles, a bruise can take months to leak. Either way it often cannot be seen from the ground.</p>
    {hail_facts()}
    <p><a href="/services/hail-storm-damage/">How to check your roof for hail damage →</a></p>
  </div>
  <div class="prose">
    <h3>After a hailstorm, on a flat roof</h3>
    <ul class="ticks"><li>Stay off the roof if it is wet or you have no safe access</li><li>Photograph dents on vents, flashing and rooftop units from a safe spot</li><li>Watch ceilings under seams and drains over the next few rains</li><li>Call your insurer before permanent repairs start</li></ul>
    <p><a href="/services/flat-roof-leak-repair/">Flat roof leak repair in Calgary →</a></p>
  </div>
</div></section>

<section class="wrap section">
  <p class="eyebrow">How it works</p>
  <h2>From first request to finished job</h2>
  <ol class="process three"><li><span>1</span><p>Tell us about your roof<small>Use the form. It takes about a minute.</small></p></li><li><span>2</span><p>We pass it to a local roofer<small>An independent contractor who works your part of the Calgary area.</small></p></li><li><span>3</span><p>The roofer contacts you<small>They inspect, quote and do the work. You deal with them directly.</small></p></li></ol>
  <p class="small">{e(BRAND)} is a referral service, not a roofing contractor. <a href="/about/">More about how this works</a>.</p>
</section>

<section class="wrap section">
  <p class="eyebrow">Typical costs</p>
  <h2>What roofing costs in Calgary</h2>
  {price_table(PRICES_HOME)}
  <p class="small">Planning ranges only. Get the price in writing before any work starts. <a href="/pricing/">See the full Calgary pricing guide →</a></p>
</section>

<section class="wrap section">
  <p class="eyebrow">Service areas</p>
  <h2>Serving Calgary and nearby</h2>
  <p>Including {", ".join(SITE["neighbourhoods"])} and every other Calgary community.</p>
  <p>{pills()}</p>
</section>

<section class="wrap section prose">
  <p class="eyebrow">Questions</p>
  <h2>Calgary roofing FAQ</h2>
  {faq_block(home_faqs)}
  <p><a href="/faq/">See all questions →</a></p>
</section>
</main>
"""
    org = schema({"@context": "https://schema.org", "@type": "Organization", "name": BRAND, "url": BASE + "/",
                  "logo": BASE + "/brand/icon-512.png",
                  "description": "Referral service connecting Calgary-area owners of flat and low-slope roofs with independent local roofing contractors.",
                  "areaServed": [CITY] + [t["name"] for t in TOWNS.values()]})
    write("/", "Flat Roofing Calgary | Repair, Leaks & Replacement",
          "Flat roofing in Calgary: repair, leaks, ponding water and replacement in torch-on, TPO or EPDM. Free quotes from an independent local roofer.",
          body, org + faq_schema(home_faqs))


def build_services():
    trail = [("/", "Home"), ("/services/", "Services")]
    body = crumbs(trail) + f"""<main>
<section class="wrap section">
  <h1>Flat roofing and roofing services in Calgary</h1>
  <p class="lead">Roofing services in Calgary, led by flat roofing: repair, leaks, ponding water and replacement. Pick what you need and we pass your request to an independent local contractor.</p>
  <h2>Flat roofing</h2>
  <div class="cards">{"".join(card(s) for s in C.SERVICES if s["group"] == "flat")}</div>
  <h2>Other roofing</h2>
  <div class="cards">{"".join(card(s) for s in C.SERVICES if s["group"] != "flat")}</div>
</section>
</main>
"""
    write("/services/", f"Roofing Services in Calgary | {BRAND}",
          "Flat roofing in Calgary (repair, leaks, ponding, TPO, EPDM, torch-on, commercial) plus shingle replacement, hail damage, metal roofing, siding and more.",
          body, crumbs_schema(trail))

    price = {slug: (rng, note) for slug, rng, note in PRICES}
    for s in C.SERVICES:
        slug = s["slug"]
        path = f"/services/{slug}/"
        trail = [("/", "Home"), ("/services/", "Services"), (path, s["name"])]
        banner = (f'<img class="banner" src="{U % (IMG[slug], 1200)}" alt="{e(s["name"])} in {CITY}" width="800" height="450">'
                  if slug in IMG else "")
        secs = "\n".join(f"<h2>{e(h)}</h2>\n{b}" for h, b in s["sections"])
        if s.get("urgent") and PHONE:
            secs = (f'<p class="callbox"><strong>Water coming in now?</strong> Call <a href="{cta_href()}">{e(PHONE)}</a>. '
                    'If nobody picks up, send the form and write &quot;urgent&quot; in the details.</p>\n') + secs
        if s.get("hail_block"):
            secs = "<h2>The numbers</h2>\n" + hail_facts() + "\n" + secs
        asks = "".join(f"<li>{e(a)}</li>" for a in s["asks"])
        related = "".join(f'<li><a href="/services/{r}/">{e(SVC[r]["keyword"])}</a></li>' for r in s["related"])
        towns = ", ".join(f'<a href="/service-areas/{t}/">{TOWNS[t]["name"]}</a>' for t in TOWNS)
        if slug in price:
            rng, note = price[slug]
            cost = (f'<p>A common planning range in Calgary is <strong>{rng}</strong> {note}. Ask for a written price '
                    f'once the roofer has seen the job. <a href="/pricing/">Calgary pricing guide →</a></p>')
        else:
            cost = ('<p>Ask for a written price once the roofer has seen the roof. System, roof size, insulation, drains and access '
                    'drive the number. <a href="/pricing/">Calgary pricing guide →</a></p>')
        rel = list(s["related"])
        if s["group"] != "flat" and "flat-roofing" not in rel:
            rel.append("flat-roofing")
        related = "".join(f'<li><a href="/services/{r}/">{e(SVC[r]["keyword"])}</a></li>' for r in rel)
        art = f"""<h1>{e(s["keyword"])}</h1>
{banner}
<p class="lead">{s["lead"]}</p>
{secs}
<h2>Typical cost</h2>
{cost}
<h2>What a roofer will ask you</h2>
<p>Having these answers ready gets you an accurate quote faster.</p>
<ul class="ticks">{asks}</ul>
<h2>{e(s["name"])} questions</h2>
{faq_block(s["faqs"])}
<h2>Related services</h2>
<ul>{related}</ul>
<h2>Areas served</h2>
<p>We take {e(s["name"].lower())} requests from Calgary and {towns}.</p>"""
        svc = schema({"@context": "https://schema.org", "@type": "Service", "name": s["keyword"],
                      "serviceType": s["name"], "areaServed": CITY + ", AB",
                      "provider": {"@type": "Organization", "name": BRAND, "url": BASE + "/"}})
        write(path, s.get("title") or f"{s['keyword']} | {BRAND}", s["meta"], crumbs(trail) + two_col(art),
              svc + faq_schema(s["faqs"]) + crumbs_schema(trail))


def build_towns():
    trail = [("/", "Home"), ("/service-areas/", "Service Areas")]
    cards = "".join(
        f'<a class="card" href="/service-areas/{slug}/"><div class="card-body"><h3>Roofers in {t["name"]}</h3>'
        f'<p>{e(first_sentence(t["intro"]))}</p><span>Learn more →</span></div></a>' for slug, t in TOWNS.items())
    body = crumbs(trail) + f"""<main>
<section class="wrap section">
  <h1>Roofing service areas around Calgary</h1>
  <p class="lead">Roofing service areas around Calgary: the city itself and eight surrounding communities, each with its own weather and its own roofs.</p>
  <div class="cards">{cards}</div>
  <h2>Calgary neighbourhoods</h2>
  <p>Including {", ".join(SITE["neighbourhoods"])} and every other Calgary community.</p>
</section>
</main>
"""
    write("/service-areas/", f"Roofing Service Areas Around Calgary | {BRAND}",
          "Roofers for Calgary, Airdrie, Cochrane, Chestermere, Okotoks, Strathmore, High River, Langdon and Bragg Creek.",
          body, crumbs_schema(trail))

    for slug, t in TOWNS.items():
        name = t["name"]
        path = f"/service-areas/{slug}/"
        trail = [("/", "Home"), ("/service-areas/", "Service Areas"), (path, name)]
        local = "\n".join(f"<p>{e(p)}</p>" for p in t["local"])
        services = ("".join(f'<li><a href="/services/{s["slug"]}/">{e(s["name"])}</a></li>' for s in C.SERVICES if s["group"] == "flat")
                    + "</ul>\n<p><b>Other roofing</b></p>\n<ul>"
                    + "".join(f'<li><a href="/services/{s["slug"]}/">{e(s["name"])}</a></li>' for s in C.SERVICES if s["group"] != "flat"))
        others = ", ".join(f'<a href="/service-areas/{o}/">{TOWNS[o]["name"]}</a>' for o in TOWNS if o != slug)
        art = f"""<h1>Roofers in {e(name)}, AB</h1>
<p class="lead">Roofers in {e(name)} are a form away. Tell us what your roof needs and we pass your request to an independent local roofer for a free quote.</p>
<p>{e(t["intro"])}</p>
<h2>{e(t["heading"])}</h2>
{local}
<h2>Flat roofing and other roofing in {e(name)}</h2>
<p>Garages, additions, townhouses and small commercial buildings in {e(name)} often have flat or low-slope roofs. See <a href="/services/flat-roofing/">flat roofing</a> for repair, leaks and replacement. If water is coming in now, start with <a href="/services/emergency-roofing/">emergency roof repair</a>.</p>
<ul>{services}</ul>
<p>{e(t["areas_line"])}</p>
<h2>What {e(name)} homeowners ask</h2>
{faq_block(t["faqs"])}
<p>Also serving: {others} and <a href="/">Calgary</a>.</p>"""
        write(path, f"Roofers in {name}, AB | {BRAND}",
              f"Roofers in {name}, Alberta. Local roofing conditions, common repairs, permits and how to get a free quote from an independent roofer.",
              crumbs(trail) + two_col(art), faq_schema(t["faqs"]) + crumbs_schema(trail),
              cta=f"Need roofing in {name}?")


def simple(path, crumb, h1, lead, inner, title, meta, schemas=""):
    trail = [("/", "Home"), (path, crumb)]
    body = crumbs(trail) + f'<main>\n<section class="wrap prose">\n<h1>{e(h1)}</h1>\n<p class="lead">{lead}</p>\n{inner}\n</section>\n</main>\n'
    write(path, title, meta, body, schemas + crumbs_schema(trail))


def build_simple():
    secs = "\n".join(f"<h2>{e(h)}</h2>\n{b}" for h, b in C.PRICING_SECTIONS)
    simple("/pricing/", "Pricing Guide", "Roof replacement cost in Calgary",
           "Roof replacement cost in Calgary depends mostly on the size and pitch of the roof. Here are rough ranges, what moves them, and how to compare quotes.",
           f'{price_table(PRICES)}\n<p class="small">Planning ranges only, not quotes. Get the price in writing before any work starts.</p>\n'
           f'{secs}\n<h2>Pricing questions</h2>\n{faq_block(C.PRICING_FAQS)}',
           f"Roof Replacement Cost in Calgary | {BRAND}",
           "Roof replacement cost in Calgary: rough price ranges, what drives them, how roofers measure and what a complete quote should list.",
           faq_schema(C.PRICING_FAQS))

    simple("/faq/", "FAQ", "Calgary roofing questions",
           "Calgary roofing questions, answered plainly: hail, insurance, repair or replace, and how this service works.",
           faq_block(C.SITE_FAQS), f"Calgary Roofing Questions and Answers | {BRAND}",
           "Calgary roofing questions answered: hail damage, insurance, repair versus replacement, roof life and how Calgary Roofers works.",
           faq_schema(C.SITE_FAQS))

    simple("/about/", "About", f"About {BRAND}",
           f"{e(BRAND)} is a referral service for homeowners in Calgary and area who need a roofer.",
           f"""<h2>What we are</h2>
<p>{e(BRAND)} is not a roofing contractor. We run this website, collect your request, and pass it to an independent local roofing contractor who works your area.</p>
<h2>What the roofer does</h2>
<p>The roofer contacts you, inspects the roof, quotes the job and does the work. Your agreement is with them.</p>
<h2>What to check before you hire</h2>
<ul class="ticks"><li>Proof of liability insurance</li><li>WCB Alberta coverage</li><li>A business licence for your municipality, where one is required</li><li>A written quote listing materials by name</li><li>A workmanship warranty in writing</li></ul>
<h2>What it costs you</h2>
<p>Nothing. Sending a request is free and there is no obligation.</p>""",
           f"About {BRAND}",
           f"{BRAND} is a referral service that connects Calgary-area homeowners with independent local roofing contractors.")

    simple("/privacy/", "Privacy", "Privacy",
           f"What {e(BRAND)} does with the information you send through this website.",
           f"""<h2>What we collect</h2>
<p>What you type into the quote form: your name, phone number, email, town, the service you need and any details you add.</p>
<h2>What we do with it</h2>
<p>We pass your request to an independent local roofing contractor so they can contact you with a quote. We do not sell your information to anyone else.</p>
<h2>When you call</h2>
<p>The number on this site is a forwarding number run through Twilio, a phone service. Your call may be forwarded to an independent local roofing contractor. The service logs the number you call from, the date and time, and how long the call lasted. We use that log to see how many calls the site brings in.</p>
<h2>How the form works</h2>
<p>The form is processed by Formspree, a form-handling service, which delivers your request to us by email.</p>
<h2>Removing your information</h2>
<p>To ask what we hold about you or to have it deleted, send a request through the <a href="/contact/">contact form</a>.</p>""",
           f"Privacy | {BRAND}", f"How {BRAND} handles the information you send through the quote form.")

    trail = [("/", "Home"), ("/contact/", "Free Quote")]
    num = f"<p>Prefer to call? <strong>{e(PHONE)}</strong></p>" if PHONE else ""
    art = f"""<h1>Get a free roofing quote in Calgary</h1>
<p class="lead">Tell us what your roof needs. Your request goes to an independent local roofing contractor, who contacts you with a quote.</p>
{num}
<h2>What helps the roofer</h2>
<ul class="ticks"><li>What the problem is and when it started</li><li>Roughly how old the roof is</li><li>Whether an insurance claim is involved</li><li>The best time to reach you</li></ul>"""
    write("/contact/", f"Get a Free Roofing Quote in Calgary | {BRAND}",
          "Request a free roofing quote in Calgary and area. Your request goes to an independent local roofing contractor.",
          crumbs(trail) + two_col(art), crumbs_schema(trail))


def main():
    shutil.rmtree(PUB, ignore_errors=True)
    PUB.mkdir(parents=True)
    for f in ("hero-flat-roof.svg", "style.css", "logo.svg", "logo-white.svg", "icon.svg"):
        shutil.copy(ROOT / "src" / f, PUB / f)
    shutil.copytree(ROOT / "src" / "brand", PUB / "brand")
    shutil.copy(ROOT / "src" / "brand" / "favicon.ico", PUB / "favicon.ico")
    (PUB / "site.webmanifest").write_text(json.dumps({
        "name": BRAND, "short_name": BRAND, "start_url": "/", "display": "browser",
        "background_color": "#ffffff", "theme_color": "#0f2a43",
        "icons": [{"src": "/brand/icon-192.png", "sizes": "192x192", "type": "image/png"},
                  {"src": "/brand/icon-512.png", "sizes": "512x512", "type": "image/png"}]}, indent=2) + "\n")
    build_home(); build_services(); build_towns(); build_simple()
    urls = "\n".join(f"  <url><loc>{BASE}{p}</loc><lastmod>{TODAY}</lastmod></url>" for p in PAGES)
    (PUB / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n')
    (PUB / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
    (ROOT / "vercel.json").write_text(json.dumps(
        {"cleanUrls": True, "trailingSlash": True, "outputDirectory": "public", "buildCommand": "", "framework": None}, indent=2) + "\n")

    bad = set()
    for f in PUB.rglob("*.html"):
        for href in re.findall(r'href="(/[^"#]*)"', f.read_text()):
            if href not in PAGES and not (PUB / href.lstrip("/")).is_file():
                bad.add((str(f.relative_to(PUB)), href))
    print(len(PAGES), "pages; broken links:", sorted(bad) or "none")


if __name__ == "__main__":
    main()
