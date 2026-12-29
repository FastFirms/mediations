#!/usr/bin/env python3
"""Generate sitemap.xml and robots.txt for the full site."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from templates import DOMAIN, SERVICES
from location_data import LOCATION_DATA
import plan_cta, invite_cta; plan_cta.apply(); invite_cta.apply(); import orders_cta; orders_cta.apply(); import call_copy; call_copy.apply(); import no_phone; no_phone.apply()   # keep parenting plan panels in place after any rebuild

OUT = os.environ.get("MED_SITE_OUT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

urls = [("", "1.0", "weekly")]
core = ["family-law-mediation","how-mediation-works","about-mediations-australia",
        "preparing-for-mediation","contact-us","book-a-consultation",
        "family-lawyers","estate-dispute-mediation","collaborative-family-lawyers","family-law-arbitration",
        "commercial-mediation","real-estate-mediation","elder-mediation",
        "divorce-counselling","our-fee-structure",
        "parenting-plan-template","bfa-or-consent-orders","getting-ready-for-separation",
        "family-law-cost-estimator","separation-under-one-roof",
        "unfair-dismissal-21-day-rule","is-mediation-right-for-workplace-dispute",
        "redundancy-was-it-genuine","contesting-a-will","commercial-dispute-guide","estate-inheritance-dispute-mediation",
        "real-estate-construction-disputes","workplace-dispute-guide",
        "guides","cost-of-divorce-in-australia","mediation-with-a-narcissist",
        "what-am-i-entitled-to-in-a-separation-in-australia","how-long-does-mediation-take",
        "consent-orders-explained","property-settlement-after-separation",
        "how-to-get-a-divorce-in-australia-a-step-by-step-guide","binding-financial-agreements-guide","parenting-plans-guide",
        "what-is-mediation-in-family-law","mediate-or-litigate","child-custody-mediation","domestic-violence-and-family-law",
        "separation-guide","de-facto-relationships-guide","spousal-maintenance-guide","child-support-guide",
        "is-family-law-mediation-compulsory","fathers-rights","superannuation-and-divorce","high-conflict-mediation",
        "mothers-rights","grandparents-rights","shuttle-mediation-guide","conciliation-vs-mediation","workplace-mediation-guide",
        "property-settlement-mediation-guide","business-in-divorce","family-court-process","divorce-without-a-lawyer","how-long-does-a-divorce-take",
        "how-much-does-mediation-cost","notional-estate-nsw","superannuation-death-benefit-disputes","flexible-work-request-refused","arbitration-in-family-law","pets-and-family-law","same-sex-family-law","changes-to-family-law-act-2025","stepparent-rights","surrogacy-laws","can-you-record-your-ex","parental-alienation-australia","memberships",
        "who-pays-for-mediation","private-vs-free-mediation","divorce-mediator-vs-divorce-lawyer","mediation-before-divorce","what-happens-if-mediation-fails","what-is-in-the-property-pool","delaying-property-settlement","co-parenting-mediation","online-mediation-australia","victorian-right-to-work-from-home","belbin-team-roles-training",
        "prepare-for-mediation",
        "ngo-not-for-profit-mediation",
        # service-city pages
        "property-settlement-mediation-sydney",
        "parenting-mediation-sydney","workplace-mediation-sydney",
        "property-settlement-mediation-melbourne","divorce-mediation-melbourne",
        "parenting-mediation-melbourne","workplace-mediation-melbourne",
        "property-settlement-mediation-brisbane","divorce-mediation-brisbane",
        "parenting-mediation-brisbane","workplace-mediation-brisbane",
        "property-settlement-mediation-perth","divorce-mediation-perth",
        "parenting-mediation-perth","workplace-mediation-perth",
        "property-settlement-mediation-adelaide","divorce-mediation-adelaide",
        "parenting-mediation-adelaide","workplace-mediation-adelaide",
        "property-settlement-mediation-canberra","divorce-mediation-canberra",
        "parenting-mediation-canberra","workplace-mediation-canberra",
        "property-settlement-mediation-gold-coast","divorce-mediation-gold-coast",
        "parenting-mediation-gold-coast","workplace-mediation-gold-coast",
        "how-we-help","privacy-policy",
        "unfair-dismissal-termination-mediation","workplace-bullying-harassment-mediation",
        "general-protections-discrimination-mediation","partnership-executive-exit-mediation",
        "redundancy-restructure-mediation","workplace-investigations-grievance-mediation",
        # Q&A knowledge hub
        "questions",
        "questions/do-i-need-mediation-before-family-court",
        "questions/what-if-my-ex-refuses-mediation",
        "questions/what-is-a-section-60i-certificate",
        "questions/who-can-issue-a-section-60i-certificate",
        "questions/how-much-does-family-mediation-cost",
        "questions/how-long-does-family-mediation-take",
        "questions/what-happens-if-family-mediation-fails",
        "questions/is-family-mediation-confidential",
        "questions/can-mediation-cover-parenting-and-property",
        "questions/can-i-bring-a-lawyer-to-family-mediation",
        "questions/mediation-family-violence-coercive-control",
        "questions/what-is-shuttle-mediation",
        "questions/how-much-does-mediation-cost",
        "questions/how-long-does-mediation-take",
        "questions/what-happens-during-mediation",
        "questions/do-i-need-a-lawyer-for-mediation",
        "questions/is-mediation-legally-binding",
        "questions/when-should-hr-use-an-external-mediator",
        "questions/workplace-investigation-vs-mediation",
        "questions/is-workplace-mediation-confidential",
        "best-apps-for-separated-parents",
        "my-ex-wont-sign-divorce-papers",
        "who-pays-bills-during-separation",
        "buying-out-your-ex-family-home-australia",
        "inheritance-in-property-settlement-australia",
        "should-i-move-out-of-the-family-home",
        "how-to-tell-children-about-separation",
        "ex-not-following-parenting-orders",
        "new-partner-after-separation",
        "questions/what-is-family-dispute-resolution",
        "questions/whats-the-difference-between-mediation-and-family-dispute-resolution",
        "questions/when-can-i-be-exempt-from-family-dispute-resolution",
        "questions/can-i-get-a-s60i-certificate-without-attending-mediation",
        "questions/how-long-is-a-s60i-certificate-valid",
        "questions/can-grandparents-use-family-mediation",
        "questions/can-we-make-a-parenting-plan-at-mediation",
        "questions/can-property-settlement-be-resolved-through-mediation",
        "questions/can-mediation-happen-online",
        "questions/what-should-i-bring-to-family-mediation",
        "questions/how-does-workplace-mediation-work",
        "questions/can-an-employee-refuse-workplace-mediation",
        "questions/can-a-support-person-attend-workplace-mediation",
        "questions/can-workplace-mediation-deal-with-bullying-allegations",
        "questions/what-happens-if-workplace-mediation-fails",
        "questions/how-much-does-commercial-mediation-cost",
        "questions/how-does-commercial-mediation-work",
        "questions/mediation-vs-arbitration-whats-the-difference",
        "questions/should-i-mediate-a-shareholder-dispute",
        "questions/can-business-partners-use-mediation",
        "questions/can-mediation-resolve-a-contract-dispute",
        "questions/is-commercial-mediation-confidential",
        "questions/can-lawyers-attend-commercial-mediation",
        "questions/what-happens-if-commercial-mediation-fails",
        "questions/can-you-mediate-a-contested-will",
        "questions/what-is-estate-mediation",
        "questions/can-mediation-resolve-an-inheritance-dispute",
        "questions/how-much-does-estate-mediation-cost",
        "questions/when-should-an-estate-dispute-go-to-mediation",
        "questions/what-happens-if-estate-mediation-fails",
        # Access Mediation SEO cluster
        "cant-afford-mediation",
        "is-family-mediation-free-australia",
        "low-cost-family-mediation-australia",
        "who-pays-mediation-one-person-earns-more",
        "does-mediation-have-to-be-paid-50-50",
        "asset-rich-cash-poor-mediation",
        "family-relationship-centre-vs-private-mediation",
        "legal-aid-vs-private-mediation",
        # Imported post rebuilds — batch 19
        "consent-orders-2026-update",
        "family-court-process-2026",
        "are-mediation-agreements-legally-binding",
        "high-conflict-family-law-mediation",
        # Batch 20 — new cornerstones
        "executor-dispute-mediation",
        "property-settlement-timeline",
        # Batch 21 — new cornerstones
        "contesting-a-will-nsw",
        "elder-care-guardianship-disputes",
        "health-complaints-medical-negligence",
        # Batch 22 — new cornerstones
        "section-60i-certificate-guide",
        "relocation-with-children-after-separation",
        # Batch 23 — new cornerstones
        "what-age-can-a-child-choose-which-parent-to-live-with",
        "hiding-assets-in-divorce",
        # Batch 24 — new cornerstones
        "christmas-parenting-arrangements-after-separation",
        "how-to-change-parenting-orders",
        # Recruitment
        "join-our-mediator-network",
        # Final destination of the /fathers-rights/ redirect
        "fathers-rights-after-separation",
        "who-is-responsible-for-debts-after-separation",
        # SEO recovery stage 3 — restored answer pages
        "consent-orders-example",
        "consent-orders-template",
        "court-ordered-drug-and-alcohol-testing",
        # SEO recovery stage 5 — workplace
        "workplace-mediation-cost",
        "employment-dispute-mediation",
        "team-conflict-facilitation",
        "travelling-overseas-with-children-after-separation",
        "who-pays-school-fees-after-separation",
        # Batch 31 — new cornerstones
        "interim-parenting-orders-australia",
        "supervised-visitation-australia",
        # Batch 32
        "separating-after-the-holidays",
        # Batch 36
        "child-refuses-to-see-other-parent",
        "parallel-parenting-australia",
        # Batch 38
        "tax-on-property-settlement-australia",
        "centrelink-after-separation",
        "sole-parental-responsibility-australia",
        "parenting-arrangements-for-babies-australia",
        # Batch 40 — new cornerstones
        "child-support-arrears-australia",
        "family-report-explained",
        # Batch 42
        "parenting-arrangements-for-teenagers-australia",
        "joint-mortgage-after-separation-australia",
        # Batch 43
        "responding-to-family-court-application",
        "emergency-parenting-orders-australia",
        # Batch 44
        "grey-divorce-australia",
        "short-marriage-property-settlement-australia",
        # Batch 45
        "intervention-orders-family-law-australia",
        "enforcing-consent-orders-australia",
        # Batch 46
        "family-violence-property-settlement-australia",
        "changing-childs-surname-after-separation-australia",
        # Batch 47
        "how-to-prepare-for-family-mediation-australia",
        # Batch 48
        "child-support-care-percentage-australia",
        "family-law-time-limits-australia",
        # Batch 49
        "long-distance-parenting-plan-australia",
        "property-valuation-family-law-australia",
        # Batch 50
        "fair-work-dismissal-changes-2026",
        # Batch 51
        "adult-child-maintenance-australia",
        "medical-decisions-for-children-after-separation",
        # Batch 52
        "special-needs-child-separation-australia"]
for c in core:
    urls.append((c, "0.9", "monthly"))
for s, _, _ in SERVICES:
    urls.append((s, "0.9", "monthly"))
for row in LOCATION_DATA:
    urls.append((row[0], "0.8", "monthly"))

# Slugs that redirect in vercel.json: never list a redirecting URL.
import glob as _glob, hashlib as _hashlib, json as _json, re as _re
REDIRECTED = {r["source"].strip("/") for r in
              _json.load(open(os.path.join(OUT, "vercel.json"), encoding="utf-8"))["redirects"]}
# Built pages that should not be offered to search engines, or near-duplicates.
EXCLUDE = {"thank-you", "how-are-contributions-assessed-in-family-law-matters-2"}

# Auto-discover every built page, so new pages can never be left out of the sitemap.
_listed = {u[0] for u in urls}
for _f in sorted(_glob.glob(os.path.join(OUT, "**", "index.html"), recursive=True)):
    _slug = os.path.relpath(os.path.dirname(_f), OUT).replace(os.sep, "/")
    if _slug != "." and _slug not in _listed:
        urls.append((_slug, "0.7", "monthly"))

# Keep the first occurrence of each slug (core lists overlap with SERVICES).
seen = set()
urls = [u for u in urls
        if u[0] not in REDIRECTED | EXCLUDE and not (u[0] in seen or seen.add(u[0]))]

# Only list pages that exist, are indexable and canonicalise to themselves.
def _page(slug):
    try:
        return open(os.path.join(OUT, slug, "index.html"), encoding="utf-8").read()
    except OSError:
        return None
def _listable(slug):
    h = _page(slug)
    if h is None:
        return False
    head = h[:h.find("</head>")]
    if _re.search(r'name="robots" content="[^"]*noindex', head):
        return False
    m = _re.search(r'rel="canonical" href="([^"]+)"', head)
    want = f"{DOMAIN}/" if slug == "" else f"{DOMAIN}/{slug}/"
    return bool(m) and m.group(1) == want
_dropped = [u[0] for u in urls if not _listable(u[0])]
urls = [u for u in urls if u[0] not in _dropped]
if _dropped:
    print(f"excluded {len(_dropped)} missing, noindex or non-self-canonical URLs")

# Real <lastmod> dates. lastmod.json stores a fingerprint of each page's main text and
# the date it last changed; the date only moves when that text changes.
def content_hash(h):
    i = h.find("<main")
    t = h[i:h.find("</main>", i)] if i >= 0 else h[h.find("<body"):]
    t = _re.sub(r"<(script|style)\b.*?</\1>", " ", t, flags=_re.S)
    t = _re.sub(r"\s+", " ", _re.sub(r"<[^>]+>", " ", t)).strip()
    return _hashlib.sha1(t.encode("utf-8")).hexdigest()[:16]
from templates import BUILD_DATE
_LM = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lastmod.json")
_old = _json.load(open(_LM)) if os.path.exists(_LM) else {}
_new = {}
for _slug, _, _ in urls:
    _h = content_hash(_page(_slug))
    _prev = _old.get(_slug)
    _new[_slug] = _prev if _prev and _prev[0] == _h else [_h, BUILD_DATE]
with open(_LM, "w") as _f:
    _json.dump(_new, _f, indent=0, sort_keys=True)

entries = ""
for slug, pri, freq in urls:
    loc = f"{DOMAIN}/" if slug == "" else f"{DOMAIN}/{slug}/"
    entries += f"""  <url>
    <loc>{loc}</loc>
    <lastmod>{_new[slug][1]}</lastmod>
    <changefreq>{freq}</changefreq>
    <priority>{pri}</priority>
  </url>
"""

sitemap = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{entries}</urlset>
"""
with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
    f.write(sitemap)

robots = f"""User-agent: *
Allow: /

# AI answer engines are welcome to crawl and cite
User-agent: GPTBot
Allow: /
User-agent: OAI-SearchBot
Allow: /
User-agent: PerplexityBot
Allow: /
User-agent: Google-Extended
Allow: /
User-agent: ClaudeBot
Allow: /
User-agent: Claude-Web
Allow: /

Sitemap: {DOMAIN}/sitemap.xml
"""
with open(os.path.join(OUT, "robots.txt"), "w") as f:
    f.write(robots)

print(f"sitemap.xml written with {len(urls)} URLs")
print("robots.txt written")
