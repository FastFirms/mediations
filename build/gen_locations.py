#!/usr/bin/env python3
"""Location hub pages — one unique content file per city.

Each city's copy, FAQs, facts and sources live in build/locations/<name>.py as a
PAGE dict. This file only supplies the shared shell: hero, honest "where we
are" statement, fixed-fee box, mediator block, related links, FAQ, CTA and
location-only schema. Nothing city-specific is templated here.

Build:  python3 build/gen_locations.py            (all cities)
        python3 build/gen_locations.py perth      (one city)
Check:  python3 build/check_locations.py
"""
import os, sys, re, csv, glob, importlib.util
sys.path.insert(0, os.path.dirname(__file__))
from templates import (head, nav, page_end, esc, crumb_html, faq_html, cta_band,
                       faq_schema, breadcrumb_schema,
                       BOOK_URL, PHONE, PHONE_HREF, DOMAIN, quiz_card)

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("MED_SITE_OUT") or os.path.dirname(HERE)
LOC_DIR = os.path.join(HERE, "locations")

# The four staffed offices (confirmed by Dan, 2026-12-02). No other city may carry an address.
OFFICE_GEO = {
    "Sydney":    {"lat": -33.8688, "lng": 151.2093, "street": "Suite 523/41/464-480 Kent St",
                  "suburb": "Sydney", "state": "NSW", "post": "2000"},
    "Melbourne": {"lat": -37.8183, "lng": 144.9521, "street": "Level 23, Collins Square Tower Five, 727 Collins St",
                  "suburb": "Melbourne", "state": "VIC", "post": "3008"},
    "Brisbane":  {"lat": -27.4705, "lng": 153.0260, "street": "Suite 507, 12B Anzac Square Arcade, 198 Adelaide St",
                  "suburb": "Brisbane", "state": "QLD", "post": "4000"},
    "Perth":     {"lat": -31.9505, "lng": 115.8605, "street": "Level 25, 108 St Georges Tce",
                  "suburb": "Perth", "state": "WA", "post": "6000"},
}

REQUIRED = ("slug", "city", "state", "title", "desc", "h1", "lede", "takeaway",
            "sections", "faqs", "nearby", "guides", "area_served", "sources")


def load_pages(only=None):
    pages = []
    for f in sorted(glob.glob(os.path.join(LOC_DIR, "*.py"))):
        name = os.path.splitext(os.path.basename(f))[0]
        if name.startswith("_") or (only and name not in only):
            continue
        spec = importlib.util.spec_from_file_location(f"loc_{name}", f)
        mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
        p = mod.PAGE
        missing = [k for k in REQUIRED if k not in p]
        if missing:
            raise SystemExit(f"{name}: missing keys {missing}")
        pages.append(p)
    return pages


def office_of(p):
    return OFFICE_GEO.get(p["city"]) if p.get("office") else None


def presence_html(p):
    """Honest statement of where we are. Never implies an office that doesn't exist."""
    o = office_of(p)
    if p.get("presence"):
        txt = p["presence"]
    elif o:
        txt = (f"Our {esc(p['city'])} office is at {esc(o['street'])}, {esc(o['suburb'])} {o['state']} {o['post']}. "
               f"You can meet the mediator there, or join by secure video from home.")
    else:
        txt = (f"We don&rsquo;t have an office in {esc(p['city'])}. Mediation runs by secure video, or in person "
               f"at a booked venue on request. Our staffed offices are in Sydney, Melbourne, Brisbane and Perth.")
    return f'<div class="loc-presence" data-presence><strong>Where we are.</strong> {txt}</div>'


FEE_BOX = ('<div class="loc-fee" data-shared><p class="loc-fee-h">Fixed family mediation fees</p>'
           '<p>Mediation for separating couples is a fixed fee of <strong>$1,500 + GST per person</strong> '
           '($3,000 + GST in total), with the first consultation free. Reduced-fee '
           '<a href="/access-mediation/">Access Mediation</a> starts from $495 + GST per person for eligible '
           'participants. <a href="/our-fee-structure/">See the full fee structure</a>.</p></div>')

