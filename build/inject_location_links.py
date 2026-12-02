#!/usr/bin/env python3
"""Post-build: add one contextual body link to a location hub on each source page
(CLAUDE-TASK-location-pages.md, Step 5). Every hub gets >= 3 contextual links from
guides/service/family-lawyer pages, with varied anchors (no exact-match anchor used
more than twice site-wide). Sydney's links live in inject_sydney_links.py.
Idempotent: one marker per (source, hub). Run after any generator rebuild."""
import os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def A(hub, text):
    return f'<a href="/{hub}/">{text}</a>'


# (source page, hub, sentence)
LINKS = [
    # Parramatta / Western Sydney
    ("penrith-family-lawyers", "parramatta-mediation", "Many Penrith families also look at {a} before involving the court."),
    ("campbelltown-family-lawyers", "parramatta-mediation", "If you&rsquo;re in the south-west, our page on {a} covers the Parramatta registry and travel options."),
    ("relocation-with-children-after-separation", "parramatta-mediation", "Moving across Greater Sydney raises its own questions; see {a}."),
    # Melbourne
    ("melbourne-family-lawyers", "melbourne-mediation", "You can also meet a mediator at our Collins St office; see {a}."),
    ("family-relationship-centre-vs-private-mediation", "melbourne-mediation", "In Victoria, we compare the free state service with private options on our page about {a}."),
    ("victorian-right-to-work-from-home", "melbourne-mediation", "For family matters as well as workplace ones, see {a}."),
    # Brisbane
    ("ipswich-family-lawyers", "brisbane-mediation", "Our nearest office is in the Brisbane CBD; read about {a}."),
    ("legal-aid-vs-private-mediation", "brisbane-mediation", "Queensland readers can compare the state&rsquo;s free centres with {a}."),
    ("co-parenting-mediation", "brisbane-mediation", "Based in south-east Queensland? See {a}."),
    # Perth
    ("perth-family-lawyers", "perth-mediation", "WA has its own family court and de facto laws; see {a}."),
    ("mandurah-family-lawyers", "perth-mediation", "Sessions run at our St Georges Tce office or by video; see {a}."),
    ("de-facto-mediation", "perth-mediation", "De facto property in Western Australia follows state law; our page on {a} explains how."),
    # Adelaide
    ("adelaide-family-lawyers", "adelaide-mediation", "We mediate for South Australian families mostly by secure video; see {a}."),
    ("online-divorce", "adelaide-mediation", "For how this works in South Australia, see {a}."),
    ("how-to-resolve-your-family-law-dispute-online", "adelaide-mediation", "Our page on {a} explains the online-first model in practice."),
    # Canberra
    ("canberra-family-lawyers", "canberra-mediation", "For parenting and property mediation across the ACT and Queanbeyan, see {a}."),
    ("workplace-mediation-canberra", "canberra-mediation", "Separating rather than resolving a workplace issue? See {a}."),
    ("flexible-work-request-refused", "canberra-mediation", "Public servants juggling postings and parenting can read about {a}."),
    # Gold Coast
    ("gold-coast-family-lawyers", "gold-coast-mediation", "If the two of you live either side of the Tweed border, see {a}."),
    ("separating-after-the-holidays", "gold-coast-mediation", "Coastal families can start with {a}."),
    ("should-i-move-out-of-the-family-home", "gold-coast-mediation", "On the Glitter Strip? Read about {a}."),
    # Newcastle
    ("newcastle-family-lawyers", "newcastle-mediation", "Hunter families can also read about {a}, including shift-work parenting plans."),
    ("central-coast-family-lawyers", "newcastle-mediation", "North of the Hawkesbury, see {a}."),
    ("who-pays-school-fees-after-separation", "newcastle-mediation", "For families in the Hunter, see {a}."),
    # Wollongong
    ("wollongong-family-lawyers", "wollongong-mediation", "Illawarra families often start with {a} before involving the court."),
    ("separation-under-one-roof", "wollongong-mediation", "South of Sydney? See {a}."),
    ("online-mediation-how-virtual-sessions-work-and-why-theyre-effective", "wollongong-mediation", "Commuting north for work makes video sessions useful; see {a}."),
    # Geelong
    ("geelong-family-lawyers", "geelong-mediation", "For Geelong and the Surf Coast, see {a}."),
    ("ballarat-family-lawyers", "geelong-mediation", "Western Victorian families can also read about {a}."),
    ("what-is-in-the-property-pool", "geelong-mediation", "Dividing property near Geelong? See {a}."),
    # Bendigo
    ("bendigo-family-lawyers", "bendigo-mediation", "For central Victoria, see {a}."),
    ("mediation-before-divorce", "bendigo-mediation", "Living in the goldfields region? Read about {a}."),
    ("how-long-does-mediation-take", "bendigo-mediation", "Distances in regional Victoria change the timing; see {a}."),
    # Hobart & Tasmania
    ("hobart-family-lawyers", "hobart-mediation", "Across the state, see {a}."),
    ("launceston-family-lawyers", "hobart-mediation", "Northern Tasmanian families can read about {a}, including the Launceston registry."),
    ("online-mediation-australia", "hobart-mediation", "Across Bass Strait, see {a}."),
    # Darwin
    ("darwin-family-lawyers", "darwin-mediation", "For the Top End, including Defence families, see {a}."),
    ("divorce-without-a-lawyer", "darwin-mediation", "In the Northern Territory, see {a}."),
    ("what-happens-if-mediation-fails", "darwin-mediation", "For Territory families, see {a}."),
    # Cairns
    ("how-to-protect-your-online-privacy-following-separation", "cairns-mediation", "In Far North Queensland, where most sessions run online, see {a}."),
    ("delaying-property-settlement", "cairns-mediation", "Separating in the far north? See {a}."),
    ("private-vs-free-mediation", "cairns-mediation", "For families from the tablelands to the Cape, see {a}."),
    # Townsville
    ("townsville-family-lawyers", "townsville-mediation", "Defence families posted to North Queensland can read about {a}."),
    ("parenting-plan-template", "townsville-mediation", "Posted to North Queensland? See {a}, including deployment clauses."),
    ("who-pays-for-mediation", "townsville-mediation", "For North Queensland families, see {a}."),
    # Sunshine Coast
    ("child-support-mediation", "sunshine-coast-mediation", "North of Brisbane? Read about {a}."),
    ("grandparents-mediation", "sunshine-coast-mediation", "For families between Caloundra and Noosa, see {a}."),
    ("spousal-support-mediation", "sunshine-coast-mediation", "For the coast and hinterland, see {a}."),
    # Regional Queensland
    ("rockhampton-family-lawyers", "regional-queensland-mediation", "For central Queensland, including Rockhampton and Mackay, see {a}."),
    ("toowoomba-family-lawyers", "regional-queensland-mediation", "Darling Downs families with farm property can read about {a}."),
    ("business-in-divorce", "regional-queensland-mediation", "If a family farm or Bowen Basin income is involved, see {a}."),
    # Regional NSW
    ("family-law-cost-estimator", "regional-nsw-mediation", "Moving to or from the country? See {a}."),
    ("getting-ready-for-separation", "regional-nsw-mediation", "From the Mid-North Coast to the Riverina, see {a}."),
    ("bfa-or-consent-orders", "regional-nsw-mediation", "For country NSW, see {a}."),
]

