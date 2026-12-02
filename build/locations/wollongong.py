"""Wollongong / Illawarra hub. No office. Angle: no FCFCoA registry in the court's location list,
commuting to Sydney, shift work. Facts checked 2026-12-02 (see sources)."""

D = "2026-12-02"
LOC = "https://www.fcfcoa.gov.au/court-locations"
FDR = "https://www.familyrelationships.gov.au/separation/family-mediation-dispute-res"
FCF = "https://www.fcfcoa.gov.au/fl/family-dispute-resolution"

PAGE = dict(
    slug="wollongong-mediation",
    city="Wollongong",
    state="NSW",
    office=False,
    hero_img="hero-parenting-plan-mediation.jpg",
    title="Mediation Wollongong | Illawarra Family Mediators",
    desc="Family mediation for the Illawarra by secure video, with a fixed fee and a free first consultation. Plans built around commutes and shift work.",
    h1="Mediation in <em>Wollongong</em>",
    eyebrow="Wollongong, Shellharbour &amp; the Illawarra · online",
    lede=("For parents and separating couples in the Illawarra who want to sort out children and property without "
          "going through a contested court case. The family fee is fixed, the first consultation is free, and "
          "sessions run by secure video or in person on request."),
    takeaway=("The family court&rsquo;s published list of locations doesn&rsquo;t include a registry in the Illawarra, "
              "so a contested case usually means time away from home. Mediation can happen from your own lounge "
              "room, fits around a commute or a roster, and is the step most parents have to try before filing for "
              "parenting orders anyway."),
    sections=[
        ("court", "No local registry, so the first step matters more", """
<p>The <a href="https://www.fcfcoa.gov.au/court-locations" rel="noopener" target="_blank">Federal Circuit and Family Court of Australia</a>
publishes its list of court locations, and the Illawarra is not on it. The nearest listed New South Wales locations
are in Sydney. Which registry a matter goes to is up to the court, but for most families here it means planning
around travel if a case goes the distance.</p>
<p>Before that, the law expects separated parents to make a genuine effort at family dispute resolution. If mediation
doesn&rsquo;t settle things, an accredited practitioner can issue a section 60I certificate, which you need to file
a parenting application. Read our <a href="/section-60i-certificates/">section 60I guide</a> for the detail.</p>
<p>Exemptions apply in some situations, including family violence or child abuse and urgent matters. If you are
worried about safety, our <a href="/domestic-violence-and-family-law/">family violence and family law</a> page is
the place to start. The Family Relationship Advice Line, 1800 050 321, also gives free information and referrals.</p>"""),

        ("commute", "When one parent works up the highway", """
<p>Many Illawarra families have one parent who spends a large part of the week travelling north for work, by train
on the South Coast line or by car over the escarpment. That shapes everything about a parenting plan. A Wednesday
dinner may be realistic on a work-from-home day and impossible on an office day. A 6pm handover can become 7.30pm
when there is a delay.</p>
<p>Plans that work here tend to:</p>
<ul>
<li>tie weekday time to the days each parent is actually home, not to a fixed calendar;</li>
<li>set a sensible window for handovers, with a fallback when travel runs late;</li>
<li>say who does school drop-off and pick-up on commuting days;</li>
<li>build in a review date, because jobs and hybrid arrangements change.</li>
</ul>
<p>The same thinking applies to shift work, which is common in the region&rsquo;s hospitals, port, steelworks and
university. A plan can follow a roster cycle rather than a seven-day week.</p>"""),

        ("video", "Mediating from home", """
<p>We don&rsquo;t have rooms in the region, so most Illawarra matters are run by secure video. Each person joins from
a private space. The mediator can bring you together, or speak with each of you separately and carry proposals
between you, which is known as shuttle mediation. Our <a href="/shuttle-mediation-guide/">shuttle mediation guide</a>
explains how that works and when it suits.</p>
<p>If one of you would rather meet in person, we can arrange a booked venue on request, or you can come to our Kent St
office in the city if you are already there for work.</p>"""),

        ("services", "What we help with", """
<p>Children are usually the first priority. Our <a href="/parenting-plans-guide/">parenting plans guide</a> explains
what a plan can cover and how it differs from court orders. For couples who also need to divide property, our
<a href="/property-settlement-mediation/">property settlement mediation</a> page covers the home, super, savings and
debts.</p>
<p>Property in the Illawarra often includes a family home that has grown in value, sometimes a coastal holiday place
or investment unit. Getting a valuation both of you accept is often the first job. We recommend independent legal
advice before you sign, and we are glad to work with a family lawyer if you already have one.</p>
<p>We also help with <a href="/workplace-mediation/">workplace disputes</a> and
<a href="/estate-dispute-mediation/">estate and inheritance disagreements</a>.</p>"""),

        ("other-parent", "If the other parent won&rsquo;t engage", """
<p>A common worry is that the other parent simply won&rsquo;t come. Mediation is voluntary, and nobody can be forced
to reach an agreement. What usually happens is that we contact the other person, explain the process in neutral
terms, and give them time to think it over and get their own advice.</p>
<p>If they decline or don&rsquo;t respond, an accredited practitioner can issue a section 60I certificate recording
that, so you aren&rsquo;t left stuck. That is not the outcome anyone hopes for, but it does mean a refusal to talk
can&rsquo;t block a parenting application forever. Most people, once they understand the fee is fixed and they can
join from home, are willing to try at least one session.</p>"""),

        ("costs", "What you will pay", """
<p>Both of you pay the fixed family fee shown in the box below, and the first consultation costs nothing. People on
lower incomes may qualify for our reduced-fee Access Mediation. Outside our fee, budget for your own legal advice
and possibly a valuation. A contested case adds legal fees that are hard to forecast, along with travel and time
off work for every listing. <a href="/costs-of-going-to-court/">Read our court cost comparison</a>.</p>"""),

        ("areas", "Areas we work with", """
<ul>
<li><strong>Northern suburbs:</strong> Thirroul, Austinmer, Bulli, Woonona and Corrimal.</li>
<li><strong>Central:</strong> the city centre, Fairy Meadow, Figtree, Unanderra and Dapto.</li>
<li><strong>Shellharbour and Kiama:</strong> Shellharbour, Albion Park, Warilla, Kiama and Gerringong.</li>
<li><strong>Southern Highlands and Shoalhaven:</strong> Bowral, Mittagong and Nowra, by video.</li>
</ul>"""),
    ],
    faqs=[
        ("Is there a mediator&rsquo;s office in Wollongong?",
         "No. Illawarra sessions run by secure video, or in person at a booked venue on request. If you work in the city, you can also attend our Kent St office in the Sydney CBD."),
        ("Where would a family court case from the Illawarra be heard?",
         "The Federal Circuit and Family Court&rsquo;s published location list does not include an Illawarra registry. The court decides which registry a matter is listed in, so ask your lawyer what to expect."),
        ("Can I join a session from my workplace in the city?",
         "Yes, as long as you have a private room where you won&rsquo;t be overheard. Many commuters book a session on a work-from-home day instead, so they are not rushing for a train afterwards."),
        ("What if my ex refuses to mediate?",
         "Mediation is voluntary. If the other parent declines or doesn&rsquo;t respond, an accredited practitioner can issue a section 60I certificate saying so, which lets you apply for parenting orders."),
        ("Is an agreement reached online legally binding?",
         "It can be. Parenting plans are signed and dated but not enforceable on their own. To make an agreement binding you can apply for consent orders, or use a financial agreement for property, ideally after independent legal advice."),
    ],
    nearby=[("sydney-mediation", "Mediation in Sydney"), ("canberra-mediation", "Mediation in Canberra")],
    guides=[("section-60i-certificates", "Section 60I certificates"),
            ("parenting-plans-guide", "Parenting plans guide"),
            ("shuttle-mediation-guide", "How shuttle mediation works")],
    area_served=["Wollongong", "Illawarra", "Shellharbour", "Kiama", "Dapto", "Thirroul", "Albion Park"],
    sources=[
        ("FCFCoA court locations list contains no Wollongong/Illawarra registry; nearest NSW listings are Sydney", LOC, D),
        ("FDR is compulsory before parenting orders; 60I certificate; exemptions include family violence/child abuse and urgency", FDR, D),
        ("Family Relationship Advice Line is 1800 050 321", "https://www.familyrelationships.gov.au/talk-someone/advice-line", D),
        ("In parenting matters FDR is mandatory before filing unless an exemption is granted", FCF, D),
    ],
)
