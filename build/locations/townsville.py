"""Townsville hub. Angle: Defence families (Lavarack Barracks, RAAF Base Townsville), postings and
deployments in parenting plans. Factual only; no claim of Defence accreditation.
Facts checked 2026-12-02 (see sources)."""

D = "2026-12-02"
FCFCOA = "https://www.fcfcoa.gov.au/court-locations"
FRAL = "https://www.familyrelationships.gov.au/separation/family-mediation-dispute-res"
DEF = "https://www.defence.gov.au/about/locations-property/base-induction"

PAGE = dict(
    slug="townsville-mediation",
    city="Townsville",
    state="QLD",
    office=False,
    hero_img="hero-family-law-mediation.jpg",
    title="Townsville Mediation | Parenting Plans & Property Mediators",
    desc="Fixed-fee family mediation for North Queensland, including Defence families planning around postings, exercises and deployments. Online or in person.",
    h1="Mediation in <em>Townsville</em>",
    eyebrow="North Queensland · Defence and civilian families",
    lede=("For separating parents and couples across North Queensland, including Army and Air Force families. "
          "A fixed fee, a free first consultation, and sessions by secure video or at a venue booked for you."),
    takeaway=("A large share of the city&rsquo;s families have a link to Lavarack Barracks or RAAF Base Townsville. "
              "That brings postings, field time and deployments that an ordinary weekly parenting plan doesn&rsquo;t "
              "cover. Mediation lets you write those events into the plan now, so you aren&rsquo;t renegotiating "
              "every time orders arrive."),
    sections=[
        ("defence", "Separating in a Defence family", """
<p>Lavarack Barracks is, in Defence&rsquo;s own words, one of the major military establishments in Northern Australia.
It is home to the 3rd Brigade and elements of the 1st Division, the 11th Brigade and the 17th Sustainment Brigade.
RAAF Base Townsville hosts squadrons and schools in areas such as contingency response, expeditionary health and
security. Between them, a lot of local children have a parent in uniform.</p>
<p>Service life raises questions most parenting plans never ask:</p>
<ul>
<li><strong>Field exercises and courses.</strong> Weeks away at short notice. A plan can say whether missed time is
made up, and how.</li>
<li><strong>Deployments.</strong> Months away. Who has the children, how contact works by phone or video, and what
the routine looks like on return.</li>
<li><strong>Postings.</strong> A posting interstate can change everything. Many plans include a process: notice
given, a meeting or mediation within a set time, and an interim arrangement until a new plan is agreed.</li>
<li><strong>The other parent&rsquo;s job.</strong> If both parents serve, the plan needs a fallback for when both
are away.</li>
</ul>
<p>We are not a Defence service and don&rsquo;t hold any special Defence accreditation. What we can do is give you
time and structure to work through these questions with a neutral mediator. Defence superannuation and housing can
also matter in a property settlement, and we suggest each of you gets legal advice on those before you sign.</p>"""),


        ("property", "Property issues that come up for service families", """
<p>A Defence property settlement covers the same ground as any other: the home, cars, savings, debts and super. A
few things tend to need extra care.</p>
<ul>
<li><strong>Military superannuation.</strong> Defence schemes are often defined-benefit funds, which are valued
differently from an ordinary account balance. A proper valuation is worth getting before you negotiate a split.</li>
<li><strong>Housing.</strong> If the family lives in Defence-provided housing or receives rent assistance, separation
can change who is entitled to what, and when. Check the timing before agreeing who moves out.</li>
<li><strong>Allowances.</strong> Deployment and field allowances can make income look higher in one year than the
next. Bring several years of pay records so the picture is fair.</li>
<li><strong>Future postings.</strong> If one of you expects to leave the city, think about whether keeping the house
makes sense, and how a later sale would work.</li>
</ul>
<p>The mediator won&rsquo;t give legal advice on these points, but can make sure they are on the table, and can pause
the session while you check details with your lawyer or the relevant Defence support area.</p>"""),

        ("steps", "How a session runs", """
<p>Every matter starts with a free consultation. Each of you then has a confidential intake call, where we talk about
safety, what you want to resolve and what documents will help. Property matters need financial disclosure from both
sides before the joint session. The mediation itself is usually a single day or two half days, online or in a booked
room. If you reach agreement, the terms are written up the same day, ready for your lawyers to turn into a parenting
plan, consent orders or a financial agreement.</p>"""),

        ("court", "The family court in Townsville", """
<p>Townsville is listed among the Queensland court locations of the
<a href="https://www.fcfcoa.gov.au/court-locations" rel="noopener" target="_blank">Federal Circuit and Family Court
of Australia</a>, so a contested matter would most likely be heard locally.</p>
<p>For parenting orders, the court generally expects you to have tried family dispute resolution first and to file
the practitioner&rsquo;s certificate. Exemptions include family violence or child abuse, urgency, and a person being
unable to take part effectively. If safety is a concern, read our page on
<a href="/domestic-violence-and-family-law/">family violence and family law</a> and let us know at intake. We screen
every matter and use separate rooms, or decline to mediate, where that is the safer path.</p>"""),

        ("away", "Mediating while one parent is away", """
<p>National guidance says family dispute resolution doesn&rsquo;t have to happen face to face; it can be done by
phone or video. That suits families where one parent is on course in another state, on exercise, or has already
been posted elsewhere. We can split a session into shorter blocks around duty hours, and if direct contact is
difficult we run <a href="/shuttle-mediation/">shuttle mediation</a> online, with the mediator moving between two
private rooms.</p>
<p>If a deployment date is fixed, tell us early. It is far easier to agree a plan before someone leaves than to
negotiate across time zones.</p>"""),

        ("services", "What we mediate in North Queensland", """
<ul>
<li><a href="/parenting-plan-mediation/">Parenting plans</a> that cover postings, exercises and deployments.</li>
<li><a href="/property-settlement-mediation/">Property settlements</a>, including the home, vehicles and
superannuation.</li>
<li><a href="/co-parenting-mediation/">Co-parenting disputes</a> after a plan stops working.</li>
<li><a href="/workplace-mediation/">Workplace mediation</a> for local employers and teams.</li>
</ul>"""),

        ("costs", "Costs and what is included", """
<p>Our family fee is a set amount agreed upfront. It covers intake for both of you and the mediation itself, and it
stays the same if one parent joins from a base in another state. If you would like a physical room, we quote the
hire before booking.</p>
<p>You may also choose to pay for your own legal advice, and some property matters need valuations or a
superannuation valuation. Those costs exist in court too. See <a href="/costs-of-going-to-court/">what going to
court costs</a> for a comparison.</p>"""),

        ("areas", "Where our North Queensland clients live", """
<ul>
<li><strong>Around the bases:</strong> Kirwan, Condon, Douglas, Annandale, Idalia, Garbutt and the city.</li>
<li><strong>Northern beaches and the coast:</strong> Bushland Beach, Deeragun, Magnetic Island and Ingham.</li>
<li><strong>South and the Burdekin:</strong> Ayr, Home Hill and Bowen.</li>
<li><strong>Inland:</strong> Charters Towers and further west, usually by video.</li>
<li><strong>Interstate:</strong> a parent posted to another base, joining online.</li>
</ul>
<p>See also our <a href="/cairns-mediation/">Cairns</a> and
<a href="/regional-queensland-mediation/">regional Queensland</a> pages.</p>"""),
    ],
    faqs=[
        ("Can a parenting plan cover deployments and postings?",
         "Yes. A plan can set out what happens during field time, a deployment and a posting, including contact while away and a process for agreeing new arrangements if one parent moves. Plans are not legally enforceable on their own; you can ask the court to make consent orders if you want that."),
        ("Can we mediate if one parent has already been posted elsewhere?",
         "Yes. Family dispute resolution can be done by phone or video, and we schedule sessions around duty hours and time zones."),
        ("Is there a family court in Townsville?",
         "Yes. Townsville is listed among the Queensland court locations of the Federal Circuit and Family Court of Australia."),
        ("Do you have special Defence accreditation?",
         "No. Our mediators are accredited under the national mediator standards, and family matters are handled by registered family dispute resolution practitioners. We are familiar with the practical issues Defence families raise, but we are not a Defence service."),
        ("How much does family mediation cost?",
         "Family mediation is a fixed fee of $1,500 + GST per person, or $3,000 + GST in total, with a free first consultation. Reduced-fee Access Mediation starts from $495 + GST per person for eligible participants."),
    ],
    nearby=[("cairns-mediation", "Mediation in Cairns"), ("regional-queensland-mediation", "Mediation across regional Queensland")],
    guides=[("parenting-plans-guide", "A guide to parenting plans"),
            ("section-60i-certificates", "Section 60I certificates"),
            ("online-mediation-australia", "How online mediation works")],
    area_served=["Townsville", "North Queensland", "Kirwan", "Magnetic Island", "Ayr", "Ingham", "Charters Towers"],
    sources=[
        ("Lavarack Barracks: home to 3rd Brigade and elements of 1st Division, 11th Brigade, 17th Sustainment Brigade; one of the major military establishments in Northern Australia", f"{DEF}/lavarack-barracks", D),
        ("RAAF Base Townsville: squadrons and schools in contingency response, expeditionary health, security and combat survival", f"{DEF}/raaf-townsville", D),
        ("FCFCOA court locations include Townsville", FCFCOA, D),
        ("FDR can be by phone or video; exemptions include family violence/child abuse, urgency, inability to participate", FRAL, D),
    ],
)
