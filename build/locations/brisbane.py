"""Brisbane hub. Angle: free Queensland Dispute Resolution Centres vs private family mediation, plus the Brisbane registry.
Facts checked 2026-12-02 against qld.gov.au, fcfcoa.gov.au and familyrelationships.gov.au (see sources)."""

D = "2026-12-02"
QLD_DR = "https://www.qld.gov.au/justice/court-and-mediation/dispute-resolution"
FRA = "https://www.familyrelationships.gov.au/separation"

PAGE = dict(
    slug="brisbane-mediation",
    city="Brisbane",
    state="QLD",
    office=True,
    hero_img="hero-family-law-mediation.jpg",
    title="Mediation Brisbane | Parenting, Property & Workplace",
    desc="Free state mediation or private family mediation? An honest comparison for Brisbane, plus fixed-fee sessions at Adelaide St or by secure video.",
    h1="Mediation in <em>Brisbane</em>",
    eyebrow="Brisbane &amp; South East Queensland · Adelaide St office",
    lede=("For separating parents, couples dividing property and employers across South East Queensland who "
          "would rather agree than litigate. Fixed fees, a free first consultation, and sessions at our Adelaide "
          "Street office or by secure video."),
    takeaway=("Queensland offers free government mediation, and for a neighbour or community dispute it is often "
              "the right place to start. Separation is different: parenting and property disputes usually need an "
              "accredited family dispute resolution practitioner, full financial disclosure and an agreement that "
              "can become consent orders. That is the work we do."),
    sections=[
        ("free-or-private", "Free state mediation or private family mediation?", """
<p>People often ask us why they should pay for mediation when the Queensland Government runs
<a href="https://www.qld.gov.au/justice/court-and-mediation/dispute-resolution/apply-mediation" rel="noopener" target="_blank">Dispute Resolution Centres</a>
that offer mediation free in most cases. It is a fair question, and for some disputes the honest answer is that
you shouldn&rsquo;t.</p>
<p>The state service describes itself as suited to neighbourhood disputes: fences, trees, noise, parking. It is
voluntary, sessions usually run for two to four hours, and the department says the whole process takes two to six
weeks on average. If your problem is with the people next door, apply there first.</p>
<p>Separation raises different needs. Before you can file for parenting orders you generally need a section 60I
certificate, and only an accredited family dispute resolution practitioner can issue one. A property settlement
needs both of you to exchange bank statements, super balances and valuations, and the agreement has to be drafted
so a lawyer can turn it into consent orders or a financial agreement. Before relying on any service for a family
law matter, ask directly whether it can issue a certificate and whether it handles property. That is what we are
set up for, and we will tell you plainly if another service suits you better.</p>"""),

        ("registry", "The Brisbane registry and what it expects", """
<p>Family law in Queensland is federal. Married and de facto couples alike go to the Federal Circuit and Family
Court of Australia, which lists Brisbane among its Queensland registries alongside Bundaberg, Cairns, Hervey Bay,
Mackay, Maroochydore, Rockhampton, Toowoomba and Townsville.</p>
<p>The court expects you to have tried to settle first. For parenting matters, attempting family dispute
resolution is compulsory before applying, with exemptions that include family violence or child abuse, urgency,
and a person being unable to take part effectively. If you are worried about safety, please read our page on
<a href="/domestic-violence-and-family-law/">family violence and family law</a> before booking anything.</p>
<p>Time limits matter too. If you are divorced and haven&rsquo;t settled property, you must apply to court within
12 months of the divorce becoming final. De facto couples have two years from separation. Outside those windows
you need the court&rsquo;s permission, which is not always given. Mediating early keeps that option open.</p>"""),

        ("services", "What we mediate in Brisbane", """
<p>Most of our Queensland work is family separation. Each service has its own page with more detail:</p>
<ul>
<li><a href="/parenting-mediation-brisbane/">Parenting mediation in Brisbane</a>: parenting plans, school and
holiday schedules, changeovers, and the certificate if agreement isn&rsquo;t reached.</li>
<li><a href="/property-settlement-mediation-brisbane/">Property settlement in Brisbane</a>: the home, super,
investment properties, businesses and debts, with disclosure exchanged before the session.</li>
<li><a href="/workplace-mediation-brisbane/">Workplace mediation in Brisbane</a>: team conflict, grievances and
complaints for employers and their staff.</li>
</ul>
<p>We also mediate <a href="/estate-dispute-mediation/">estate disputes</a> and
<a href="/commercial-mediation/">commercial disputes</a>. Where two people cannot comfortably sit together,
<a href="/shuttle-mediation/">shuttle mediation</a> keeps you in separate rooms while the mediator moves between them.</p>"""),

        ("how-it-runs", "How a session at Adelaide Street runs", """
<p>Before anyone meets, the mediator speaks with each of you privately. That intake call is where we check
whether mediation is safe and suitable, what the issues are and what documents you will need. For property, both
of you exchange financial disclosure beforehand so the session is spent on options, not on chasing statements.</p>
<p>On the day you can both attend our office near Anzac Square, both join by video, or mix the two. Plenty of
couples choose one in person and one online. Lawyers are welcome to attend or be on call. If you reach agreement,
it is written up so your solicitors can convert it into a parenting plan, consent orders or a financial
agreement.</p>
<p>Not every matter is ready on the first day. If a valuation is still outstanding or one of you wants advice on a
particular proposal, the session can pause and resume a week or two later. We would rather you sign something
you understand than something you felt rushed into, and an agreement reached in stages is still an agreement.</p>"""),

        ("costs", "Costs compared with going to court", """
<p>Our family fee is fixed, so you know the cost before the first session. Court is much harder to predict,
because legal fees depend on how many steps the case goes through and how long it runs. In a property matter,
those fees usually come out of the same assets you are trying to divide.</p>
<p>Mediation still has some other costs. You might pay a lawyer for advice, a valuer for the house or an
accountant for a business. You would need those in court as well. <a href="/costs-of-going-to-court/">See what
going to court costs</a> for a fuller comparison.</p>"""),

        ("areas", "Where our Brisbane clients come from", """
<p>The office is a short walk from Central station, which suits anyone working in the CBD or coming in by train.
Clients come from right across South East Queensland:</p>
<ul>
<li><strong>Inner and northern suburbs:</strong> Chermside, Aspley, Kedron and Redcliffe.</li>
<li><strong>Southside:</strong> Mount Gravatt, Sunnybank, Logan and Springwood.</li>
<li><strong>West:</strong> Indooroopilly, Kenmore, Ipswich and Springfield.</li>
<li><strong>Bayside:</strong> Wynnum, Cleveland and Capalaba.</li>
<li><strong>Further out:</strong> Toowoomba, the Gold Coast and the Sunshine Coast, usually by video.</li>
</ul>"""),
    ],
    faqs=[
        ("Can a Queensland Dispute Resolution Centre handle our separation?",
         "The state service is free in most cases and well suited to neighbourhood disputes. For parenting or property after separation, ask whether it can issue a section 60I certificate and help with financial disclosure and consent orders before relying on it. If it can&rsquo;t, a private accredited family dispute resolution practitioner can."),
        ("Which court hears family law cases in Brisbane?",
         "The Federal Circuit and Family Court of Australia, through its Brisbane registry. Queensland does not have a separate state family court, so married and de facto couples use the same federal court."),
        ("Do we have to try mediation before going to court?",
         "For parenting orders, yes, unless an exemption applies, such as family violence or child abuse, urgency, or one person being unable to take part effectively. You also don&rsquo;t need a certificate if you are only asking the court to make consent orders."),
        ("Is there a deadline for sorting out property?",
         "Yes. Married couples must apply for property orders within 12 months of the divorce becoming final, and de facto couples within two years of separating. After that you need the court&rsquo;s permission."),
        ("How much does family mediation cost?",
         "Family mediation is a fixed fee of $1,500 + GST per person, or $3,000 + GST in total, and the first consultation is free. Reduced-fee Access Mediation starts from $495 + GST per person for eligible participants."),
        ("Can one of us attend the office and the other join online?",
         "Yes. Hybrid sessions are common. One person can come to Adelaide Street while the other joins by secure video from home, work or interstate, and the mediator can keep you in separate virtual rooms if that is more comfortable."),
    ],
    nearby=[("gold-coast-mediation", "Mediation on the Gold Coast"), ("sunshine-coast-mediation", "Sunshine Coast mediation")],
    guides=[("section-60i-certificates", "Section 60I certificates"),
            ("family-mediation-process-guide", "How family mediation works"),
            ("costs-of-going-to-court", "The cost of going to court")],
    area_served=["Brisbane", "South East Queensland", "Logan", "Ipswich", "Redcliffe", "Cleveland"],
    sources=[
        ("Qld Govt mediation: free in most cases, voluntary, for neighbourhood disputes; sessions 2-4 hours; process 2-6 weeks on average", f"{QLD_DR}/apply-mediation", D),
        ("FCFCOA Queensland registries: Brisbane, Bundaberg, Cairns, Hervey Bay, Mackay, Maroochydore, Rockhampton, Toowoomba, Townsville", "https://www.fcfcoa.gov.au/court-locations/QLD", D),
        ("FDR compulsory before parenting orders; exemptions incl. consent orders, family violence/child abuse, urgency, inability to participate; 60I certificate only from accredited FDR practitioner", f"{FRA}/family-mediation-dispute-res", D),
        ("Property orders: within 12 months of divorce becoming final; de facto within two years of separation; otherwise court permission needed", f"{FRA}/money-property", D),
    ],
)
