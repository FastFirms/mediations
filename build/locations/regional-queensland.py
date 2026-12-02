"""Regional Queensland hub. Replaces mackay-, rockhampton- and toowoomba-mediation (redirected here).
Angle: one H2 per town, built around how work, land and distance shape a separation in each.
Facts checked 2026-12-02 (see sources). Old pages' unverified claims (90% rate, court-cost table,
"Mackay served from Rockhampton") were deliberately NOT carried over."""

D = "2026-12-02"
FCFCOA = "https://www.fcfcoa.gov.au/court-locations"
FRAL = "https://www.familyrelationships.gov.au/separation/family-mediation-dispute-res"

PAGE = dict(
    slug="regional-queensland-mediation",
    city="Regional Queensland",
    state="QLD",
    office=False,
    presence=("We don&rsquo;t have an office in regional Queensland. Mediation runs by secure video, or in person "
              "at a booked venue on request. Our nearest staffed office is in Brisbane; the others are in Sydney, "
              "Melbourne and Perth."),
    hero_img="hero-mediation-session.jpg",
    title="Regional QLD Mediation | Family & Property Mediators",
    desc="Fixed-fee mediation for Mackay, Rockhampton, Toowoomba and Bundaberg families: mine rosters, farm property and long drives, handled by video.",
    h1="Mediation across <em>regional Queensland</em>",
    eyebrow="Mackay · Rockhampton · Toowoomba · Bundaberg",
    lede=("For separating parents, couples and workplaces in Mackay, Rockhampton, Toowoomba, Bundaberg and the "
          "country between them. A fixed fee, a free first consultation, and sessions by secure video or at a "
          "venue booked near you."),
    takeaway=("Each of these four centres is listed as a location of the Federal Circuit and Family Court, so a "
              "court is never far away. What is hard is the rest: shift rosters, farms that can&rsquo;t simply be "
              "sold, and parents hours apart. Mediation can be arranged around all three, and it can usually happen "
              "within weeks, not months."),
    sections=[
        ("courts", "Family courts in regional Queensland", """
<p>The <a href="https://www.fcfcoa.gov.au/court-locations" rel="noopener" target="_blank">Federal Circuit and Family
Court of Australia</a> lists Bundaberg, Cairns, Hervey Bay, Mackay, Rockhampton, Toowoomba and Townsville among its
court locations in Queensland, alongside Brisbane. If your matter does end up in court, it is likely to be heard
somewhere in the region rather than in the capital.</p>
<p>Before you can apply for parenting orders, the law usually expects you to have tried family dispute resolution
(FDR) and to file a certificate from the practitioner. The exemptions include family violence or child abuse,
urgency, and a person being unable to take part effectively, for example because of where they live. If violence
is part of your story, start with our page on <a href="/domestic-violence-and-family-law/">family violence and
family law</a>. For property there is no certificate, but the court still expects a genuine attempt to settle
first, and a mediated agreement can be filed as consent orders without anyone appearing.</p>"""),

        ("mackay", "Mackay, the Whitsundays and the Bowen Basin", """
<p>Mackay has its own listing among the court&rsquo;s locations, so families in the city, Sarina, Proserpine,
Airlie Beach and the Whitsunday islands have a local court if one is needed. Most separations here never get that
far, but many share one feature: at least one parent works in the Bowen Basin coal mines or in the businesses that
service them.</p>
<p>That shapes the parenting conversation in three ways.</p>
<ul>
<li><strong>Rosters, not weekdays.</strong> Seven-on seven-off, eight-and-six and four-on four-off patterns don&rsquo;t
line up with a school week. A workable plan is written around the swing itself: which days are home days, who does
school drop-off in a night-shift week, and what happens when a crew change moves at short notice.</li>
<li><strong>Drive-in drive-out.</strong> A parent based in a mining town such as Moranbah or Dysart may be several
hours from the children. Handover points, who drives and who pays for fuel are worth settling in writing.</li>
<li><strong>Uneven income.</strong> Bonuses, overtime and contract work make mine income lumpy. In a property
settlement that affects how future earning capacity is weighed, and it affects child support. Bring a year or more of
payslips, not one.</li>
</ul>
<p>Sessions can be booked on a home block. A parent on site can join a short video session from camp, or we can run
shuttle mediation, where the mediator moves between two private online rooms and you never have to face each
other on screen.</p>"""),

        ("rockhampton", "Rockhampton, Gladstone and the Capricorn Coast", """
<p>Rockhampton is also listed as a court location. The families we hear from in central Queensland are spread
across Rockhampton itself, Yeppoon and the Capricorn Coast, the industrial port at Gladstone and the Central
Highlands around Emerald. A two- or three-hour drive between parents is common.</p>
<p>The practical problem is usually not the law but logistics: getting two people, their lawyers and sometimes a
valuer into one room. Video removes most of that. Each person joins from home or from their solicitor&rsquo;s
office, documents are shared on screen, and if agreement is reached the terms are written up before everyone logs
off. Cattle properties, shift work at the port and two households in different towns can all be dealt with in the
same session.</p>"""),

        ("toowoomba", "Toowoomba and Darling Downs farm property", """
<p>Toowoomba is listed among the court&rsquo;s locations too, and it is the natural centre for families on the
Darling Downs, in the Lockyer Valley and further west into South West Queensland.</p>
<p>When a separating couple owns farmland, the asset pool looks different. Land, water allocations, machinery,
livestock and a family trust or partnership can all be in play, and the farm is often both the home and the
business. Selling it may be the last thing either person wants. Mediation gives room for options a court is less
likely to design on its own: one partner keeping the land and paying the other out over time, a lease-back,
dividing a parcel, or keeping a shared interest until a later sale.</p>
<p>Parents and in-laws are often part of the story, especially where land has passed down a generation or the
older couple still have money in the business. They are not parties to the mediation, but their position may need
to be understood. Valuations of land, plant and stock should be agreed, or at least exchanged, before the session.
Our guide to <a href="/what-is-in-the-property-pool/">what goes into the property pool</a> is a good place to start.</p>"""),

        ("bundaberg", "Bundaberg and the Wide Bay", """
<p>Bundaberg and nearby Hervey Bay both appear on the court&rsquo;s list of locations. Families in Bargara, Childers
and the Burnett often find that one parent has moved for work or family support, so arrangements need to cover school
terms in one town and holidays in another. Seasonal work in horticulture can make income and availability shift
through the year, which is worth building into a parenting plan from the start rather than revisiting each
season.</p>"""),

        ("services", "What we mediate in regional Queensland", """
<p>Most regional work is family law, but not all of it:</p>
<ul>
<li><a href="/parenting-plan-mediation/">Parenting plan mediation</a>: arrangements that fit a roster, a school
term and the distance between two homes.</li>
<li><a href="/property-settlement-mediation/">Property settlement mediation</a>: the house, super, farm assets and
business interests, with the agreement drafted for consent orders.</li>
<li><a href="/shuttle-mediation/">Shuttle mediation</a>: separate rooms where direct contact isn&rsquo;t appropriate.</li>
<li><a href="/workplace-mediation/">Workplace mediation</a> for regional employers, and
<a href="/estate-dispute-mediation/">estate disputes</a> where a farm or family business is in the estate.</li>
</ul>"""),

        ("costs", "What mediation costs from the regions", """
<p>The family fee is fixed and is the same whether you live in Brisbane or Bowen. You don&rsquo;t pay for a
mediator&rsquo;s travel when the session runs by video. If you prefer to meet in person, we can book a venue
in the region; any room hire is quoted before you commit.</p>
<p>Other costs may still apply: your own lawyer, a land valuer or an accountant for a trust. Those exist in court
as well. For a comparison, see <a href="/costs-of-going-to-court/">what going to court costs</a>.</p>"""),

        ("areas", "Towns we mediate for", """
<p>Families and businesses right across the region, including:</p>
<ul>
<li><strong>Mackay and Whitsunday:</strong> Mackay, Sarina, Proserpine, Airlie Beach, Bowen, Moranbah and Dysart.</li>
<li><strong>Central Queensland:</strong> Rockhampton, Yeppoon, Gladstone, Emerald and Biloela.</li>
<li><strong>Darling Downs and the south-west:</strong> Toowoomba, Dalby, Warwick, Stanthorpe, Chinchilla, Gatton
and Roma.</li>
<li><strong>Wide Bay-Burnett:</strong> Bundaberg, Bargara, Childers, Hervey Bay and Maryborough.</li>
</ul>
<p>Further north, see our <a href="/townsville-mediation/">Townsville</a> and <a href="/cairns-mediation/">Cairns</a>
pages.</p>"""),
    ],
    faqs=[
        ("Is there a family court in Mackay?",
         "Yes. Mackay is listed among the court locations of the Federal Circuit and Family Court of Australia, as are Rockhampton, Toowoomba, Bundaberg and Hervey Bay. Mediation does not depend on any of them; it runs by video or at a booked venue."),
        ("Can we mediate around a mine roster?",
         "Yes. Sessions can be booked on home days, and a parent on site can join by video. Parenting plans for mine workers are usually written around the roster pattern rather than a fixed weekly schedule, with a rule for short-notice changes."),
        ("We own a farm on the Darling Downs. Does it have to be sold?",
         "Not necessarily. In mediation you can agree that one person keeps the land and pays the other out, over time if needed, or another arrangement that suits you both. It helps to exchange valuations of the land, plant and stock first, and to get legal and tax advice before signing."),
        ("Do we have to try mediation before going to court?",
         "For parenting orders, usually yes: you need a certificate from a family dispute resolution practitioner unless an exemption applies, such as family violence, urgency, or being unable to take part effectively, for example because of where you live."),
        ("Can a mediated agreement be made legally binding?",
         "Yes. A property agreement can be filed with the court as consent orders, or set out in a binding financial agreement with independent legal advice for each of you. A parenting plan can also be turned into consent orders."),
    ],
    nearby=[("townsville-mediation", "Mediation in Townsville"), ("brisbane-mediation", "Mediation in Brisbane")],
    guides=[("online-mediation-australia", "How online mediation works"),
            ("section-60i-certificates", "Section 60I certificates"),
            ("consent-orders", "Consent orders explained")],
    area_served=["Regional Queensland", "Mackay", "Whitsunday", "Rockhampton", "Gladstone", "Toowoomba",
                 "Darling Downs", "Bundaberg", "Hervey Bay"],
    sources=[
        ("FCFCOA court locations include Bundaberg, Cairns, Hervey Bay, Mackay, Rockhampton, Toowoomba and Townsville (plus Brisbane)", FCFCOA, D),
        ("Parenting orders: FDR usually compulsory first; exemptions include family violence/child abuse, urgency, consent orders, inability to participate effectively (e.g. geographical location)", FRAL, D),
        ("FDR need not be face-to-face; can be by phone or video, including because participants live far apart", FRAL, D),
    ],
)
