"""Parramatta / Western Sydney hub. No office here: sessions run from Kent St (CBD) or by video.
Angle: the Parramatta registry, Blacktown, Penrith, Liverpool, the Hills. Facts checked 2026-12-02."""

D = "2026-12-02"
LOC = "https://www.fcfcoa.gov.au/court-locations"
FDR = "https://www.familyrelationships.gov.au/separation/family-mediation-dispute-res"

PAGE = dict(
    slug="parramatta-mediation",
    city="Parramatta",
    state="NSW",
    office=False,
    parent=("sydney-mediation", "Mediation in Sydney"),
    presence=("We don&rsquo;t have an office in Parramatta. Sessions run from our Kent St office in the Sydney CBD, "
              "or by secure video."),
    hero_img="hero-parenting-plan-mediation.jpg",
    title="Mediation Parramatta | Parenting & Property Mediators",
    desc="Family mediation for Western Sydney: Blacktown, Penrith, Liverpool and the Hills. Fixed fee, free first consultation, by video or at our CBD office.",
    h1="Mediation in <em>Parramatta</em>",
    eyebrow="Western Sydney · by video or at our CBD office",
    lede=("For families in Parramatta and right across Western Sydney who want parenting and property sorted without "
          "a contested hearing. A fixed family fee, a free first consultation, and sessions by secure video from home "
          "or at our office in town."),
    takeaway=("The Federal Circuit and Family Court has its own registry in Parramatta, separate from the city one. "
              "Before a parenting case can be filed there, most parents need to try family dispute resolution. "
              "Doing that by video means nobody in Penrith, Blacktown or Liverpool has to lose a day to traffic, "
              "and the agreement carries the same weight."),
    sections=[
        ("registry", "The Parramatta registry and what comes before it", """
<p>The <a href="https://www.fcfcoa.gov.au/court-locations" rel="noopener" target="_blank">Federal Circuit and Family Court of Australia</a>
lists a registry at Parramatta in its court locations, alongside the Lionel Bowen Building in the city. For a lot of
families in the west, it is the court they picture when they think about separating.</p>
<p>What most people don&rsquo;t realise is that the law puts a step in front of it. Separated parents usually have to
make a genuine attempt at family dispute resolution before applying for parenting orders. If it doesn&rsquo;t settle
things, an accredited practitioner can issue a section 60I certificate so the application can go ahead. Our
<a href="/section-60i-certificates/">plain-English guide to the certificate</a> covers what it records.</p>
<p>There are exemptions. They include family violence or child abuse, urgency, and situations where a person
can&rsquo;t take part effectively. If any of those apply, start with our page on
<a href="/domestic-violence-and-family-law/">family violence and family law</a>, or speak to a lawyer before contacting
the other parent.</p>"""),

        ("west", "Built for how Western Sydney families live", """
<p>Western Sydney covers a lot of ground. A parent in Rouse Hill and a parent in Campbelltown can be well over an hour
apart in peak traffic, and plenty of families have grandparents doing pick-ups from a third suburb. The details that
make a parenting plan workable out here tend to be practical ones:</p>
<ul>
<li><strong>Handover points</strong> that suit both homes, such as a school, a shopping centre or a station on the
T1 or T2 line, rather than a long drive at 5pm on a Friday.</li>
<li><strong>Shift and roster work.</strong> Nurses, warehouse staff, tradies and transport workers often can&rsquo;t
commit to a fixed weekday. A plan can run on a fortnightly roster instead.</li>
<li><strong>Extended family.</strong> Many families rely on grandparents or relatives for care. A plan can name who
does what without either parent giving up their say.</li>
<li><strong>Language.</strong> If either of you would be more comfortable with an interpreter, raise it at intake and
we will talk through the options.</li>
</ul>
<p>None of this needs to be settled in one go. A first session often focuses on the next school term, with a review
date built in once everyone can see how it works.</p>"""),

        ("services", "Parenting, property and other disputes", """
<p>Most families who contact us from the west want help with children, property or both. Our
<a href="/family-law-mediation/">family law mediation</a> page sets out how a combined session works. For the detail
on each, the city-wide pages apply to you too: <a href="/parenting-mediation-sydney/">parenting mediation</a> and
<a href="/property-settlement-mediation-sydney/">property settlement mediation</a>.</p>
<p>Property out here often means a house in a growth corridor with a large mortgage, sometimes a block bought off the
plan, and super that is worth more than people expect. Agreements can be made binding through consent orders or a
financial agreement, and we encourage each of you to get independent legal advice first.</p>
<p>We also help employers based around the Parramatta CBD and the Norwest business park with
<a href="/workplace-mediation/">workplace mediation</a>, and families with
<a href="/estate-dispute-mediation/">estate and inheritance disputes</a>.</p>"""),

        ("video", "Why most of our western clients choose video", """
<p>We don&rsquo;t have rooms in the west, and we would rather say so plainly. What we offer is a choice. You can meet
at our office in the city, or run the whole process online. Most families from the west pick video, for three reasons.
There is no drive on the M4 or the M5, nobody has to arrange child care for a whole day, and each person can sit
somewhere they feel safe.</p>
<p>Online sessions can also be run in shuttle format, with the mediator speaking to each of you in a private virtual
room and passing proposals back and forth. That suits couples who are not ready to talk face to face. Our
<a href="/shuttle-mediation-guide/">shuttle mediation guide</a> explains how it works.</p>"""),

        ("costs", "Costs", """
<p>Family mediation is a fixed fee, set out in the box below, and the first consultation is free. If money is tight,
our reduced-fee Access Mediation may be available. You may still pay separately for your own lawyer or a property
valuation. For a broader comparison with litigation, see <a href="/costs-of-going-to-court/">the cost of going to
court</a>.</p>"""),

        ("areas", "Suburbs and districts we work with", """
<ul>
<li><strong>Central west:</strong> Parramatta, Westmead, Merrylands, Granville, Auburn and Wentworthville.</li>
<li><strong>Blacktown and the north-west:</strong> Blacktown, Mount Druitt, Seven Hills, Marsden Park and Schofields.</li>
<li><strong>The Hills District:</strong> Castle Hill, Baulkham Hills, Kellyville, Rouse Hill and Norwest.</li>
<li><strong>Penrith and the outer west:</strong> Penrith, St Marys, Emu Plains and the lower Blue Mountains.</li>
<li><strong>South-west:</strong> Liverpool, Fairfield, Cabramatta, Campbelltown and Camden.</li>
</ul>
<p>Our main page for the rest of the city is <a href="/sydney-mediation/">mediation in Sydney</a>.</p>"""),
    ],
    faqs=[
        ("Do you have an office in Parramatta?",
         "No. Sessions run from our Kent St office in the Sydney CBD, or by secure video, which is what most Western Sydney families choose. The fee and process are the same either way."),
        ("Would our case go to the Parramatta registry if mediation fails?",
         "It may. The Federal Circuit and Family Court has a registry at Parramatta as well as one in the city, but the court decides where a matter is listed. Your lawyer can tell you what to expect."),
        ("Do we need a certificate before applying for parenting orders?",
         "Usually yes. Parents generally need to attempt family dispute resolution and obtain a section 60I certificate first. Exemptions include family violence, child abuse and urgency."),
        ("Can a parenting plan work around shift or roster work?",
         "Yes. Plans can be written around a fortnightly or rotating roster rather than a fixed week, with a clear process for swapping days when shifts change."),
        ("Can we have an interpreter?",
         "Tell us at intake if either of you would like one, and we will talk through what can be arranged for your session."),
    ],
    nearby=[("sydney-mediation", "Mediation in Sydney"), ("wollongong-mediation", "Mediation in Wollongong")],
    guides=[("section-60i-certificates", "Section 60I certificates"),
            ("shuttle-mediation-guide", "How shuttle mediation works"),
            ("parenting-plans-guide", "Parenting plans guide")],
    area_served=["Parramatta", "Western Sydney", "Blacktown", "Penrith", "Liverpool", "Castle Hill", "Fairfield"],
    sources=[
        ("FCFCoA lists a registry at Parramatta, separate from Sydney - Lionel Bowen Building", LOC, D),
        ("FDR is compulsory before applying for parenting orders; a 60I certificate can be issued by an accredited FDR practitioner", FDR, D),
        ("Exemptions include family violence or child abuse, urgency, and inability to participate effectively", FDR, D),
    ],
)
