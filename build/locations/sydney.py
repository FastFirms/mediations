"""Sydney hub. Angle: CBD office, Lionel Bowen Building registry, Greater Sydney geography.
Facts checked 2026-12-02 (see sources)."""

D = "2026-12-02"
LOC = "https://www.fcfcoa.gov.au/court-locations"
FDR = "https://www.familyrelationships.gov.au/separation/family-mediation-dispute-res"

PAGE = dict(
    slug="sydney-mediation",
    city="Sydney",
    state="NSW",
    office=True,
    hero_img="hero-mediation-session.jpg",
    title="Mediation Sydney | Family, Workplace & Commercial Mediators",
    desc="Fixed-fee family, workplace and commercial mediation at our Kent St office in the CBD or by secure video, for people anywhere across Greater Sydney.",
    h1="Mediation in <em>Sydney</em>",
    eyebrow="Greater Sydney · Kent St office, CBD",
    lede=("For separating couples, parents, employers and business owners across Greater Sydney who would rather "
          "agree than litigate. Family mediation is a fixed fee, the first consultation is free, and you can meet "
          "at our Kent St office or join by secure video."),
    takeaway=("Sydney is home to the busiest family law registry in New South Wales, in the Lionel Bowen Building, "
              "and a second registry at Parramatta. Mediation sits in front of both. Parents usually have to try it "
              "before filing for parenting orders, and an agreement reached at the table can be made binding "
              "without anyone appearing before a judge."),
    sections=[
        ("cbd", "Meeting at our Kent St office", """
<p>Our office is on Kent St, at the western edge of the CBD, a short walk from Wynyard and Town Hall stations.
For many people that makes an in-person session easy to fit around a working day: you can attend in the morning
and be back at your desk by the afternoon, or book a full day if property and parenting are both on the table.</p>
<p>Being in a room together is not right for everyone. We often run sessions with each person in a separate room
and the mediator moving between them, which is called shuttle mediation. One person can also attend the office
while the other joins by video. You choose the format at the intake stage, and the mediator checks it still works
for both of you before the joint session begins.</p>
<p>If you live further out, or you simply don&rsquo;t want to take a day off and travel into town, the same
mediator can run the whole matter online. The process, the paperwork and the fee are the same.</p>"""),

        ("court", "The Lionel Bowen Building and where a case would go", """
<p>If mediation does not resolve things, family law matters in this city are filed with the
<a href="https://www.fcfcoa.gov.au/court-locations" rel="noopener" target="_blank">Federal Circuit and Family Court of Australia</a>.
The court lists its main city family law location as the Lionel Bowen Building. It also has a separate registry in
Parramatta, and two other city sites that deal with general federal law and migration rather than family matters.</p>
<p>Where your case would actually be heard is decided by the court, not by where you live, so it is worth asking your
lawyer if it matters to you. For most people the more useful point is this: for parenting orders, the law expects
you to make a genuine attempt at family dispute resolution before you file. An accredited practitioner then issues
a section 60I certificate, which goes with your application. Our
<a href="/section-60i-certificates/">guide to section 60I certificates</a> explains when one is issued and what it
says.</p>
<p>There are exemptions, including where there has been family violence or child abuse, where the matter is urgent,
or where you are only formalising an agreement you have already reached. If safety is a concern, please read our page on
<a href="/domestic-violence-and-family-law/">family violence and family law</a> before booking anything.</p>"""),

        ("services", "What we mediate", """
<p>Most of our work here is separation, but a fair share is workplace and commercial. The city has its own pages
for the three most common family and employment matters:</p>
<ul>
<li><a href="/parenting-mediation-sydney/">Parenting mediation</a>: parenting plans, school holidays, changeovers
across the suburbs, and the certificate if you need one.</li>
<li><a href="/property-settlement-mediation-sydney/">Property settlement mediation</a>: the family home, apartments
bought off the plan, investment properties, super and business interests.</li>
<li><a href="/workplace-mediation-sydney/">Workplace mediation</a>: team conflict, grievances, return-to-work
disputes and exits, for employers from small practices to large head offices.</li>
</ul>
<p>We also mediate <a href="/commercial-mediation/">commercial and business disputes</a>, such as disagreements
between partners or directors, and <a href="/estate-dispute-mediation/">estate and inheritance disputes</a> between
family members. If you are not sure which fits, the free first consultation is the place to start.</p>"""),

        ("greater-sydney", "One city, very different trips", """
<p>Greater Sydney is spread out. A parent in Cronulla and a parent in Castle Hill can easily spend more time in the car
on a changeover than they do with the children at the handover point. Plans that look tidy on paper often fail on
logistics: the drive, the tolls, the train line that doesn&rsquo;t connect, the sports club on the far side of the
harbour.</p>
<p>Good parenting agreements deal with this directly. Who drives, where the handover happens, what happens on a
weeknight versus a weekend, and how the arrangement changes when one parent moves. In mediation you can test those
details against a real map and a real school timetable instead of an ideal week.</p>
<p>Property raises its own local questions. Many couples here own a unit or a house with a large mortgage and limited
equity, or an investment property in another state. Valuations matter, and so does timing if one of you wants to
keep the home and refinance. We encourage both of you to get independent legal advice before you sign anything, and
many people come to us with a family lawyer already on board. Family lawyers and mediators often work side by side on
the same matter.</p>"""),

        ("west", "If you live in Western Sydney", """
<p>We have a separate page for people in Parramatta, Blacktown, Penrith, Liverpool and the Hills, because the trip
and the court registry are different out west. See <a href="/parramatta-mediation/">mediation in Parramatta and
Western Sydney</a>. Sessions for those families still run from Kent St or by video.</p>"""),

        ("costs", "What it costs compared with court", """
<p>The family mediation fee is fixed, so you know the price before the first session. It covers intake, preparation
and the mediation itself. Court costs are harder to predict, because they depend on how far a matter goes and how
long it takes to reach a hearing.</p>
<p>You may still have other costs, such as your own lawyer&rsquo;s advice, a property valuation, or an accountant if a
business is involved. Those costs arise in court too. The difference in mediation is that you decide how many
sessions you need. For a broader comparison, see <a href="/costs-of-going-to-court/">what going to court costs</a>.</p>"""),

        ("areas", "Where our clients come from", """
<p>People come to us from every part of the metropolitan area:</p>
<ul>
<li><strong>City and inner suburbs:</strong> the CBD, Pyrmont, Surry Hills, Newtown and the inner west, often in person.</li>
<li><strong>Eastern suburbs:</strong> Bondi, Randwick, Coogee and Maroubra.</li>
<li><strong>North Shore and Northern Beaches:</strong> Chatswood, North Sydney, Hornsby, Manly and Dee Why.</li>
<li><strong>South:</strong> the St George area, Sutherland Shire and Cronulla.</li>
<li><strong>West and south-west:</strong> see our <a href="/parramatta-mediation/">Parramatta page</a> for Western Sydney.</li>
<li><strong>Further afield:</strong> the Central Coast and Blue Mountains, usually by video.</li>
</ul>"""),
    ],
    faqs=[
        ("Where is your Sydney office?",
         "On Kent St in the CBD, within walking distance of Wynyard and Town Hall stations. You can meet the mediator there, attend in separate rooms, or join by secure video."),
        ("Which court would hear our family law case if mediation doesn&rsquo;t work?",
         "The Federal Circuit and Family Court of Australia. Its main city family law location is the Lionel Bowen Building, and it also has a registry at Parramatta. The court decides where a matter is listed."),
        ("Do we have to try mediation before going to court?",
         "For parenting orders, yes in most cases. You need to make a genuine effort at family dispute resolution and file a section 60I certificate, unless an exemption applies, such as family violence, child abuse or urgency."),
        ("Can one of us attend in person and the other online?",
         "Yes. Mixed sessions are common. One person can come to the office while the other joins by video, and the mediator can work with each of you separately if that is safer or more comfortable."),
        ("How much does family mediation cost?",
         "Family mediation is a fixed fee of $1,500 + GST per person, or $3,000 + GST in total, and the first consultation is free. Reduced-fee Access Mediation starts from $495 + GST per person for eligible people."),
    ],
    nearby=[("parramatta-mediation", "Mediation in Parramatta"), ("newcastle-mediation", "Mediation in Newcastle")],
    guides=[("section-60i-certificates", "Section 60I certificates"),
            ("shuttle-mediation-guide", "How shuttle mediation works"),
            ("costs-of-going-to-court", "The cost of going to court")],
    area_served=["Sydney", "New South Wales", "North Sydney", "Chatswood", "Bondi", "Sutherland Shire", "Northern Beaches"],
    sources=[
        ("FCFCoA city family law location is the Lionel Bowen Building; Parramatta is a separate registry; Queens Square and Terrace Tower are general federal law/migration only", LOC, D),
        ("FDR is compulsory before applying for parenting orders; exemptions include consent orders, family violence or child abuse, urgency", FDR, D),
        ("An accredited FDR practitioner can issue a section 60I certificate to allow an application to court", FDR, D),
        ("In parenting matters FDR is mandatory before filing unless an exemption is granted (s 60I(9))", "https://www.fcfcoa.gov.au/fl/family-dispute-resolution", D),
    ],
)
