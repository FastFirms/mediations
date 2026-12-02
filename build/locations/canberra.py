"""Canberra hub. Angle: public-service households (postings, Commonwealth super, discretion), Queanbeyan across
the NSW border, the Canberra court location. Absorbs useful parts of the redirected Canberra divorce,
parenting and property pages. /workplace-mediation-canberra/ stays and is linked. No advice on security
clearances (no accessible official source; AGSVA pages JS-rendered, PSPF returned 403).
Facts checked 2026-12-02 (see sources)."""

D = "2026-12-02"
LOC = "https://www.fcfcoa.gov.au/court-locations"
FP = "https://www.fcfcoa.gov.au/fl/fp/overview"
FDR = "https://www.fcfcoa.gov.au/fl/family-dispute-resolution"
DIV = "https://www.fcfcoa.gov.au/fl/divorce/divorce-overview"

PAGE = dict(
    slug="canberra-mediation",
    city="Canberra",
    state="ACT",
    office=False,
    hero_img="hero-parenting-plan-mediation.jpg",
    title="Mediation Canberra | Parenting, Property & APS Workplace",
    desc="Fixed-fee family and workplace mediation for the ACT and Queanbeyan, by secure video or at a booked venue. Private, practical, free first consultation.",
    h1="Mediation in <em>Canberra</em>",
    eyebrow="Canberra, the ACT &amp; Queanbeyan · Online-first",
    lede=("For separating couples, parents and public-sector workplaces in the ACT and the surrounding NSW region. "
          "Fixed fees, a free first consultation, and sessions by secure video or at a venue we book for you."),
    takeaway=("Many ACT households work for government, value discretion and move for postings. Mediation keeps the "
              "terms of a separation private and can plan around a future move. Queanbeyan sits in NSW, but family "
              "law is federal, so the same court, rules and process apply on both sides of the border."),
    sections=[
        ("court", "The court and the rules that apply", """
<p>Family law in the ACT is run by the
<a href="https://www.fcfcoa.gov.au/court-locations" rel="noopener" target="_blank">Federal Circuit and Family Court of Australia</a>,
which lists a Canberra location. The same federal law applies whether you live in Belconnen or across the border
in Queanbeyan or Jerrabomberra.</p>
<p>A few rules shape any negotiation:</p>
<ul>
<li><strong>Family dispute resolution first.</strong> For parenting orders, the court says FDR is mandatory before an
application can be filed, unless an exemption is granted. Family violence and urgency are among the grounds. See
<a href="/domestic-violence-and-family-law/">family violence and family law</a> if that applies to you.</li>
<li><strong>Property time limits.</strong> Married couples have 12 months after a divorce becomes final to apply for
property orders. De facto partners have two years from the end of the relationship.</li>
<li><strong>Divorce itself</strong> needs at least 12 months of separation, which can include time living
separately under one roof. The divorce doesn&rsquo;t settle property or parenting; those are separate.</li>
</ul>"""),

        ("aps", "Separating when one or both of you work in the public service", """
<p>A large share of local households include someone in the Australian Public Service, the Defence organisation
or a national institution. That brings a few practical issues to the table.</p>
<p><strong>Postings and moves.</strong> Diplomatic, Defence and some agency roles involve postings interstate or
overseas. A parenting plan that only works while both parents live in the territory can fail the moment a posting
is offered. It is worth agreeing in advance how much notice is given, whether children would move, and how time
and travel costs are shared if they don&rsquo;t.</p>
<p><strong>Commonwealth super.</strong> Some public servants, current and former, belong to defined benefit
schemes. These are valued differently from an ordinary accumulation account, and the figure on a member statement
is not always the figure used in a property split. Getting a proper valuation before mediation saves a stalled
session.</p>
<p><strong>Security clearances.</strong> People who hold a clearance sometimes ask whether a separation affects it.
We can&rsquo;t advise on that. Your agency security adviser is the right person to ask about any reporting
obligations, and you can raise it with them before or after mediation.</p>
<p><strong>Discretion.</strong> In a city where colleagues may know both of you, the privacy of mediation is often the
main reason people choose it. A settlement reached in mediation does not become a public court judgment.</p>"""),

        ("queanbeyan", "Queanbeyan and the cross-border region", """
<p>Many families straddle the border: one parent in Tuggeranong, the other in Googong, or children at a school
in one jurisdiction and sport in the other. For family law the border is less of an issue than people expect,
because the federal Act applies to both. Where it does matter is in the practical detail, such as school terms,
changeover points and travel time. A changeover at a shopping centre that suits one parent can be a long drive for
the other once roadworks or a new job are factored in.</p>
<p>Some state-based matters, such as protection orders, are handled by different courts on each side of the
border. If you have an order in place, tell us at the first consultation so we can plan the format safely.</p>"""),

        ("services", "What we mediate for ACT clients", """
<ul>
<li><a href="/parenting-plan-mediation/">Parenting arrangements</a>: living arrangements, school and holidays,
travel and passports, and the certificate if you need one.</li>
<li><a href="/property-settlement-mediation/">Property settlement</a>: the home, super including defined benefit
interests, investments and debts.</li>
<li><a href="/divorce-mediation/">Divorce mediation</a>: parenting and money dealt with together.</li>
<li><a href="/workplace-mediation-canberra/">Workplace mediation in Canberra</a>: team conflict, grievances and
return-to-work matters for APS agencies and other ACT employers.</li>
</ul>
<p>We also mediate <a href="/estate-dispute-mediation/">estate disputes</a> and
<a href="/commercial-mediation/">business disputes</a>.</p>"""),

        ("formalising", "Making the agreement stick", """
<p>Once you agree, the terms can be written up as consent orders and filed with the court, or as a binding
financial agreement, which needs independent legal advice for each of you. For parenting, some families start with
a parenting plan and move to orders once they know the arrangements work. If you already have a lawyer, we work
alongside them, and we are happy to pause a session while you check a point with them.</p>"""),

        ("costs", "Costs", """
<p>Family mediation is a fixed fee, set out below. You may still pay for your own legal advice, a property valuation
or an actuarial valuation of a defined benefit interest. If you want to meet in person, we will quote a venue and
travel before you commit. <a href="/costs-of-going-to-court/">See what going to court costs</a> for comparison.</p>"""),

        ("areas", "Where our ACT and region clients are", """
<ul>
<li><strong>Inner north and south:</strong> the city, Braddon, Kingston, Barton and the parliamentary triangle.</li>
<li><strong>Districts:</strong> Belconnen, Gungahlin, Woden, Weston Creek, Molonglo and Tuggeranong.</li>
<li><strong>Across the border:</strong> Queanbeyan, Jerrabomberra, Googong, Bungendore and Yass.</li>
<li><strong>Further afield:</strong> Goulburn, Cooma and the South Coast, and parents posted interstate or overseas, by video.</li>
</ul>"""),
    ],
    faqs=[
        ("Do you have an office in Canberra?",
         "No. Our staffed offices are in Sydney, Melbourne, Brisbane and Perth. ACT clients mediate by secure video, or we book a meeting venue on request, with venue and travel quoted first."),
        ("We live in Queanbeyan. Does NSW law apply instead?",
         "For parenting and property between separating couples, no. Family law is federal, so the same Act and the same federal court apply in Queanbeyan as in the ACT. Some state matters, such as protection orders, differ across the border."),
        ("Can a parenting plan cover a future posting?",
         "Yes. Many public-sector and Defence families agree on notice periods, whether the children would move, and how travel costs are shared if a posting comes up. Building that in now avoids a fresh dispute later."),
        ("Will separating affect my security clearance?",
         "We can&rsquo;t advise on that. Ask your agency security adviser about any reporting obligations. Mediation itself is confidential."),
        ("How much does family mediation cost?",
         "A fixed fee of $1,500 + GST per person, or $3,000 + GST in total, with a free first consultation. Reduced-fee Access Mediation starts from $495 + GST per person for eligible participants."),
    ],
    nearby=[("sydney-mediation", "Mediation in Sydney"), ("regional-nsw-mediation", "Mediation in regional NSW")],
    guides=[("section-60i-certificates", "Section 60I certificates"),
            ("binding-financial-agreements-guide", "Binding financial agreements guide"),
            ("parenting-plans-guide", "Parenting plans guide")],
    area_served=["Canberra", "Australian Capital Territory", "Queanbeyan", "Belconnen", "Tuggeranong", "Gungahlin"],
    sources=[
        ("FCFCoA court locations list Canberra", LOC, D),
        ("Parenting matters: FDR mandatory before filing unless an exemption is granted (s 60I(9))", FDR, D),
        ("Property applications: 12 months after divorce becomes final; de facto two years from breakdown", FP, D),
        ("Divorce requires at least 12 months' separation; can be separated under one roof", DIV, D),
    ],
)