MEDIATOR_BOX = ('<h2 id="your-mediator">Your mediator</h2>'
                '<p data-shared>Every matter is handled by a mediator accredited under the national standards, and family '
                'matters by a registered family dispute resolution practitioner. You can read about each of them '
                'on <a href="/our-team/">our team page</a> before you book.</p>')


def localservice_schema(p):
    slug, city = p["slug"], p["city"]
    ls = {
        "@type": "LegalService",
        "@id": f"{DOMAIN}/{slug}/#legalservice",
        "name": f"Mediations Australia – {city}",
        "url": f"{DOMAIN}/{slug}/",
        "telephone": PHONE,
        "parentOrganization": {"@type": "Organization", "@id": f"{DOMAIN}/#organization",
                               "name": "Mediations Australia"},
        "areaServed": [{"@type": "Place", "name": n} for n in p["area_served"]],
        "knowsAbout": ["Family dispute resolution", "Parenting mediation",
                       "Property settlement mediation", "Workplace mediation"],
    }
    o = office_of(p)
    if o:
        ls["address"] = {"@type": "PostalAddress", "streetAddress": o["street"],
                         "addressLocality": o["suburb"], "addressRegion": o["state"],
                         "postalCode": o["post"], "addressCountry": "AU"}
        ls["geo"] = {"@type": "GeoCoordinates", "latitude": o["lat"], "longitude": o["lng"]}
    return ls


LOC_CSS = """<style>
.loc-presence{background:#fff;border:1px solid var(--line);border-left:4px solid var(--sage-deep);border-radius:0 10px 10px 0;padding:14px 18px;margin:18px 0 28px;font-size:.95rem;line-height:1.6}
.loc-fee{background:var(--sand,#f5f9ff);border:1px solid var(--line);border-radius:12px;padding:18px 22px;margin:22px 0}
.loc-fee-h{margin:0 0 6px;font-weight:700;color:var(--sage-deep);font-size:.85rem;text-transform:uppercase;letter-spacing:.06em}
.loc-fee p:last-child{margin:0}
.loc-links{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:12px;list-style:none;padding:0;margin:14px 0 0}
.loc-links a{display:block;padding:14px 16px;background:#fff;border:1px solid var(--line);border-radius:10px;text-decoration:none;font-weight:600;color:var(--sage-deep);height:100%}
.loc-links a:hover{border-color:var(--sage-deep)}
.loc-links small{display:block;font-weight:400;color:var(--ink-soft);margin-bottom:4px;font-size:.78rem;text-transform:uppercase;letter-spacing:.05em}
@media(max-width:900px){.loc-hero{background-image:none!important;background-color:var(--sand,#f5f9ff)}.svc-layout{grid-template-columns:1fr!important}.svc-layout aside{position:static!important}}
</style>"""


def related_html(p):
    items = []
    if p.get("parent"):
        s, l = p["parent"]; items.append((s, l, "Main hub"))
    for s, l in p["nearby"]:
        items.append((s, l, "Nearby"))
    for s, l in p["guides"]:
        items.append((s, l, "Guide"))
    lis = "".join(f'<li><a href="/{s}/"><small>{k}</small>{esc(l)}</a></li>' for s, l, k in items)
    return f'<h2 id="related">Related pages</h2><ul class="loc-links">{lis}</ul>'


