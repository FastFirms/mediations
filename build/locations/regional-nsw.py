"""Regional NSW hub (absorbs coffs-harbour-mediation). No office. Angle: regional registries at
Coffs Harbour, Port Macquarie, Lismore, Dubbo and Albury; distance, farm property, cross-border.
Facts checked 2026-12-02 (see sources)."""

D = "2026-12-02"
LOC = "https://www.fcfcoa.gov.au/court-locations"
FDR = "https://www.familyrelationships.gov.au/separation/family-mediation-dispute-res"
FCF = "https://www.fcfcoa.gov.au/fl/family-dispute-resolution"

PAGE = dict(
    slug="regional-nsw-mediation",
    city="Regional NSW",
    state="NSW",
    office=False,
    hero_img="hero-property-settlement-mediation.jpg",
    title="Regional NSW Mediation | Family & Farm Property Mediators",
    desc="Fixed-fee family mediation by video for Coffs Harbour, Port Macquarie, Lismore, Dubbo, Albury and the rest of country NSW. Free first consultation.",
    h1="Mediation in <em>Regional NSW</em>",
    eyebrow="Mid-North Coast, Northern Rivers, Central West &amp; Riverina · online",
    lede=("For separating couples and parents in country New South Wales who want to agree on children and property "
          "without long trips to court. The family fee is fixed, the first consultation is free, and sessions run by "
          "secure video or at a booked venue on request."),
    takeaway=("Several regional centres have their own family law registry, including Coffs Harbour, Port Macquarie, "
              "Lismore, Dubbo and Albury. Even so, many country families live hours from the nearest one. Mediation "
              "by video removes the drive, works around farm and seasonal work, and is the step most parents need to "
              "try before applying for parenting orders."),
    sections=[
        ("registries", "Regional registries and the step before them", """
<p>The <a href="https://www.fcfcoa.gov.au/court-locations" rel="noopener" target="_blank">Federal Circuit and Family Court of Australia</a>
lists registries in a number of country centres, among them Albury, Armidale, Broken Hill, Coffs Harbour, Dubbo,
Lismore, Orange, Port Macquarie, Tamworth and Wagga Wagga. The court decides where a matter is listed, so living near
one is no guarantee that is where a case will be heard.</p>
<p>Before any parenting application, separated parents are generally expected to make a genuine effort at family
dispute resolution. If agreement isn&rsquo;t reached, an accredited practitioner can issue a section 60I certificate
for the court. Our <a href="/section-60i-certificates/">section 60I guide</a> explains how that works.</p>
<p>The exemptions are worth knowing. They include family violence or child abuse, urgency, and situations where a
person can&rsquo;t participate effectively, which the government&rsquo;s own guidance says can include
geographical location. If safety is a concern, start with our
<a href="/domestic-violence-and-family-law/">family violence and family law</a> page. The free Family Relationship
Advice Line is 1800 050 321.</p>"""),

        ("coffs", "Coffs Harbour and the Mid-North Coast", """
<p>Coffs Harbour has its own registry of the federal family court, and it serves a long stretch of coast. Families
here are often spread between the city, Woolgoolga and the northern beaches villages, Sawtell, Bellingen and the
Nambucca Valley, with some heading north to Grafton and the Clarence.</p>
<p>A common pattern on this coast is one parent who has moved back towards family support after separating, leaving
the children&rsquo;s time split across an hour or more of highway. Parenting plans that work here usually spell out
where handovers happen, who drives, and how school holidays are shared when the day-to-day split can&rsquo;t be even.
Our <a href="/parenting-plans-guide/">parenting plans guide</a> covers what a plan can include.</p>"""),

        ("port", "Port Macquarie and the Hastings", """
<p>Port Macquarie also has a registry listed by the court. Its catchment takes in Wauchope, Laurieton and the Camden
Haven, and families often reach south to Taree and Forster. Many separating couples here are a little older, with
grown or teenage children, a paid-off or nearly paid-off home, and a lot of value tied up in superannuation. A
mediated property agreement can deal with the home and the super split in the same document, and each of you should
get independent legal advice before signing.</p>"""),

        ("lismore", "Lismore and the Northern Rivers", """
<p>Lismore is another listed registry, serving the Northern Rivers from Ballina and Byron to Casino and Kyogle.
Families in this region have lived through floods that displaced homes and schools, and a separation layered on top
of that can make property harder to value and arrangements harder to settle. Mediation lets you deal with what is
known now, put a review date on what isn&rsquo;t, and keep the children&rsquo;s routine as steady as possible while
housing is sorted out.</p>"""),

        ("dubbo", "Dubbo and the Central West", """
<p>The court lists a registry at Dubbo, and one at Orange. Families in the Central West often deal with large
distances between homes and schools, and with farm property. Dividing a farm raises questions a suburban settlement
doesn&rsquo;t: whether the land can be split or must be kept whole, how to value plant and livestock, how to treat
land that came from one partner&rsquo;s family, and how a buyout can be funded across seasons. Mediation gives you
time to work through those in stages, with your accountant and lawyer involved where needed. Our
<a href="/property-settlement-mediation/">property settlement mediation</a> page sets out the process.</p>"""),

        ("albury", "Albury and the Murray", """
<p>Albury has a registry listed by the court too, and it sits on the border with Victoria. Plenty of local families
have one parent on each side of the Murray, with children at school in one state and sport in the other. Family law
for married and de facto couples is federal in both states, but a cross-border plan still needs to deal with the
practical details: school terms, public holidays, travel and which side handovers happen on.</p>"""),

        ("video", "How country mediation works", """
<p>We don&rsquo;t have an office in the regions, so almost every country matter is run by secure video. Each person
joins from a private space, and the mediator can bring you together or move between you in separate virtual rooms.
That separate format, called shuttle mediation, is explained in our
<a href="/shuttle-mediation-guide/">shuttle mediation guide</a>. Agreements reached online are made binding in the
same way as any other, through consent orders or a financial agreement. If you would rather meet in person, we can
book a venue on request.</p>"""),

        ("costs", "Costs", """
<p>The family fee is fixed, as shown below, and the first consultation is free. For country families the bigger
saving is often time: no days off to travel, no overnight stays. You may still pay for your own legal advice or a
valuation, which matters more when a farm or business is involved. See
<a href="/costs-of-going-to-court/">the cost of going to court</a> for a broader comparison.</p>"""),

        ("areas", "Where we work", """
<ul>
<li><strong>Mid-North Coast:</strong> Coffs Harbour, Woolgoolga, Grafton, Bellingen, Nambucca Heads, Kempsey,
Port Macquarie, Taree and Forster.</li>
<li><strong>Northern Rivers:</strong> Lismore, Ballina, Byron Bay, Casino and Kyogle.</li>
<li><strong>Central West and Orana:</strong> Dubbo, Orange, Bathurst, Parkes and Mudgee.</li>
<li><strong>Riverina and Murray:</strong> Albury, Wagga Wagga, Griffith and Deniliquin.</li>
<li><strong>New England:</strong> Tamworth and Armidale.</li>
</ul>
<p>For the Hunter, see <a href="/newcastle-mediation/">mediation in Newcastle</a>.</p>"""),
    ],
    faqs=[
        ("Do you have offices in regional NSW?",
         "No. We mediate for country families by secure video, or in person at a booked venue on request. Our staffed offices are in Sydney, Melbourne, Brisbane and Perth."),
        ("Is there a family court registry in Coffs Harbour?",
         "Yes. The Federal Circuit and Family Court of Australia lists a registry in Coffs Harbour, as well as in Port Macquarie, Lismore, Dubbo, Albury and other regional centres. The court decides where a matter is listed."),
        ("Does living a long way away excuse us from family dispute resolution?",
         "Not automatically. Government guidance lists inability to participate effectively, including because of geographical location, among the exemptions, but video mediation means distance is rarely a barrier. Get legal advice if you think an exemption applies."),
        ("Can mediation deal with a farm?",
         "Yes. Farm property can be valued and divided by agreement, including staged buyouts. Bring your accountant and lawyer into the process where needed, and get independent advice before signing."),
        ("We live on opposite sides of the Murray. Can we still mediate?",
         "Yes. Both of you can join by video from your own homes, and the plan can deal with school terms, holidays and handovers across the border."),
        ("How much does mediation cost?",
         "Family mediation is a fixed $1,500 + GST per person, or $3,000 + GST in total, with a free first consultation. Access Mediation starts from $495 + GST per person for eligible people."),
    ],
    nearby=[("newcastle-mediation", "Mediation in Newcastle"), ("canberra-mediation", "Mediation in Canberra")],
    guides=[("section-60i-certificates", "Section 60I certificates"),
            ("parenting-plans-guide", "Parenting plans guide"),
            ("shuttle-mediation-guide", "How shuttle mediation works")],
    area_served=["New South Wales", "Coffs Harbour", "Port Macquarie", "Lismore", "Dubbo", "Albury", "Grafton",
                 "Woolgoolga", "Orange", "Wagga Wagga", "Tamworth"],
    sources=[
        ("FCFCoA lists registries at Albury, Armidale, Broken Hill, Coffs Harbour, Dubbo, Lismore, Orange, Port Macquarie, Tamworth and Wagga Wagga", LOC, D),
        ("FDR compulsory before parenting orders; exemptions include family violence/child abuse, urgency, inability to participate effectively (e.g. geographical location)", FDR, D),
        ("Family Relationship Advice Line is 1800 050 321", "https://www.familyrelationships.gov.au/talk-someone/advice-line", D),
        ("In parenting matters FDR is mandatory before filing unless an exemption is granted", FCF, D),
    ],
)
