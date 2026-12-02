"""Adelaide hub. Angle: no Adelaide office, so an honest online-first model; SA families use the federal
court (Adelaide and Mount Gambier locations). Absorbs the useful parts of the redirected Adelaide child pages
(divorce, parenting, property, workplace). Facts checked 2026-12-02 (see sources)."""

D = "2026-12-02"
LOC = "https://www.fcfcoa.gov.au/court-locations"
FP = "https://www.fcfcoa.gov.au/fl/fp/overview"
FDR = "https://www.fcfcoa.gov.au/fl/family-dispute-resolution"
DIV = "https://www.fcfcoa.gov.au/fl/divorce/divorce-overview"

PAGE = dict(
    slug="adelaide-mediation",
    city="Adelaide",
    state="SA",
    office=False,
    hero_img="hero-mediation-session.jpg",
    title="Mediation Adelaide | Parenting & Property Mediators Online",
    desc="Fixed-fee parenting, property and workplace mediation for South Australia, run by secure video or at a booked venue. Free first consultation.",
    h1="Mediation in <em>Adelaide</em>",
    eyebrow="Adelaide &amp; South Australia · Online-first",
    lede=("For separating couples, parents and employers in South Australia who would rather reach an agreement "
          "than wait for a hearing. Fixed fees, a free first consultation, and sessions by secure video or at a "
          "venue we book for you."),
    takeaway=("We don&rsquo;t have a South Australian office, and we say so up front. Most SA families mediate with us "
              "by video, which suits a state where one parent may be in the Hills and the other in Mount Gambier. "
              "Your agreement can still be made binding through consent orders filed with the federal family court."),
    sections=[
        ("online-first", "How an online-first service works for South Australia", """
<p>Our staffed offices are interstate, so we built our SA service around video rather than pretending otherwise.
Each of you joins from a private space, usually home or a lawyer&rsquo;s office. The mediator can bring you together
in one virtual room, or keep you apart and move between two rooms, which is
<a href="/shuttle-mediation/">shuttle mediation</a> done online. Documents are shared on screen and the draft
agreement is written up as you go.</p>
<p>Some people prefer to sit in the same building as the mediator. If that matters to you, we can book a meeting
venue in the city and the mediator travels for the day. That adds venue and travel costs, so we discuss it at the
free consultation rather than assume it. For most couples the main benefit of video is practical: nobody takes a
day off to drive in from the Barossa or the Fleurieu, and nobody has to sit across a table from someone they find
intimidating.</p>
<p>Video is not right for everyone. A slow connection, young children at home with no other carer, or a power
imbalance the mediator can&rsquo;t manage on screen are all reasons to pause and rethink the format.</p>"""),

        ("sa-court", "Which court handles South Australian family law", """
<p>Unlike Western Australia, South Australia has no separate state family court. Parenting and property disputes
go to the <a href="https://www.fcfcoa.gov.au/court-locations" rel="noopener" target="_blank">Federal Circuit and Family Court of Australia</a>,
which lists two SA locations: the city registry and Mount Gambier in the south-east. Divorce applications go
through the same court.</p>
<p>Two time limits catch people out. Once a divorce becomes final, a married person has 12 months to apply for
property orders. A de facto partner has two years from the end of the relationship. After that you need the
court&rsquo;s permission to start, and the court says this is not always granted. Mediating early, before or soon
after the divorce, keeps you well inside those windows. If a deadline is close, talk to a lawyer before you book
anything with us.</p>
<p>For parenting orders, the court expects a genuine attempt at family dispute resolution before an application
is filed, unless an exemption applies. Exemptions include family violence and urgency. If either applies, read
our page on <a href="/domestic-violence-and-family-law/">family violence and family law</a> first.</p>"""),

        ("services", "What we mediate for South Australian clients", """
<p>Separate Adelaide pages for each service have now been folded into this one. The national service pages carry
the detail:</p>
<ul>
<li><a href="/parenting-plan-mediation/">Parenting arrangements</a>: where children live, school terms and holidays,
changeovers, travel and passports, and the certificate if you need one.</li>
<li><a href="/property-settlement-mediation/">Property settlement</a>: the home, super, businesses and debts,
including de facto claims.</li>
<li><a href="/divorce-mediation/">Divorce mediation</a>: parenting and money together, in one process.</li>
<li><a href="/workplace-mediation/">Workplace mediation</a>: grievances, team conflict and exits, for employers
and employees.</li>
</ul>
<p>We also mediate <a href="/estate-dispute-mediation/">estate disputes</a> and
<a href="/commercial-mediation/">business disputes</a> where the parties are spread across the state.</p>"""),

        ("children", "Parenting plans, consent orders and testing what works", """
<p>A parenting agreement can be written down in two ways. A parenting plan is signed by both parents and easy to
change, but it is not enforceable. Consent orders are filed with the court and carry the same weight as orders a
judge makes after a hearing. Neither is automatically better.</p>
<p>A pattern we see often: parents start with a plan for a school term or two, see what holds up in practice, and
then convert the parts that work into consent orders. That suits families where one parent works shifts, or where
a teenager&rsquo;s views are still settling. It suits less well where there is a history of arrangements not being
kept. Our <a href="/parenting-plan-vs-parenting-order/">plan versus order guide</a> sets out the differences.</p>"""),

        ("business", "Businesses, practices and complex property pools", """
<p>Many SA separations involve a family business, a farm, a professional practice or a self-managed super fund.
These pools take longer to mediate, mostly because the numbers need to be settled before the negotiation can
start. We usually suggest each of you gets independent advice early, and that you agree on a single valuer for
any business or land where you can. Two competing valuations are one of the most common reasons property talks
stall.</p>
<p>Mediation is private. The terms of your settlement don&rsquo;t become public, which matters to people who run
businesses or work in professions where clients and colleagues may know both of you.</p>"""),

        ("workplace", "Workplace disputes", """
<p>For employers, a dispute that drags on costs time, morale and sometimes staff. Mediation works best early, at
the grievance stage or straight after an internal investigation, while the working relationship can still be
repaired. Where employment has already ended, it can settle the remaining terms in one session. We work with
public, private and not-for-profit employers, usually by video when the people involved work across sites.</p>"""),

        ("costs", "Costs and what you pay for", """
<p>Family mediation is a fixed fee, set out below. You may still pay for things outside the session: your own
lawyer, a property valuation or an accountant for a business. Those costs exist in court too. If you book a
venue rather than meet by video, we will quote the venue and travel before you commit.</p>
<p>Workplace mediation is priced separately; see <a href="/workplace-mediation-cost/">workplace mediation costs</a>.
<a href="/costs-of-going-to-court/">See what going to court costs</a> if you want a comparison.</p>"""),

        ("areas", "Where our South Australian clients are", """
<ul>
<li><strong>Metropolitan area:</strong> the CBD, the eastern and inner suburbs, Glenelg and the beaches, Salisbury,
Elizabeth and the northern suburbs, and Noarlunga to the south.</li>
<li><strong>Hills and wine regions:</strong> Mount Barker, Stirling, the Barossa and McLaren Vale, often with
acreage or a business in the pool.</li>
<li><strong>Regional SA:</strong> Mount Gambier and the Limestone Coast, the Riverland, the Yorke and Eyre
Peninsulas. Almost always by video.</li>
<li><strong>Interstate:</strong> one parent in SA and the other in Melbourne, Perth or Darwin.</li>
</ul>"""),
    ],
    faqs=[
        ("Do you have an office in Adelaide?",
         "No. Our staffed offices are in Sydney, Melbourne, Brisbane and Perth. South Australian clients mediate by secure video, or we book a meeting venue in the city if you would rather meet in person, with the mediator travelling for the day."),
        ("Which court would hear our case in South Australia?",
         "The Federal Circuit and Family Court of Australia. It lists two SA locations, the city registry and Mount Gambier. SA does not have its own state family court."),
        ("How long do we have to sort out property after a divorce?",
         "Married couples have 12 months from the date the divorce becomes final to apply for property orders. De facto partners have two years from the end of the relationship. After that you need the court&rsquo;s permission, which is not always granted."),
        ("Can mediation work if there has been family violence?",
         "Sometimes, with safeguards such as shuttle mediation by video, and sometimes not at all. Family violence is also a ground for an exemption from family dispute resolution. If you are at risk, contact police or 1800RESPECT on 1800 737 732 first."),
        ("How much does family mediation cost?",
         "A fixed fee of $1,500 + GST per person, or $3,000 + GST in total, with a free first consultation. Reduced-fee Access Mediation starts from $495 + GST per person for eligible participants."),
    ],
    nearby=[("melbourne-mediation", "Mediation in Melbourne"), ("perth-mediation", "Mediation in Perth")],
    guides=[("section-60i-certificates", "Section 60I certificates"),
            ("parenting-plan-vs-parenting-order", "Parenting plan or parenting order?"),
            ("property-settlement-mediation-guide", "Property settlement mediation guide")],
    area_served=["Adelaide", "South Australia", "Mount Gambier", "Mount Barker", "Barossa Valley", "Port Lincoln"],
    sources=[
        ("FCFCoA court locations list Adelaide and Mount Gambier for South Australia", LOC, D),
        ("Property applications: 12 months after divorce becomes final; de facto two years from breakdown; leave needed out of time and not always granted", FP, D),
        ("De facto property: geographical connection to a participating jurisdiction (every state and territory except WA)", FP, D),
        ("Parenting matters: FDR mandatory before filing unless an exemption is granted (s 60I(9))", FDR, D),
        ("Divorce requires at least 12 months' separation", DIV, D),
    ],
)
