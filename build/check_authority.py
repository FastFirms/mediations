#!/usr/bin/env python3
"""Build-time check: every blog post must have >=2 authoritative external links."""
import re, glob, os
SITE = os.environ.get("MED_SITE_OUT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUTH_DOMAINS=['gov.au','abs.','austlii','.edu','aifs.gov','1800respect','psychiatry.org','msb.org','fwc.gov','ato.gov']

# ─────────────────────────────────────────────────────────────────────────────
# READ THIS BEFORE CHOOSING A TOPIC (Dan's rule, 28 Dec 2026)
# This list is NOT every page: the site has about 200 more that are not in it.
# A new post must never compete with an existing page. Before writing, run:
#     python3 build/check_overlap.py --topic "the Google search you are targeting"
# and again with two other ways people would phrase it.
#   CLASH       -> drop the idea. Don't reword the slug or title to get past it.
#   CHECK THESE -> open each page listed; drop the idea if one already answers it.
#   CLEAR       -> still scan existing page titles for the same meaning.
# If fewer topics pass than were asked for, publish fewer, or none.
# This script re-checks new posts at the end and fails on a clash: if it does,
# remove the post fully. Never edit check_overlap.py or its thresholds.
# ─────────────────────────────────────────────────────────────────────────────
# blog posts only (not service/location pages)
BLOG=['notional-estate-nsw','superannuation-death-benefit-disputes','flexible-work-request-refused','cost-of-divorce-in-australia','mediation-with-a-narcissist','consent-orders-explained','property-settlement-after-separation','how-to-get-a-divorce-in-australia-a-step-by-step-guide','binding-financial-agreements-guide','parenting-plans-guide','what-is-mediation-in-family-law','mediate-or-litigate','child-custody-mediation','domestic-violence-and-family-law','separation-guide','de-facto-relationships-guide','spousal-maintenance-guide','child-support-guide','is-family-law-mediation-compulsory','fathers-rights-after-separation','superannuation-and-divorce','high-conflict-mediation','mothers-rights','grandparents-rights','shuttle-mediation-guide','conciliation-vs-mediation','workplace-mediation-guide','property-settlement-mediation-guide','business-in-divorce','family-court-process','divorce-without-a-lawyer','how-long-does-a-divorce-take','how-much-does-mediation-cost','arbitration-in-family-law','pets-and-family-law','same-sex-family-law','changes-to-family-law-act-2025','stepparent-rights','surrogacy-laws','can-you-record-your-ex','what-am-i-entitled-to-in-a-separation-in-australia','how-long-does-mediation-take','parental-alienation-australia','who-pays-for-mediation','private-vs-free-mediation','divorce-mediator-vs-divorce-lawyer','mediation-before-divorce','what-happens-if-mediation-fails','what-is-in-the-property-pool','delaying-property-settlement','co-parenting-mediation','online-mediation-australia','victorian-right-to-work-from-home','estate-inheritance-dispute-mediation',
      'best-apps-for-separated-parents','my-ex-wont-sign-divorce-papers',
      'consent-orders-example','court-ordered-drug-and-alcohol-testing',
      'who-pays-bills-during-separation',
      'cant-afford-mediation','is-family-mediation-free-australia',
      'low-cost-family-mediation-australia','who-pays-mediation-one-person-earns-more',
      'does-mediation-have-to-be-paid-50-50','asset-rich-cash-poor-mediation',
      'family-relationship-centre-vs-private-mediation','legal-aid-vs-private-mediation',
      'consent-orders-2026-update','family-court-process-2026',
      'are-mediation-agreements-legally-binding','high-conflict-family-law-mediation',
      'executor-dispute-mediation','property-settlement-timeline',
      'contesting-a-will-nsw','elder-care-guardianship-disputes','health-complaints-medical-negligence',
      'section-60i-certificate-guide','relocation-with-children-after-separation',
      'what-age-can-a-child-choose-which-parent-to-live-with','hiding-assets-in-divorce',
      'christmas-parenting-arrangements-after-separation','how-to-change-parenting-orders',
      'who-is-responsible-for-debts-after-separation',
      'buying-out-your-ex-family-home-australia','inheritance-in-property-settlement-australia',
      'should-i-move-out-of-the-family-home','how-to-tell-children-about-separation',
      'ex-not-following-parenting-orders','new-partner-after-separation',
      'travelling-overseas-with-children-after-separation','who-pays-school-fees-after-separation',
      'interim-parenting-orders-australia','supervised-visitation-australia','separating-after-the-holidays','commercial-dispute-guide', 'child-refuses-to-see-other-parent','parallel-parenting-australia',
      'tax-on-property-settlement-australia','centrelink-after-separation',
      'sole-parental-responsibility-australia','parenting-arrangements-for-babies-australia',
      'child-support-arrears-australia','family-report-explained',
      'parenting-arrangements-for-teenagers-australia','joint-mortgage-after-separation-australia',
      'responding-to-family-court-application','emergency-parenting-orders-australia',
      'grey-divorce-australia','short-marriage-property-settlement-australia',
      'intervention-orders-family-law-australia','enforcing-consent-orders-australia',
      'family-violence-property-settlement-australia','changing-childs-surname-after-separation-australia',
      'separation-under-one-roof-australia','how-to-prepare-for-family-mediation-australia',
      'child-support-care-percentage-australia','family-law-time-limits-australia',
      'long-distance-parenting-plan-australia','property-valuation-family-law-australia',
      'fair-work-dismissal-changes-2026',
      'adult-child-maintenance-australia','medical-decisions-for-children-after-separation',
      'special-needs-child-separation-australia']

def content_only(s):
    s=re.sub(r'<header.*?</header>','',s,flags=re.S)
    s=re.sub(r'<footer.*?</footer>','',s,flags=re.S)
    return s

print("=== AUTHORITY LINK STANDARD CHECK (min 2 per post) ===")
allpass=True
for slug in BLOG:
    p=os.path.join(SITE,slug,"index.html")
    if not os.path.exists(p): continue
    s=content_only(open(p).read())
    links=re.findall(r'href=[\'"](https?://[^\'"]+)[\'"]',s)
    auth=[l for l in links if any(d in l for d in AUTH_DOMAINS)]
    status="PASS" if len(auth)>=2 else "FAIL — needs more"
    if len(auth)<2: allpass=False
    print(f"  [{status}] {slug}: {len(auth)} authority links")
print()
print("ALL POSTS MEET STANDARD" if allpass else "SOME POSTS BELOW STANDARD — add citations")

# New posts must not compete with a page we already have.
print("\n=== OVERLAP CHECK (new posts against every existing page) ===")
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_overlap
if check_overlap.main(["--new"]):
    print("DO NOT PUBLISH: remove the clashing post and choose another topic.")
    sys.exit(1)