def render(p):
    slug, city = p["slug"], p["city"]
    crumbs = [("Home", "")]
    if p.get("parent"):
        crumbs.append((p["parent"][1], p["parent"][0]))
    crumbs.append((p.get("crumb", f"{city} mediation"), slug))
    schema = [
        {"@type": "Organization", "@id": f"{DOMAIN}/#organization", "name": "Mediations Australia", "url": f"{DOMAIN}/"},
        breadcrumb_schema(crumbs),
        localservice_schema(p),
        faq_schema(p["faqs"]),
    ]
    doc = head(p["title"], p["desc"], slug, extra_schema=schema)
    doc = doc.replace("</head>", LOC_CSS + "\n</head>", 1)
    doc += nav()
    hero_img = p.get("hero_img", "hero-family-law-mediation.jpg")
    hero_style = ("background-image:linear-gradient(to right,rgba(245,249,255,1) 0%,rgba(245,249,255,.95) 40%,"
                  "rgba(245,249,255,.7) 58%,rgba(245,249,255,.15) 80%),"
                  f"url('/assets/images/{hero_img}');background-size:cover;background-position:center 55%")
    trail = [(n, s) for n, s in crumbs[:-1]] + [(crumbs[-1][0], None)]

    # sections: list of (id, h2, html). Fee box goes after the section with id "costs".
    body, toc = [], []
    for sid, h2, html in p["sections"]:
        toc.append((sid, re.sub(r"<[^>]+>", "", h2)))
        body.append(f'<h2 id="{sid}">{h2}</h2>\n{html}')
        if sid == "costs":
            body.append(FEE_BOX)
    toc += [("your-mediator", "Your mediator"), ("related", "Related pages")]
    toc_html = ('<nav class="toc" aria-label="On this page"><h2>On this page</h2><ul>'
                + "".join(f'<li><a href="#{i}">{esc(l)}</a></li>' for i, l in toc) + "</ul></nav>")
    takeaway = ('<div class="answer reveal"><h2 style="margin-bottom:8px;font-size:1.05rem;text-transform:uppercase;'
                f'letter-spacing:.08em;color:var(--sage-deep)">Key takeaway</h2><p>{p["takeaway"]}</p></div>')

    doc += f"""<main id="main">
{crumb_html(trail)}
<section class="phero loc-hero" style="{hero_style}">
  <div class="phero-blob" style="opacity:.2"></div>
  <div class="wrap">
    <span class="eyebrow"><span class="pulse"></span>{p.get('eyebrow', esc(city) + ' · ' + p['state'])}</span>
    <h1>{p['h1']}</h1>
    <p class="lede">{p['lede']}</p>
    <div class="phero-cta">
      <a href="{BOOK_URL}" class="btn btn-primary">Book a Free Consultation <span class="arr">→</span></a>
      <a href="{PHONE_HREF}" class="btn btn-ghost">Call {PHONE}</a>
    </div>
  </div>
</section>
<div class="wrap svc-layout" style="display:grid;grid-template-columns:1fr 340px;gap:clamp(32px,4vw,56px);align-items:start;padding-top:clamp(40px,5vw,64px);padding-bottom:clamp(40px,5vw,64px)">
<div class="svc-body">
{takeaway}
{presence_html(p)}
{toc_html}
{chr(10).join(body)}
{MEDIATOR_BOX}
{related_html(p)}
</div>
<aside style="position:sticky;top:24px">{quiz_card()}</aside>
</div>
"""
    doc += faq_html(p["faqs"], heading=p.get("faq_heading", f"Questions about mediation in {esc(city)}"))
    doc += cta_band(p.get("cta_h", "Talk it through first, <em>for free</em>."),
                    p.get("cta_p", "Book a free consultation with an accredited mediator and find out whether mediation suits your situation."))
    doc += "</main>" + page_end()
    path = os.path.join(OUT, slug); os.makedirs(path, exist_ok=True)
    with open(os.path.join(path, "index.html"), "w") as f:
        f.write(doc)
    return slug


def write_sources(pages):
    """Rewrite rows for these pages in docs/location-sources.csv, keeping other pages' rows."""
    path = os.path.join(os.path.dirname(HERE), "docs", "location-sources.csv")
    rows = []
    built = {p["slug"] for p in pages}
    if os.path.exists(path):
        with open(path) as f:
            rows = [r for r in csv.DictReader(f) if r["page"] not in built]
    for p in pages:
        for fact, url, date in p["sources"]:
            rows.append({"page": p["slug"], "fact": fact, "source_url": url, "date_checked": date})
    rows.sort(key=lambda r: r["page"])
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["page", "fact", "source_url", "date_checked"])
        w.writeheader(); w.writerows(rows)


if __name__ == "__main__":
    only = set(sys.argv[1:]) or None
    pages = load_pages(only)
    for p in pages:
        render(p)
        print(f"Built /{p['slug']}/")
    if not only:  # full build only, so parallel single-city builds never clobber the CSV
        write_sources(pages)
