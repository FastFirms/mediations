"""Gold Coast hub. Angle: no local FCFCOA registry (nearest Brisbane; Lismore on the NSW side) and families split
across the Tweed Heads / Coolangatta border. Absorbs the useful parts of the four Gold Coast child pages.
Facts checked 2026-12-02 against fcfcoa.gov.au, nsw.gov.au and familyrelationships.gov.au (see sources)."""

D = "2026-12-02"
FRA = "https://www.familyrelationships.gov.au/separation"

PAGE = dict(
    slug="gold-coast-mediation",
    city="Gold Coast",
    state="QLD",
    office=False,
    hero_img="hero-parenting-plan-mediation.jpg",
    title="Mediation Gold Coast | Parenting & Property Mediators",
    desc="No family court registry on the Gold Coast, and plenty of families living across the NSW border. Fixed-fee parenting and property mediation by video.",
    h1="Mediation on the <em>Gold Coast</em>",
    eyebrow="Gold Coast &amp; Tweed · By secure video or booked venue",
    lede=("For separated parents, couples dividing property and local employers from Coomera down to the Tweed. "
          "Fixed fees, a free first consultation, and sessions by secure video or in person at a booked venue."),
    takeaway=("The Gold Coast has no family court registry of its own, so contested cases are handled through "
              "Brisbane. Many families here also straddle the Queensland and New South Wales border. Family law "
              "is federal and applies the same on both sides, but schools, police and even the clocks do not."),
    sections=[
        ("registry", "No local family court registry", """
<p>The Federal Circuit and Family Court of Australia lists nine Queensland registries: Brisbane, Bundaberg,
Cairns, Hervey Bay, Mackay, Maroochydore, Rockhampton, Toowoomba and Townsville. None is on the Gold Coast. For
most families here, a contested parenting or property case runs through Brisbane. Just over the border, the
court&rsquo;s nearest New South Wales registry is at Lismore.</p>
<p>That shapes how people approach a dispute. A court case means hearings, travel up the M1 or time spent on
remote appearances, and a timetable you don&rsquo;t control. Mediation happens wherever you are. Most of our
local sessions run by secure video, and we can book a meeting room when both of you would rather be in person.</p>
<p>Before parenting orders can be sought, attempting family dispute resolution is compulsory, with exemptions
that include family violence or child abuse and urgency. If safety is a concern, start with our page on
<a href="/domestic-violence-and-family-law/">family violence and family law</a>.</p>"""),

        ("border", "Families living across the Tweed border", """
<p>Tweed Heads and Coolangatta run into each other, and plenty of separated parents end up one on each side.
It helps to know what changes at the border and what doesn&rsquo;t.</p>
<ul>
<li><strong>Family law doesn&rsquo;t change.</strong> The <em>Family Law Act 1975</em> is federal. A parenting
plan or consent order works the same in Banora Point as it does in Burleigh Heads.</li>
<li><strong>The clocks do.</strong> New South Wales observes daylight saving and Queensland does not, so for
part of the year the two sides are an hour apart. Write changeover times as &ldquo;Queensland time&rdquo; or
&ldquo;NSW time&rdquo; so nobody waits at the wrong hour.</li>
<li><strong>Schools follow different systems.</strong> Each state sets its own term dates and enrolment rules.
A plan built on &ldquo;the school holidays&rdquo; needs to say which state&rsquo;s holidays.</li>
<li><strong>Police and protection orders are state-based.</strong> If an order is in place or one is being
sought, tell us at intake. It affects whether mediation is suitable and how it is run.</li>
</ul>
<p>We also see relocation questions: one parent wants to move to Brisbane, Byron or interstate for work or
family. These are much easier to work through early, while there is still room to adjust the plan, than after
one parent has already moved.</p>"""),

        ("services", "What we mediate on the Gold Coast", """
<p>Our work here is mostly separation. A typical parenting session covers where the children live and the time
they spend with each parent, school and holiday arrangements including birthdays and special days, changeover
logistics, how parents communicate, and consent for travel and passports. Property sessions cover the home, any
holiday apartments or investment units, superannuation, businesses and debts.</p>
<ul>
<li><a href="/parenting-plan-mediation/">Parenting plan mediation</a> for arrangements that can later become
consent orders.</li>
<li><a href="/property-settlement-mediation/">Property settlement mediation</a>, with disclosure exchanged
before the session.</li>
<li><a href="/divorce-mediation/">Divorce mediation</a> when you want parenting and property dealt with together.</li>
<li><a href="/workplace-mediation/">Workplace mediation</a> for local employers, including hospitality and
tourism businesses where rosters and team conflict overlap.</li>
</ul>
<p>For workplace matters, timing makes the biggest difference. Mediation works best at the grievance stage or
straight after an internal investigation, while people still have to work alongside each other. We meet each
person separately first, then bring them together, and the outcome is a practical agreement about how the team
will operate from here rather than a finding about who was right.</p>"""),

        ("deadlines", "Property and the 12-month clock", """
<p>A divorce order and a property settlement are separate things. You can divorce without having divided
anything, but the time limits then start running. Once a divorce becomes final, you have 12 months to apply for
property orders. De facto couples have two years from the date of separation. After that the court&rsquo;s
permission is needed, and it is not always granted.</p>
<p>Coast property pools often include more than the family home: a unit bought as a holiday let, a boat, or a
small business. Each needs a value both of you accept. A valuer&rsquo;s report or an agreed figure before the
session saves a lot of time on the day.</p>"""),

        ("costs", "Costs compared with going to court", """
<p>Our family fee is fixed, so you know what mediation will cost before you start. Contested court cases are
harder to predict, because legal fees depend on how far the matter goes, and travel to Brisbane adds to that. In
property matters, both sets of fees usually come out of the same pool you are dividing.</p>
<p>Some costs exist either way, such as independent legal advice or a valuation. <a href="/costs-of-going-to-court/">See
what going to court costs</a> for a fuller comparison.</p>"""),

        ("areas", "Where our Gold Coast clients come from", """
<p>Because sessions run online, it doesn&rsquo;t matter much which end of the coast you live at:</p>
<ul>
<li><strong>Northern growth corridor:</strong> Coomera, Pimpama, Ormeau and Helensvale.</li>
<li><strong>Central:</strong> Southport, Surfers Paradise, Broadbeach, Robina and Nerang.</li>
<li><strong>Southern:</strong> Burleigh Heads, Palm Beach, Currumbin and Coolangatta.</li>
<li><strong>Across the border:</strong> Tweed Heads, Banora Point, Kingscliff and the Tweed Valley.</li>
<li><strong>Hinterland:</strong> Tamborine Mountain and the Scenic Rim.</li>
</ul>"""),
    ],
    faqs=[
        ("Is there a family court on the Gold Coast?",
         "No. The Federal Circuit and Family Court of Australia has no Gold Coast registry. Queensland matters from the coast generally go through Brisbane, and the nearest registry on the New South Wales side is Lismore."),
        ("One of us lives in Tweed Heads and the other in Queensland. Which state&rsquo;s law applies?",
         "Family law is federal, so parenting and property are dealt with under the same Act on both sides of the border. State differences still matter in practice: school terms, daylight saving and protection orders are all set by each state."),
        ("Do we have to mediate before applying for parenting orders?",
         "Generally yes. Attempting family dispute resolution is compulsory unless an exemption applies, such as family violence or child abuse, urgency, or one person being unable to take part effectively."),
        ("We&rsquo;re already divorced. Is it too late to settle property?",
         "Not necessarily. You have 12 months from the divorce becoming final to apply for property orders. De facto couples have two years from separation. Outside those limits you need the court&rsquo;s permission."),
        ("How much does family mediation cost?",
         "Family mediation is a fixed fee of $1,500 + GST per person, or $3,000 + GST in total, and the first consultation is free. Reduced-fee Access Mediation starts from $495 + GST per person for eligible participants."),
        ("Can we meet in person rather than online?",
         "Yes. We don&rsquo;t have a Gold Coast office, but we can book a private meeting room when both of you prefer to be in the same building. Many people still choose video so they can take part from home without seeing the other person in a waiting area."),
    ],
    nearby=[("brisbane-mediation", "Mediation in Brisbane"), ("sunshine-coast-mediation", "Sunshine Coast mediation")],
    guides=[("section-60i-certificates", "Section 60I certificates"),
            ("parenting-plan-vs-parenting-order", "Parenting plans and parenting orders"),
            ("how-to-get-ready-for-property-settlement-mediation", "Getting ready for property mediation")],
    area_served=["Gold Coast", "Tweed Heads", "Coolangatta", "Southport", "Coomera", "Robina"],
    sources=[
        ("FCFCOA Queensland registries list (no Gold Coast/Southport): Brisbane, Bundaberg, Cairns, Hervey Bay, Mackay, Maroochydore, Rockhampton, Toowoomba, Townsville", "https://www.fcfcoa.gov.au/court-locations/QLD", D),
        ("FCFCOA lists Lismore as a NSW registry", "https://www.fcfcoa.gov.au/court-locations", D),
        ("NSW observes daylight saving; Queensland does not", "https://www.nsw.gov.au/about-nsw/daylight-saving", D),
        ("FDR compulsory before parenting orders, with exemptions incl. family violence/child abuse, urgency, inability to participate", f"{FRA}/family-mediation-dispute-res", D),
        ("Property orders: within 12 months of divorce becoming final; de facto within two years of separation", f"{FRA}/money-property", D),
    ],
)
