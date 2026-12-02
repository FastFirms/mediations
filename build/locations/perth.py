"""Perth hub. Angle: WA has its own state family court, and de facto property runs under WA law.
Facts checked 2026-12-02 against familycourt.wa.gov.au (see sources)."""

D = "2026-12-02"
FCWA = "https://www.familycourt.wa.gov.au"

PAGE = dict(
    slug="perth-mediation",
    city="Perth",
    state="WA",
    office=True,
    hero_img="hero-property-settlement-mediation.jpg",
    title="Mediation Perth | Family, Property & Workplace Mediators",
    desc="WA runs its own family court and its own de facto laws. Fixed-fee family, property and workplace mediation from St Georges Tce or online.",
    h1="Mediation in <em>Perth</em>",
    eyebrow="Perth &amp; Western Australia · St Georges Tce office",
    lede=("For separating couples, parents and workplaces across Western Australia who want to settle things "
          "without a court hearing. Fixed fees, a free first consultation, and sessions at our St Georges Terrace "
          "office or by secure video."),
    takeaway=("Western Australia is the one state with its own family court, and de facto couples here divide "
              "property under WA legislation rather than the federal Act. Mediation works the same way for both, "
              "but the paperwork and time limits differ, so it pays to know which rules apply before you sit down "
              "to negotiate."),
    sections=[
        ("wa-court", "Why family law works differently in WA", """
<p>Everywhere else in Australia, family law disputes go to the Federal Circuit and Family Court. Western Australia
kept its own court. The <a href="https://www.familycourt.wa.gov.au/" rel="noopener" target="_blank">Family Court of Western Australia</a>
is a state court, and its registry sits at 150 Terrace Road, on the corner of Victoria Avenue.</p>
<p>That matters most if you were never married. For married couples, the court applies the <em>Family Law Act 1975</em> (Cth).
For de facto couples, property is divided under the <em>Family Court Act 1997</em> (WA). The court itself says the two
Acts &ldquo;say very similar things&rdquo;, but the gateway tests are not the same, and a mediated agreement has to be
written so it fits the right one.</p>
<p>Superannuation is the exception that trips people up. Even for WA de facto couples, splitting a super interest runs
through Part VIIIC of the federal Act. A good agreement deals with the house, the cars and the super in one document,
using the correct law for each part.</p>"""),

        ("de-facto", "If you were in a de facto relationship", """
<p>Before the court can make property orders after a de facto separation, the person applying has to show the
relationship qualifies. In short, the WA court looks for three things:</p>
<ul>
<li><strong>Residence.</strong> At least one of you lives in Western Australia on the day the application is filed.</li>
<li><strong>Length.</strong> You lived together for at least two years, or for less than two years where there is a child
under 18, or where one partner made substantial contributions and missing out would cause serious injustice.</li>
<li><strong>A WA connection.</strong> You both lived in WA for at least a third of the relationship, or substantial
contributions were made while living here.</li>
</ul>
<p>None of this stops you mediating. It does shape the conversation. If one partner moved to Perth from Queensland
halfway through the relationship, for example, it is worth getting advice on which regime applies before you agree
on numbers. We are happy to pause a session while you check with your lawyer, and many of the people we see come
to us with a solicitor already advising them.</p>"""),

        ("before-court", "What the court expects before you file", """
<p>For parenting orders, the court says you <em>usually</em> have to try family dispute resolution first and file the
certificate you receive with your application. Exemptions exist, including where there has been family violence or
there is urgency. If that applies to you, read our page on
<a href="/domestic-violence-and-family-law/">family violence and family law</a> before anything else.</p>
<p>Property is handled through <a href="https://www.familycourt.wa.gov.au/P/pre_action_procedures.aspx" rel="noopener" target="_blank">pre-action procedures</a>.
The court lists three steps: dispute resolution, setting out your position in writing, and full financial disclosure.
It takes compliance into account when managing a case and deciding costs. Mediation covers the first step and gives
you a structure for the other two, because both of you exchange the same documents before the session.</p>"""),

        ("services", "What we mediate in Perth", """
<p>Most of our Western Australian work is separation: parenting arrangements, property and the two together. Each
has its own page with the detail that matters for WA:</p>
<ul>
<li><a href="/parenting-mediation-perth/">Parenting mediation in Perth</a>: parenting plans, changeover logistics,
schooling and the certificate if you need one.</li>
<li><a href="/property-settlement-mediation-perth/">Property settlement in Perth</a>: the family home, mining and
FIFO income, super, and de facto claims under WA law.</li>
<li><a href="/workplace-mediation-perth/">Workplace mediation in Perth</a>: team conflict, grievances and
return-to-work disputes for WA employers.</li>
</ul>
<p>We also mediate <a href="/estate-dispute-mediation/">estate and inheritance disputes</a> and
<a href="/commercial-mediation/">business disputes</a>, usually by video for parties spread across the state.</p>"""),

        ("fifo", "Rosters, FIFO and long distances", """
<p>Plenty of Perth families have one parent on a fly-in fly-out roster. A parenting plan built around a calendar
week rarely survives that. What tends to work is a plan written around the roster itself: the swing pattern, what
happens when a shift changes at short notice, and how video calls fit on site.</p>
<p>Distance is the other WA reality. The court itself sends judges and magistrates on circuit to Albany, Broome,
Bunbury, Geraldton and Kalgoorlie, which tells you how far families are spread. Mediation does not need a circuit
date. A parent in Kalgoorlie and a parent in Joondalup can each join from home, or one can attend our CBD office
while the other connects by video. Shuttle mediation, where the mediator moves between two private rooms, works
the same way online.</p>"""),

        ("costs", "Costs compared with going to court", """
<p>Our family fee is fixed, so you know the cost before the first session. Court is harder to predict. Legal fees
depend on how far the matter goes, and contested property cases can run for well over a year. The bigger risk for
most couples is that both sets of legal costs come out of the same pool of assets you are trying to divide.</p>
<p>Mediation is not free of other costs. You may still pay your own lawyer for advice, a valuer for the house or an
actuary for a defined-benefit super fund. Those costs exist in court too. The difference is that you control how
many rounds there are. <a href="/costs-of-going-to-court/">See what going to court costs</a> for a fuller comparison.</p>"""),

        ("areas", "Where our Perth clients come from", """
<p>Our office is on St Georges Terrace in the CBD, which suits people working in the city or coming in by train.
In practice we mediate for families right across the metropolitan area and the regions:</p>
<ul>
<li><strong>Northern suburbs:</strong> Joondalup, Wanneroo and Scarborough. Video sessions save the freeway trip.</li>
<li><strong>South and south-west:</strong> Fremantle, Cockburn, Rockingham and Mandurah, where many parents
co-parent across two council areas.</li>
<li><strong>Hills and east:</strong> Midland, Kalamunda and Mundaring, often with acreage or rural property in the pool.</li>
<li><strong>Regional WA:</strong> Bunbury, Busselton, Albany, Geraldton and the Goldfields, almost always by video.</li>
<li><strong>Interstate:</strong> one parent in Perth and the other over east. Time zones are the main thing to plan around.</li>
</ul>"""),
    ],
    faqs=[
        ("Do de facto couples in Perth use the same law as married couples?",
         "Not for property. Married couples divide property under the Family Law Act 1975 (Cth). De facto couples in WA use the Family Court Act 1997 (WA), with its own tests for residence, length of relationship and connection to the state. Superannuation splitting for de facto couples still runs through the federal Act."),
        ("Which court would hear our case if mediation doesn&rsquo;t work?",
         "The Family Court of Western Australia, a state court with its registry at 150 Terrace Road, Perth. It hears parenting and property matters for both married and de facto couples. Judges and magistrates also sit on circuit in regional centres."),
        ("Do we have to mediate before going to court in WA?",
         "For parenting orders you usually need to try family dispute resolution first and file the certificate, unless an exemption applies, such as family violence or urgency. For property, the court&rsquo;s pre-action procedures expect you to attempt dispute resolution and exchange financial disclosure before applying."),
        ("Can we mediate if one of us works FIFO?",
         "Yes. Sessions can be booked around a roster, and either of you can join by secure video from site or from home. Many FIFO parenting plans are written around the swing pattern rather than a fixed weekly schedule."),
        ("How much does family mediation cost in Perth?",
         "Family mediation is a fixed fee of $1,500 + GST per person, or $3,000 + GST in total, and the first consultation is free. Reduced-fee Access Mediation starts from $495 + GST per person for eligible participants."),
    ],
    nearby=[("adelaide-mediation", "Mediation in Adelaide"), ("darwin-mediation", "Mediation in Darwin")],
    guides=[("de-facto-mediation", "De facto separation and mediation"),
            ("section-60i-certificates", "Section 60I certificates"),
            ("costs-of-going-to-court", "The cost of going to court")],
    area_served=["Perth", "Western Australia", "Joondalup", "Fremantle", "Rockingham", "Mandurah", "Bunbury"],
    sources=[
        ("Family Court of WA registry is at 150 Terrace Road (cnr Victoria Ave), Perth WA 6000", f"{FCWA}/L/location.aspx", D),
        ("Married couples: Family Law Act 1975 (Cth); de facto couples: Family Court Act 1997 (WA); the Acts 'say very similar things'", f"{FCWA}/D/dividing_property.aspx", D),
        ("WA de facto super splitting runs under Part VIIIC of the Family Law Act 1975 (Cth)", f"{FCWA}/S/superannuation_splitting.aspx", D),
        ("WA de facto property orders need residence on filing day, 2 years (or child/serious injustice), and a WA connection (1/3 of relationship or substantial contributions)", f"{FCWA}/D/defacto_relationships.aspx", D),
        ("Parenting orders: usually must try FDR first and file the certificate", f"{FCWA}/F/family_dispute_resolution.aspx", D),
        ("Property pre-action procedures: dispute resolution, setting out position, disclosure; compliance considered for case management and costs", f"{FCWA}/P/pre_action_procedures.aspx", D),
        ("2026 country circuits: Albany, Broome, Bunbury, Geraldton, Kalgoorlie", f"{FCWA}/C/country_circuit_locations.aspx", D),
    ],
)
