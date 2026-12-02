"""Sunshine Coast hub. Title and H1 kept as-is (ranking #3). Angle: Maroochydore registry, commuting to Brisbane,
shift work, hinterland property. Facts checked 2026-12-02 against fcfcoa.gov.au and familyrelationships.gov.au."""

D = "2026-12-02"
FRA = "https://www.familyrelationships.gov.au/separation"

PAGE = dict(
    slug="sunshine-coast-mediation",
    city="Sunshine Coast",
    state="QLD",
    office=False,
    hero_img="hero-mediation-session.jpg",
    title="Sunshine Coast Mediation | Accredited Family Mediators",
    desc="A local family court registry at Maroochydore, but mediation first. Fixed-fee parenting and property mediation for the coast and hinterland, by video.",
    h1="Sunshine Coast <em>Mediation</em>",
    eyebrow="Sunshine Coast, Noosa &amp; hinterland · By secure video or booked venue",
    lede=("For separating parents and couples from Caloundra to Noosa and up into the hinterland who want to "
          "agree on arrangements without a court hearing. Fixed fees, a free first consultation, and sessions by "
          "secure video or at a booked venue."),
    takeaway=("The coast has its own family court registry at Maroochydore, so a contested case would usually "
              "stay local. Most families would still rather not get there. Mediation by video fits around long "
              "commutes, shift rosters and rural properties, and it satisfies the dispute resolution step the "
              "court expects for parenting matters."),
    sections=[
        ("registry", "The Maroochydore registry", """
<p>Unlike the Gold Coast, the Sunshine Coast has a registry of the Federal Circuit and Family Court of Australia.
The court lists Maroochydore among its nine Queensland locations. If a parenting or property case did go to
court, much of it could be handled close to home rather than in Brisbane.</p>
<p>A nearby court is not a reason to rush into one. For parenting orders, attempting family dispute resolution is
compulsory first, and the court expects a section 60I certificate with your application. Exemptions include
family violence or child abuse, urgency, and a person being unable to take part effectively. If you are worried
about safety, read our page on <a href="/domestic-violence-and-family-law/">family violence and family law</a>
before you book.</p>
<p>If you reach agreement, there is no need to argue in a courtroom at all. Your lawyers can lodge it as
<a href="/consent-orders/">consent orders</a>, which do not need a certificate.</p>"""),

        ("work-and-travel", "Commuting, shift work and distance", """
<p>A lot of coast families have at least one parent who works in Brisbane, whether that means the daily drive
down the Bruce Highway, the train from Nambour or Landsborough, or a few days a week in the city. Others work
rotating shifts in health, aged care, hospitality or construction. Separation arrangements that assume a
nine-to-five week tend to fall apart quickly in those households.</p>
<p>Mediation lets you build the plan around how you actually work:</p>
<ul>
<li>Changeovers on days one parent is already travelling, or at a midpoint that suits both.</li>
<li>Rosters attached to the plan, with a rule for what happens when a shift changes at short notice.</li>
<li>Video calls with the children on nights a parent is away.</li>
<li>School pick-up arrangements for the days nobody can get there by 3pm.</li>
</ul>
<p>Sessions can be booked outside ordinary hours where possible, and either of you can join from home, from
work or from Brisbane. Nobody has to take a day off to sit in a waiting room.</p>"""),

        ("hinterland", "Hinterland and rural property", """
<p>Property pools in Maleny, Montville, Eumundi, Pomona or the Mary Valley often include more than a house on a
suburban block. There may be acreage, sheds and machinery, livestock, a small farm business or a shared
water licence. Each needs a value you both accept, and some are hard to split without selling.</p>
<p>Mediation gives you room to look at options a court is less likely to explore: one person keeping the land
and paying out the other over time, keeping a business running while selling the house, or staging a sale so
neither of you is forced to sell in a hurry. Superannuation can be split as part of the same agreement.</p>
<p>Time limits still apply. Married couples have 12 months from the divorce becoming final to apply for property
orders, and de facto couples two years from separating. Mediating early keeps every option open.</p>
<p>Some rural assets carry obligations beyond the two of you, such as a lease to a neighbour, an agistment
arrangement or finance secured over machinery. Bring the paperwork for these to the session, and tell your
lender before you sign anything that changes who owns the security.</p>"""),

        ("services", "What we mediate on the Sunshine Coast", """
<p>Most of our local work involves separation, and each service has its own page:</p>
<ul>
<li><a href="/parenting-plan-mediation/">Parenting plan mediation</a>: living arrangements, school holidays,
changeovers and communication between parents.</li>
<li><a href="/property-settlement-mediation/">Property settlement mediation</a>: homes, land, businesses, super
and debts, with disclosure exchanged beforehand.</li>
<li><a href="/shuttle-mediation/">Shuttle mediation</a> when you would rather not be in the same room or on the
same screen.</li>
<li><a href="/workplace-mediation/">Workplace mediation</a> for employers and teams.</li>
</ul>"""),

        ("costs", "Costs compared with going to court", """
<p>Our family fee is fixed, so you know the cost up front. Court costs are harder to predict, because legal fees
rise with each step of a contested case. In a property matter, both sides&rsquo; fees usually come out of the
pool being divided.</p>
<p>A rural valuation or advice from your own lawyer may still be needed either way. <a href="/costs-of-going-to-court/">See
what going to court costs</a> for a fuller comparison.</p>"""),

        ("areas", "Where our Sunshine Coast clients come from", """
<p>Because sessions run online, we work with families right along the coast and inland:</p>
<ul>
<li><strong>Southern coast:</strong> Caloundra, Kawana and the new suburbs around Aura.</li>
<li><strong>Central:</strong> Maroochydore, Mooloolaba, Buderim and Sippy Downs.</li>
<li><strong>North:</strong> Coolum, Peregian, Noosa and Tewantin.</li>
<li><strong>Hinterland:</strong> Nambour, Maleny, Montville, Eumundi and Cooroy.</li>
<li><strong>Further north and west:</strong> Gympie and the Mary Valley.</li>
</ul>"""),
    ],
    faqs=[
        ("Is there a family court on the Sunshine Coast?",
         "Yes. The Federal Circuit and Family Court of Australia has a registry at Maroochydore. Mediation comes first for most parenting matters, and an agreement reached at mediation can be filed as consent orders without anyone attending a hearing."),
        ("One of us works in Brisbane. Can we still mediate?",
         "Yes. Either of you can join by secure video from work, home or anywhere with a reliable connection. Many coast families do exactly that, and it saves a trip for whoever is commuting."),
        ("How do we divide a rural or acreage property?",
         "The same legal framework applies as for any other asset, but the options are often wider: a buy-out over time, keeping land while selling a house, or a staged sale. Getting an agreed valuation before the session makes those discussions much easier."),
        ("Do we need mediation before applying for parenting orders?",
         "Generally yes. Attempting family dispute resolution is compulsory unless an exemption applies, such as family violence or child abuse, urgency, or a person being unable to take part effectively."),
        ("We live near Gympie or Noosa. Is video mediation suitable for us?",
         "Usually, yes. Video works well for families spread across the region and avoids long drives for a few hours of discussion. If either of you has limited internet, tell us at intake and we can arrange phone participation or a booked venue."),
        ("How much does family mediation cost?",
         "Family mediation is a fixed fee of $1,500 + GST per person, or $3,000 + GST in total, and the first consultation is free. Reduced-fee Access Mediation starts from $495 + GST per person for eligible participants."),
    ],
    nearby=[("brisbane-mediation", "Mediation in Brisbane"), ("gold-coast-mediation", "Mediation on the Gold Coast")],
    guides=[("section-60i-certificates", "Section 60I certificates"),
            ("how-to-get-ready-for-mediation", "How to get ready for mediation"),
            ("create-parenting-plan-that-works", "Creating a parenting plan that works")],
    area_served=["Sunshine Coast", "Maroochydore", "Caloundra", "Noosa", "Nambour", "Maleny", "Gympie"],
    sources=[
        ("FCFCOA lists Maroochydore among its Queensland registries", "https://www.fcfcoa.gov.au/court-locations/QLD", D),
        ("FDR compulsory before parenting orders; exemptions incl. consent orders, family violence/child abuse, urgency, inability to participate", f"{FRA}/family-mediation-dispute-res", D),
        ("Property orders: within 12 months of divorce becoming final; de facto within two years of separation", f"{FRA}/money-property", D),
    ],
)
