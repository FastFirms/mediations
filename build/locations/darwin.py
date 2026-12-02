"""Darwin hub. Already ranks ~8.6, so title and H1 are kept exactly. Angle: distance, remote and FIFO families,
Defence families (RAAF Base Darwin, Robertson Barracks), the Darwin and Alice Springs court locations.
Keeps the accurate parts of the previous page, reworded; drops its unsourced claims (90% rate, court timelines,
cost ranges). Facts checked 2026-12-02 (see sources)."""

D = "2026-12-02"
LOC = "https://www.fcfcoa.gov.au/court-locations"
FP = "https://www.fcfcoa.gov.au/fl/fp/overview"
FDR = "https://www.fcfcoa.gov.au/fl/family-dispute-resolution"

PAGE = dict(
    slug="darwin-mediation",
    city="Darwin",
    state="NT",
    office=False,
    hero_img="hero-family-law-mediation.jpg",
    title="Darwin Mediation | Accredited Family Mediators",
    desc="Accredited family, property and workplace mediation for the Top End and the NT, by secure video. Built around rosters, postings and distance. Fixed fees.",
    h1="Darwin <em>Mediation</em>",
    eyebrow="Darwin &amp; the Northern Territory · Online",
    lede=("For separating couples, parents, families and workplaces across the Northern Territory who want to reach "
          "agreement without a contested hearing. Nationally accredited mediators, fixed fees, a free first "
          "consultation, and sessions by secure video wherever you are."),
    takeaway=("Territory families are spread over huge distances, and many work rosters, shifts or Defence postings. "
              "Mediation by video means nobody has to fly or drive hundreds of kilometres to sit in a room. If you "
              "agree, the result can be made binding through consent orders, the same as an order made after a hearing."),
    sections=[
        ("why", "Why mediation suits the Territory", """
<p>When a relationship ends, whether between partners, relatives, business owners or an employer and employee,
the first instinct is often to brief lawyers and prepare for court. Sometimes that is the right call, and a good
lawyer will tell you when. For many disputes, though, a structured conversation with a neutral, accredited
mediator gets you to a workable agreement sooner and keeps the decision with the people who have to live with it.</p>
<p>The mediator does not take sides or impose an outcome. Their job is to run a confidential, orderly process,
make sure each of you is heard, and help you test options. What is said is generally without prejudice, and
nothing becomes a public record. That matters in a place where people tend to know each other through work,
school or the club.</p>"""),

        ("court", "How the court system fits in", """
<p>Family law in the NT is handled by the federal court. The
<a href="https://www.fcfcoa.gov.au/court-locations" rel="noopener" target="_blank">Federal Circuit and Family Court of Australia</a>
lists two Territory locations: Darwin and Alice Springs. For parenting orders, the court says family dispute
resolution is mandatory before an application can be filed, unless an exemption is granted. Exemptions cover
situations such as family violence and urgency; our page on
<a href="/domestic-violence-and-family-law/">family violence and family law</a> explains more.</p>
<p>Time limits also apply to property. Married couples have 12 months from the date a divorce becomes final to
apply for property orders, and de facto partners have two years from the end of the relationship. Starting
mediation well before those dates gives you room to reach agreement without the pressure of a deadline.</p>
<p>If you do agree, the terms can be filed as consent orders, which carry the same legal weight as orders made
after a hearing, or set out in a binding financial agreement with independent legal advice for each of you.</p>"""),

        ("defence", "Defence families and postings", """
<p>The Top End has a large Defence community. Defence describes
<a href="https://www.defence.gov.au/about/locations-property/base-induction/robertson-barracks" rel="noopener" target="_blank">Robertson Barracks</a>
as the Army&rsquo;s major establishment in the NT, home to the 1st Brigade and 1st Aviation Regiment, and
<a href="https://www.defence.gov.au/about/locations-property/base-induction/raaf-darwin" rel="noopener" target="_blank">RAAF Base Darwin</a>
as an operational joint civil-military airfield.</p>
<p>For a separating Defence family, the practical issues are usually timing and movement. One parent may be
deployed, on exercise or expecting a posting interstate. A parenting arrangement written only for the current
posting can fall apart the day the next one arrives. It helps to build in what happens if either parent is posted,
how far in advance the other parent is told, and how the children keep in touch during long absences.</p>
<p>Military superannuation can also sit in the property pool. Splitting it follows the same family law framework
as other super, but valuing some schemes needs specialist input, so we usually suggest getting that advice before
the session. We don&rsquo;t advise on Defence entitlements or housing; your own lawyer or Defence support services
are the right people for that.</p>"""),

        ("remote", "Remote, FIFO and shift-working families", """
<p>Plenty of Territory parents work rosters on mine sites, gas projects, cattle stations or in remote clinics and
schools. Parenting plans built around a normal working week rarely survive that. What tends to work is a plan
written around the roster itself: the swing pattern, what happens when shifts change at short notice, and how
video calls fit around site rules and time zones.</p>
<p>Distance shapes the process as well as the plan. A parent in Katherine or Tennant Creek and a parent in Palmerston
can each join from home. Where one person is on site, we can schedule around their days off. Where connectivity
is patchy, we plan shorter sessions and send documents ahead.</p>"""),

        ("services", "What we mediate for Territory clients", """
<ul>
<li><a href="/family-mediation/">Family mediation</a>: parenting and property together, without court.</li>
<li><a href="/divorce-mediation/">Divorce mediation</a>: settling parenting, property and finances as a marriage ends.</li>
<li><a href="/property-settlement-mediation/">Property settlement</a>: the home, debts, super and business interests.</li>
<li><a href="/parenting-plan-mediation/">Parenting arrangements</a>: child-focused plans and the certificate if you need one.</li>
<li><a href="/workplace-mediation/">Workplace mediation</a>, <a href="/commercial-mediation/">business disputes</a>
and <a href="/estate-dispute-mediation/">estate disputes</a>.</li>
</ul>
<p>Not sure the other person will take part? Our <a href="/online-mediation-australia/">online mediation page</a>
explains how a video session runs, which is often reassuring for someone hesitant.</p>"""),

        ("costs", "Costs compared with going to court", """
<p>Family mediation is a fixed fee, set out below, usually shared between the two of you. Court costs depend on how
far a matter goes and are much harder to predict, and in property cases both sides&rsquo; legal fees often come
out of the same pool you are trying to divide. You may still pay for your own legal advice or a valuation alongside
mediation. <a href="/costs-of-going-to-court/">See what going to court costs</a> for a fuller comparison.</p>"""),

        ("areas", "Where our Territory clients are", """
<ul>
<li><strong>Greater Darwin:</strong> the city, Palmerston, the northern suburbs and the rural area around
Howard Springs and Humpty Doo.</li>
<li><strong>Big Rivers and the centre:</strong> Katherine, Tennant Creek and Alice Springs.</li>
<li><strong>Remote communities and sites:</strong> Arnhem Land, Nhulunbuy, stations and project sites, by video.</li>
<li><strong>Interstate:</strong> one parent in the NT and the other in Queensland, WA or SA after a posting or move.</li>
</ul>"""),
    ],
    faqs=[
        ("Do you have an office in Darwin?",
         "No. Our staffed offices are in Sydney, Melbourne, Brisbane and Perth. Territory clients mediate by secure video, or we can book a meeting venue on request, which adds venue and travel costs."),
        ("Which court would hear our case in the Northern Territory?",
         "The Federal Circuit and Family Court of Australia, which lists Darwin and Alice Springs as its NT locations. For parenting orders you generally need to try family dispute resolution first, unless an exemption applies."),
        ("We are a Defence family facing a posting. Can mediation help?",
         "Yes. A parenting agreement can deal with what happens if either parent is posted or deployed, how much notice is given, and how the children stay in contact. We don&rsquo;t advise on Defence entitlements, so get that advice separately."),
        ("Can one of us join from a remote site or community?",
         "Yes, as long as there is a private space and a workable connection. We schedule around rosters and days off, and can run shorter sessions where the connection is unreliable."),
        ("How much does family mediation cost?",
         "A fixed fee of $1,500 + GST per person, or $3,000 + GST in total, with a free first consultation. Reduced-fee Access Mediation starts from $495 + GST per person for eligible participants."),
    ],
    nearby=[("perth-mediation", "Mediation in Perth"), ("adelaide-mediation", "Mediation in Adelaide")],
    guides=[("section-60i-certificates", "Section 60I certificates"),
            ("parenting-plans-guide", "Parenting plans guide"),
            ("costs-of-going-to-court", "The cost of going to court")],
    area_served=["Darwin", "Northern Territory", "Palmerston", "Katherine", "Alice Springs", "Tennant Creek"],
    sources=[
        ("FCFCoA court locations list Darwin and Alice Springs for the NT", LOC, D),
        ("Robertson Barracks: the Army's major establishment in the NT, home to 1st Brigade and 1st Aviation Regiment",
         "https://www.defence.gov.au/about/locations-property/base-induction/robertson-barracks", D),
        ("RAAF Base Darwin: an operational joint civil-military airfield",
         "https://www.defence.gov.au/about/locations-property/base-induction/raaf-darwin", D),
        ("Parenting matters: FDR mandatory before filing unless an exemption is granted (s 60I(9))", FDR, D),
        ("Property applications: 12 months after divorce becomes final; de facto two years from breakdown", FP, D),
    ],
)
