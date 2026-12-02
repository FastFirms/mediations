"""Melbourne hub. Angle: an honest comparison of private mediation with the free Victorian services
(DSCV and Victoria Legal Aid's FDR service), plus the Melbourne and Dandenong registries.
Facts checked 2026-12-02 against vic.gov.au (DSCV), legalaid.vic.gov.au and fcfcoa.gov.au (see sources)."""

D = "2026-12-02"

PAGE = dict(
    slug="melbourne-mediation",
    city="Melbourne",
    state="VIC",
    office=True,
    hero_img="hero-family-law-mediation.jpg",
    title="Mediation Melbourne | Parenting, Property & Workplace",
    desc="Free state mediation in Victoria doesn't cover parenting or family court matters. Fixed-fee family and workplace mediation at Collins St or by video.",
    h1="Mediation in <em>Melbourne</em>",
    eyebrow="Melbourne &amp; Victoria · Collins St office",
    lede=("For separating parents, couples dividing property and employers dealing with conflict across Victoria. "
          "Fixed fees, a free first consultation, and sessions at our Collins Street office in Docklands or by secure video."),
    takeaway=("Victoria has a free government mediation service, but it is built for neighbours, extended family and "
              "community disputes, and it says it may be unsuitable for parenting arrangements or matters already in "
              "the family courts. Separating couples usually choose between legal aid, a community family service or a "
              "private mediator like us."),
    sections=[
        ("free-or-private", "Free state mediation or a private mediator?", """
<p>People often ask why they would pay for mediation when Victoria runs a free service. It is a fair question, and the
answer depends on what the dispute is about.</p>
<p>The <a href="https://www.vic.gov.au/dispute-settlement-centre-victoria" rel="noopener" target="_blank">Dispute Settlement Centre of Victoria</a>
(DSCV) is part of the Department of Government Services and has offered free dispute resolution since 1987. It handles
neighbour disputes about fences, trees and noise, conflict within clubs and owners corporations, and disagreements
between siblings and extended family over things like elderly care, funerals and wills. If your issue is a boundary
fence, start there.</p>
<p>Separation is different. DSCV&rsquo;s own guidelines say its services may be unsuitable where the dispute involves
parental arrangements, a matter in the family courts or an application for a family violence intervention order. It
also notes that its mediation generally needs everyone to meet face to face, and it currently prioritises residential
tenancy matters referred by VCAT. None of that is a criticism. It is simply a service designed for a different kind of
problem.</p>
<p>For family law, the main free option is the
<a href="https://www.legalaid.vic.gov.au/fdrs" rel="noopener" target="_blank">Victoria Legal Aid Family Dispute Resolution Service</a>.
It is lawyer-assisted and covers both children and property, but at least one person must have a lawyer and a grant of
legal assistance. If you qualify, it is worth considering. If you don&rsquo;t, or you want a date that suits you rather
than a waiting list, a private mediator is the usual path.</p>"""),

        ("registries", "Where a Victorian family case would be heard", """
<p>Family law in Victoria runs through the Federal Circuit and Family Court of Australia. Its published list of
<a href="https://www.fcfcoa.gov.au/court-locations" rel="noopener" target="_blank">court locations</a> includes a
registry in the CBD and another at Dandenong, along with regional locations such as Geelong, Ballarat, Bendigo,
Shepparton, Mildura and Morwell.</p>
<p>Which registry you would end up in matters less than people think. What matters more is the step before it. For
parenting orders you generally need a certificate from a family dispute resolution practitioner showing you tried to
resolve things first, unless an exemption applies. Family violence and urgency are the most common exemptions. If
either fits your situation, please read our page on
<a href="/domestic-violence-and-family-law/">family violence and family law</a> before booking anything.</p>
<p>For property, the court expects genuine attempts at resolution and full financial disclosure before an application is
filed. A mediated agreement can then be formalised as consent orders or a binding financial agreement, with your own
lawyer advising on which suits you.</p>"""),

        ("services", "What we mediate in Melbourne", """
<p>Most of our Victorian work is separation, and each service has its own page:</p>
<ul>
<li><a href="/parenting-mediation-melbourne/">Parenting mediation</a>: parenting plans, school and holiday
arrangements, and the section 60I certificate if agreement isn&rsquo;t reached.</li>
<li><a href="/property-settlement-mediation-melbourne/">Property settlement mediation</a>: the home, investment
property, super and business interests.</li>
<li><a href="/workplace-mediation-melbourne/">Workplace mediation</a>: team breakdowns, grievances and
return-to-work conflict for Victorian employers.</li>
</ul>
<p>We also handle <a href="/estate-dispute-mediation/">estate disputes</a>, which overlap with the inter-family work
DSCV does, and <a href="/commercial-mediation/">commercial disputes</a> between business partners or suppliers.</p>"""),

        ("formats", "Video, in person or shuttle", """
<p>Unlike a service that needs everyone in the same room, we run sessions in whichever format is safest and most
practical. Some couples sit together at our Collins Street office. Others prefer to join from home by secure video,
which suits parents juggling school pick-ups in Werribee or a shift roster in Dandenong.</p>
<p>Where there is fear, a history of control or simply too much tension to share a room, we use
<a href="/shuttle-mediation-guide/">shuttle mediation</a>. Each person stays in a separate room, physical or virtual,
and the mediator carries proposals between them. Every matter is screened before the first joint session, and if
mediation isn&rsquo;t safe we will say so and help you find the right alternative.</p>"""),

        ("lawyers", "Working alongside your lawyer", """
<p>Many people who come to us already have a family lawyer, and that is welcome. Lawyers can attend the session,
join by video for part of the day, or stay in the background and review proposals during breaks. Having advice on hand
often means an agreement can be finalised on the day rather than drifting for weeks.</p>
<p>If you don&rsquo;t have a lawyer, you can still mediate. We recommend independent advice before signing anything
about property, because the mediator is neutral and cannot advise either of you. Once terms are agreed, a lawyer can
prepare consent orders for filing or a binding financial agreement. The
<a href="/binding-financial-agreements-guide/">binding financial agreements guide</a> explains the difference.</p>"""),

        ("costs", "What it costs compared with the alternatives", """
<p>Our family fee is fixed and quoted up front. That is the main difference from litigation, where legal fees depend on
how long the matter runs and how many steps it takes.</p>
<p>Against the free services, the comparison is about fit rather than price. If you qualify for legal aid, its
lawyer-assisted conference may cost you nothing. If you don&rsquo;t, the real choice is often between a private
mediator now and lawyers negotiating by letter for months. You may still pay for your own legal advice or a property
valuation either way. Our page on <a href="/costs-of-going-to-court/">what going to court costs</a> sets out the
broader comparison.</p>"""),

        ("areas", "Where our Victorian clients come from", """
<p>Our office is in Collins Square at the Docklands end of Collins Street, a short walk from Southern Cross Station,
which makes it reachable by V/Line as well as metro trains. Clients come from right across the state:</p>
<ul>
<li><strong>Inner and eastern suburbs:</strong> Richmond, Hawthorn, Box Hill and Ringwood.</li>
<li><strong>South-east:</strong> Dandenong, Frankston, Berwick and Pakenham, close to the Dandenong registry.</li>
<li><strong>North and west:</strong> Coburg, Epping, Sunshine, Werribee and Melton, where many families find video
sessions easier than the drive in.</li>
<li><strong>Regional Victoria:</strong> <a href="/geelong-mediation/">Geelong</a>, <a href="/bendigo-mediation/">Bendigo</a>,
Ballarat and Gippsland, usually by video or a single in-person day in the city.</li>
</ul>"""),
    ],
    faqs=[
        ("Can the Dispute Settlement Centre of Victoria mediate our separation?",
         "Usually not. DSCV says its services may be unsuitable where a dispute involves parental arrangements, a matter in the family courts or a family violence intervention order application. It focuses on neighbourhood, inter-family, community and similar disputes. For parenting and property after separation, look at Victoria Legal Aid or a private family dispute resolution practitioner."),
        ("Who can use Victoria Legal Aid&rsquo;s family dispute resolution service?",
         "At least one person in the dispute must have a lawyer and a grant of legal assistance. For parenting matters the other person can take part without a lawyer, though Victoria Legal Aid encourages everyone to have one. Property disputes need lawyers involved."),
        ("Which court would hear our matter in Victoria?",
         "The Federal Circuit and Family Court of Australia, which lists locations in the CBD and Dandenong as well as regional centres including Geelong, Ballarat and Bendigo. Mediation does not depend on where you would file."),
        ("Do we both have to come to the Collins Street office?",
         "No. Either of you can attend in person or join by secure video, and many sessions are a mix of both. Shuttle mediation is available if you would rather not be in the same room."),
        ("How much does family mediation cost in Melbourne?",
         "Family mediation is a fixed fee of $1,500 + GST per person, or $3,000 + GST in total, and the first consultation is free. Reduced-fee Access Mediation starts from $495 + GST per person for eligible participants."),
    ],
    nearby=[("geelong-mediation", "Mediation in Geelong"), ("bendigo-mediation", "Mediation in Bendigo")],
    guides=[("section-60i-certificate-guide", "Section 60I certificates explained"),
            ("property-settlement-mediation-guide", "Property settlement mediation guide"),
            ("shuttle-mediation-guide", "How shuttle mediation works")],
    area_served=["Melbourne", "Victoria", "Dandenong", "Frankston", "Box Hill", "Werribee", "Ballarat"],
    sources=[
        ("DSCV is part of the Department of Government Services, provides free dispute resolution and was established in 1987", "https://www.vic.gov.au/about-dispute-settlement-centre-victoria", D),
        ("DSCV services may be unsuitable for family violence intervention order applications, matters in the Family Court, or parental arrangements; it covers neighbourhood, inter-family, community, club and owners corporation disputes", "https://www.vic.gov.au/how-and-when-we-can-help", D),
        ("DSCV mediation generally requires face-to-face meeting; it currently prioritises residential tenancy matters referred by VCAT", "https://www.vic.gov.au/mediation-dispute-settlement-centre-victoria", D),
        ("VLA Family Dispute Resolution Service is lawyer-assisted, covers parenting and property; at least one party must have a lawyer and a grant of legal assistance", "https://www.legalaid.vic.gov.au/fdrs", D),
        ("FCFCOA court locations include Melbourne, Dandenong, Geelong, Ballarat, Bendigo, Shepparton, Mildura and Morwell", "https://www.fcfcoa.gov.au/court-locations", D),
    ],
)