ANCHORS = {
    "parramatta-mediation": ["mediation in Western Sydney", "Parramatta and Western Sydney mediation", "mediating from Western Sydney"],
    "melbourne-mediation": ["mediation in Melbourne", "Melbourne family mediation", "our Melbourne mediators"],
    "brisbane-mediation": ["mediating in Brisbane", "private mediation in Brisbane", "Brisbane family mediation"],
    "perth-mediation": ["mediation in Perth", "how mediation works in WA", "Perth family mediation"],
    "adelaide-mediation": ["mediation for Adelaide families", "online mediation in Adelaide", "Adelaide family mediation"],
    "canberra-mediation": ["family mediation in Canberra", "mediation in the ACT", "Canberra parenting and property mediation"],
    "gold-coast-mediation": ["mediation on the Gold Coast", "Gold Coast family mediation", "mediating on the Gold Coast"],
    "newcastle-mediation": ["mediation in Newcastle", "Newcastle and Hunter mediation", "family mediation in the Hunter"],
    "wollongong-mediation": ["mediation in Wollongong", "Illawarra family mediation", "Wollongong family mediation"],
    "geelong-mediation": ["mediation in Geelong", "Geelong family mediation", "family mediation around Geelong"],
    "bendigo-mediation": ["mediation in Bendigo", "Bendigo family mediation", "central Victorian mediation"],
    "hobart-mediation": ["mediation in Hobart and Tasmania", "Tasmanian family mediation", "mediation across Tasmania"],
    "darwin-mediation": ["mediation in Darwin", "Darwin family mediation", "Top End mediation"],
    "cairns-mediation": ["mediation in Cairns", "Cairns family mediation", "Far North Queensland mediation"],
    "townsville-mediation": ["mediation in Townsville", "Townsville family mediation", "North Queensland mediation"],
    "sunshine-coast-mediation": ["Sunshine Coast mediation", "mediation on the Sunshine Coast", "Sunshine Coast family mediation"],
    "regional-queensland-mediation": ["mediation in regional Queensland", "regional Queensland mediation", "mediation across regional Queensland"],
    "regional-nsw-mediation": ["mediation in regional NSW", "regional NSW mediation", "country NSW mediation"],
}


def insert(d, marker, sentence):
    i = d.find("<main")
    h = d.find("<h2", i)
    while h > 0 and re.search(r"Key takeaway|Enquiry received|Thank|On this page", d[h:d.find("</h2>", h)]):
        h = d.find("<h2", h + 3)
    j = d.find("</p>", h if h > 0 else i)
    if j < 0:
        return None
    j += 4
    return d[:j] + f'\n<p {marker}>{sentence}</p>' + d[j:]


def main():
    used = {}
    n = skipped = 0
    for src, hub, tmpl in LINKS:
        k = used.get(hub, 0); used[hub] = k + 1
        anchor = ANCHORS[hub][k % len(ANCHORS[hub])]
        sentence = tmpl.format(a=A(hub, anchor))
        p = os.path.join(ROOT, src, "index.html")
        if not os.path.exists(p) or not os.path.exists(os.path.join(ROOT, hub, "index.html")):
            print("skip (missing)", src, "->", hub); skipped += 1; continue
        d = open(p, encoding="utf-8").read()
        marker = f'data-loc-link="{hub}"'
        if marker in d:
            continue
        out = insert(d, marker, sentence)
        if out is None:
            print("no anchor point", src); skipped += 1; continue
        open(p, "w", encoding="utf-8").write(out); n += 1
    print(f"Location links injected: {n}, skipped: {skipped}")


if __name__ == "__main__":
    main()
