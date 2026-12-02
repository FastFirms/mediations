"""Bendigo hub. Angle: central Victoria, a local court location but long distances across the region,
farms and family businesses in property pools, and video as the default.
Facts checked 2026-12-02 against fcfcoa.gov.au, vic.gov.au (DSCV) and legalaid.vic.gov.au."""

D = "2026-12-02"

PAGE = dict(
    slug="bendigo-mediation",
    city="Bendigo",
    state="VIC",
    office=False,
    hero_img="hero-mediation-session.jpg",
    title="Bendigo Mediation | Separation & Property Mediators Online",
    desc="Central Victorian families can mediate parenting, farms and property by video for a fixed fee, without long drives to court or the city.",
    h1="Mediation in <em>Bendigo</em>",
    eyebrow="Bendigo &amp; central Victoria · Online mediation",
    lede=("For separating couples and parents across central Victoria who would rather reach their own agreement than wait "
          "for a court. Fixed fees, a free first consultation, and sessions by secure video from wherever you are."),
    takeaway=("The family court sits in Bendigo, but central Victoria is a big region and many families live an hour or more "
              "from it. Video mediation means neither parent has to drive in, and it suits property pools that include "
              "farmland, sheds, machinery or a family business that needs careful valuation."),
    sections=[
        ("local-court", "Family law courts in central Victoria", """
<p>Bendigo appears on the Federal Circuit and Family Court of Australia&rsquo;s list of
<a href="https://www.fcfcoa.gov.au/court-locations" rel="noopener" target="_blank">court locations</a>, alongside other
regional Victorian centres such as Ballarat, Shepparton and Mildura. If your case ever needed a judge, it would not
necessarily mean travelling to the city.</p>
<p>Before a court will hear a parenting application, parents usually need a certificate showing they tried family
dispute resolution. Exemptions apply where there is family violence, child abuse or urgency. Safety comes first: if
you are worried about it, read our page on <a href="/domestic-violence-and-family-law/">family violence and family law</a>,
and know that we screen every matter and will tell you honestly if mediation isn&rsquo;t appropriate.</p>
<p>For property, there is no certificate, but the court expects both people to have exchanged financial information
and made a genuine attempt to settle. That is exactly what a mediation is designed to produce.</p>"""),

        ("distance", "Distance, farms and family businesses", """
<p>Central Victoria covers a lot of ground. A parent in Echuca, Castlemaine, Kyneton or out past Inglewood can easily face
a long round trip for a single meeting. Asking both people to take a day off and drive in tends to delay the first
session by weeks. A video link removes that, and the mediator can split a long day into two shorter sessions if that
works better around harvest, lambing or school hours.</p>
<p>Property pools in the region are often less straightforward than a house and two cars. Common issues include:</p>
<ul>
<li><strong>Farmland and water rights</strong>, where one partner wants to keep working the land and needs time to
refinance or pay out the other.</li>
<li><strong>Family businesses and trusts</strong>, where a partner&rsquo;s parents may also have an interest.</li>
<li><strong>Plant and equipment</strong>, which needs a sensible valuation before anyone can talk about percentages.</li>
</ul>
<p>We ask for disclosure and any valuations before the session so the time is spent negotiating rather than arguing
about what things are worth. Your own lawyer and accountant can join by video if you want them there.</p>"""),

        ("services", "What we mediate for central Victorian families", """
<p>Our regional work is mostly separation. The detail for each service lives on its own page:</p>
<ul>
<li><a href="/parenting-plans-guide/">Parenting plans</a>: school, sport and holiday arrangements, plus
travel when one parent has moved away.</li>
<li><a href="/property-settlement-mediation-guide/">Property settlement mediation</a>: land, super, businesses and debts.</li>
<li><a href="/de-facto-mediation/">De facto separations</a>, which follow the same federal rules as marriages in
Victoria.</li>
<li><a href="/estate-dispute-mediation/">Estate and inheritance disputes</a>, which often involve farms passed between
generations.</li>
</ul>"""),

        ("preparing", "Getting ready for a video session", """
<p>Rural internet can be patchy, so we test the connection with each person before the day. If video drops out, the
session can continue by phone while the link is restored, and nothing agreed is lost.</p>
<p>A few things make the day run more smoothly:</p>
<ul>
<li><strong>A private room.</strong> Children, new partners and extended family should be out of earshot. If that is hard
at home, a lawyer&rsquo;s office or a booked room at a library can work.</li>
<li><strong>Documents to hand.</strong> Recent super statements, loan balances, a farm or business valuation, and any
draft proposal your lawyer has prepared.</li>
<li><strong>Time set aside.</strong> A family mediation can take most of a day. If that clashes with stock, crops or
shift work, tell us and we will split it.</li>
</ul>
<p>At the end, the mediator writes up what has been agreed. A parenting plan can be signed straight away; property terms
usually go to each person&rsquo;s lawyer to be drafted as consent orders or a financial agreement.</p>"""),

        ("costs", "Fees and free options", """
<p>We charge a fixed family fee, so there is no hourly meter running while you negotiate. You may still pay for your own
legal advice, a valuer or an accountant, but those costs arise whichever path you take.</p>
<p>If money is tight, check whether you qualify for the
<a href="https://www.legalaid.vic.gov.au/fdrs" rel="noopener" target="_blank">Victoria Legal Aid Family Dispute Resolution Service</a>.
At least one person needs a lawyer and a grant of legal assistance. The free
<a href="https://www.vic.gov.au/dispute-settlement-centre-victoria" rel="noopener" target="_blank">Dispute Settlement Centre of Victoria</a>
helps with neighbour and inter-family disputes, but it says it may be unsuitable for parenting arrangements or matters
already before the family courts.</p>"""),

        ("areas", "Towns we work with across the region", """
<p>We don&rsquo;t have a local office. Sessions run by secure video, or in person at our Collins Street office in the
city for those who would rather meet face to face. People we work with come from:</p>
<ul>
<li><strong>Greater Bendigo:</strong> Kangaroo Flat, Strathfieldsaye, Epsom, Eaglehawk and Golden Square.</li>
<li><strong>The goldfields:</strong> Castlemaine, Maryborough and Maldon.</li>
<li><strong>Macedon Ranges:</strong> Kyneton, Woodend and Gisborne.</li>
<li><strong>The north:</strong> Echuca, Rochester, Kerang and Swan Hill.</li>
</ul>
<p>When one parent has moved to <a href="/melbourne-mediation/">Melbourne</a> or <a href="/geelong-mediation/">Geelong</a>,
we can run the session with each of you joining from your own home.</p>"""),
    ],
    faqs=[
        ("Is Bendigo a family court location?",
         "Yes. The Federal Circuit and Family Court of Australia lists Bendigo among its court locations. You can mediate without ever filing, and most separating couples do."),
        ("Do I need to travel for mediation?",
         "No. Sessions run by secure video, so you can join from home in Echuca, Kyneton or anywhere else. If you prefer to meet in person, our nearest office is on Collins Street in the city."),
        ("Can mediation deal with a farm or family business?",
         "Yes. We ask for valuations and financial disclosure beforehand, and your lawyer or accountant can join by video. Agreements can include time to refinance or staged payments so a working farm is not forced into a sale."),
        ("What if there has been family violence?",
         "You may be exempt from the requirement to attempt family dispute resolution. We screen every matter before any joint session, and we offer shuttle mediation with separate rooms. If mediation isn&rsquo;t safe, we will say so and point you to other help."),
        ("How much does it cost?",
         "Family mediation is a fixed fee of $1,500 + GST per person, or $3,000 + GST in total, and the first consultation is free. Reduced-fee Access Mediation starts from $495 + GST per person for eligible participants."),
    ],
    nearby=[("melbourne-mediation", "Mediation in Melbourne"), ("geelong-mediation", "Mediation in Geelong")],
    guides=[("property-settlement-mediation-guide", "Property settlement mediation guide"),
            ("parenting-plans-guide", "Parenting plans guide"),
            ("shuttle-mediation-guide", "Shuttle mediation guide")],
    area_served=["Bendigo", "Central Victoria", "Castlemaine", "Kyneton", "Echuca", "Maryborough", "Swan Hill"],
    sources=[
        ("FCFCOA court locations include Bendigo, Ballarat, Shepparton and Mildura", "https://www.fcfcoa.gov.au/court-locations", D),
        ("VLA FDR service: at least one party needs a lawyer and grant of legal assistance", "https://www.legalaid.vic.gov.au/fdrs", D),
        ("DSCV covers neighbourhood and inter-family disputes; may be unsuitable for parental arrangements or family court matters", "https://www.vic.gov.au/how-and-when-we-can-help", D),
    ],
)
