"""Newcastle / Hunter hub. No office. Angle: Newcastle registry, Hunter distances, shift and roster work.
Facts checked 2026-12-02 (see sources)."""

D = "2026-12-02"
LOC = "https://www.fcfcoa.gov.au/court-locations"
FDR = "https://www.familyrelationships.gov.au/separation/family-mediation-dispute-res"
FCF = "https://www.fcfcoa.gov.au/fl/family-dispute-resolution"

PAGE = dict(
    slug="newcastle-mediation",
    city="Newcastle",
    state="NSW",
    office=False,
    hero_img="hero-family-law-mediation.jpg",
    title="Mediation Newcastle | Family & Property Mediators, Hunter",
    desc="Fixed-fee family and property mediation for Newcastle and the Hunter, by secure video or in person on request. Plans that work around shifts and rosters.",
    h1="Mediation in <em>Newcastle</em>",
    eyebrow="Newcastle, Lake Macquarie &amp; the Hunter · online",
    lede=("For separating couples and parents across the Hunter who want to agree on children and property without "
          "a contested hearing. Family mediation is a fixed fee with a free first consultation, run by secure video "
          "or in person at a booked venue on request."),
    takeaway=("The Federal Circuit and Family Court has a registry in Newcastle, so a Hunter family law case "
              "doesn&rsquo;t have to travel to the capital. Before a parenting application can be filed, most parents "
              "need to try family dispute resolution. Mediation by video lets families in the valley and on the coast "
              "do that without a long drive."),
    sections=[
        ("registry", "The Newcastle registry and the step before it", """
<p>The <a href="https://www.fcfcoa.gov.au/court-locations" rel="noopener" target="_blank">Federal Circuit and Family Court of Australia</a>
lists a registry in Newcastle among its court locations. If a Hunter family can&rsquo;t reach agreement, that is
where a case is likely to start, although the court decides where a matter is listed.</p>
<p>For parenting disputes, the court expects you to make a genuine effort at family dispute resolution first. If it
doesn&rsquo;t resolve things, an accredited practitioner can issue a section 60I certificate to go with a court
application. Our <a href="/section-60i-certificates/">guide to section 60I certificates</a> explains what the
certificate records and when it is issued.</p>
<p>The requirement has exemptions, including family violence or child abuse, urgent matters, and situations where a
person can&rsquo;t participate effectively. If safety is a worry, please read our
<a href="/domestic-violence-and-family-law/">family violence and family law</a> page first. You can also call the
Family Relationship Advice Line on 1800 050 321 for free information and referral.</p>"""),

        ("rosters", "Shifts, rosters and long days", """
<p>Hunter families work every kind of hours. Hospital and aged-care staff, port and rail workers, people in mining,
power generation and defence: a lot of parents here can&rsquo;t promise every second weekend because their roster
won&rsquo;t allow it. A parenting plan written around a Monday-to-Friday week tends to fall over within a month.</p>
<p>Mediation gives you room to build the plan the other way round. Start with each parent&rsquo;s roster cycle, then
work out where the children&rsquo;s time fits. Useful questions include:</p>
<ul>
<li>What happens when a shift is changed at short notice, and how much notice is fair?</li>
<li>Who covers school pick-up on a night-shift week?</li>
<li>How do phone or video calls work when a parent is on site or sleeping during the day?</li>
<li>When will you review the plan if a roster or job changes?</li>
</ul>
<p>Writing those answers down is often what keeps a plan working, and what keeps the next disagreement out of
court.</p>"""),

        ("distance", "Coast, lake and valley", """
<p>The Hunter is not one commute. A parent in Merewether and a parent in Muswellbrook are a long way apart, and the
drive up the New England Highway eats into the time children could be spending with either of them. Lake Macquarie
and Port Stephens families have their own trips around the water.</p>
<p>That is one reason most people from the region choose video. Each person joins from home or another private
space, and the mediator can bring you together or work with you separately. If one of you would rather meet
face to face, we can book a venue on request. Couples who are not ready to talk directly often prefer shuttle
mediation, explained in our <a href="/shuttle-mediation-guide/">shuttle mediation guide</a>.</p>"""),

        ("services", "What we mediate for Hunter families", """
<p>Most matters we see from the region are about separation. Our
<a href="/family-law-mediation/">family law mediation</a> page explains how parenting and property can be dealt
with in the same process, and our <a href="/property-settlement-mediation/">property settlement mediation</a> page
covers the family home, super and debts.</p>
<p>Property here often includes an older family home with substantial equity, a block of land in the valley, or a
super balance built up over a long career. Getting values agreed early saves a lot of argument later. Each of you
should get independent legal advice before signing, and family lawyers and mediators work well together on the
same matter.</p>
<p>We also offer <a href="/workplace-mediation/">workplace mediation</a> for employers and
<a href="/estate-dispute-mediation/">estate and inheritance mediation</a> for families dealing with a will.</p>"""),

        ("moving", "When someone wants to move", """
<p>Relocation is one of the hardest issues we see from the region. A new job in the mines, a new partner in Port
Stephens, or a cheaper rental out past Maitland can turn a twenty-minute trip between homes into an hour or more.
If one parent wants to move with the children, it is far better to talk it through early than to present it as a
done deal.</p>
<p>In a session we look at what the move would change week to week: school, travel time, who carries the cost of the
extra driving, and how much time the other parent would lose or gain in the holidays. Sometimes the answer is a
different move, or a later one. Where you can&rsquo;t agree, the mediator will say so honestly, and you can take
legal advice on what a court would weigh.</p>"""),

        ("costs", "Costs", """
<p>Our family fee is fixed and shown in the box below, and the first consultation is free. Court costs are harder to
predict, because they depend on how far a matter goes. You may still need to pay for your own legal advice or a
valuation, but you control how many sessions you need. See <a href="/costs-of-going-to-court/">the cost of going to
court</a> for a fuller comparison.</p>"""),

        ("areas", "Areas we work with", """
<ul>
<li><strong>Newcastle and surrounds:</strong> the city centre, Merewether, Hamilton, Wallsend, Jesmond and Mayfield.</li>
<li><strong>Lake Macquarie:</strong> Charlestown, Belmont, Warners Bay, Toronto and Morisset.</li>
<li><strong>Port Stephens:</strong> Raymond Terrace, Nelson Bay and Medowie.</li>
<li><strong>Lower and Upper Hunter:</strong> Maitland, Cessnock, Kurri Kurri, Singleton, Muswellbrook and Scone.</li>
<li><strong>Further north:</strong> families on the Mid-North Coast can see our <a href="/regional-nsw-mediation/">Regional NSW page</a>.</li>
</ul>"""),
    ],
    faqs=[
        ("Do you have an office in Newcastle?",
         "No. We mediate for Hunter families by secure video, or in person at a booked venue on request. Our staffed offices are in Sydney, Melbourne, Brisbane and Perth."),
        ("Is there a family court registry in Newcastle?",
         "Yes. The Federal Circuit and Family Court of Australia lists a registry in Newcastle. If mediation does not resolve your matter, the court decides where it is listed."),
        ("Can a parenting plan work with a rotating roster?",
         "Yes. Many plans are built around the roster cycle rather than a fixed week, with clear rules for shift changes, school pick-ups and calls when a parent is working."),
        ("Do we have to mediate before going to court?",
         "For parenting orders, usually yes. You need to attempt family dispute resolution and obtain a section 60I certificate unless an exemption applies, such as family violence, child abuse or urgency."),
        ("How much does mediation cost?",
         "Family mediation is a fixed $1,500 + GST per person, or $3,000 + GST in total, and the first consultation is free. Reduced-fee Access Mediation starts from $495 + GST per person for eligible people."),
    ],
    nearby=[("sydney-mediation", "Mediation in Sydney"), ("regional-nsw-mediation", "Mediation in Regional NSW")],
    guides=[("section-60i-certificates", "Section 60I certificates"),
            ("parenting-plans-guide", "Parenting plans guide"),
            ("shuttle-mediation-guide", "How shuttle mediation works")],
    area_served=["Newcastle", "Hunter Region", "Lake Macquarie", "Maitland", "Cessnock", "Port Stephens", "Singleton"],
    sources=[
        ("FCFCoA lists a registry in Newcastle", LOC, D),
        ("FDR is compulsory before parenting orders; exemptions include family violence/child abuse, urgency, inability to participate effectively", FDR, D),
        ("Family Relationship Advice Line is 1800 050 321", "https://www.familyrelationships.gov.au/talk-someone/advice-line", D),
        ("In parenting matters FDR is mandatory before filing unless an exemption is granted", FCF, D),
    ],
)
