"""Hobart & Tasmania hub (absorbs launceston-mediation, which redirects here). Angle: a state-wide online
model for an island with three family court locations, Bass Strait travel and north/south splits.
Facts checked 2026-12-02 against fcfcoa.gov.au, legalaid.tas.gov.au and spiritoftasmania.com.au."""

D = "2026-12-02"

PAGE = dict(
    slug="hobart-mediation",
    city="Hobart",
    state="TAS",
    office=False,
    hero_img="hero-property-settlement-mediation.jpg",
    title="Mediation Hobart &amp; Tasmania | Family Mediators Online",
    desc="Family mediation for Hobart, Launceston, the north-west and the rest of Tasmania. Fixed fees, sessions by secure video, no Bass Strait travel needed.",
    h1="Mediation in <em>Hobart</em> &amp; Tasmania",
    eyebrow="Hobart, Launceston &amp; the north-west · Online statewide",
    lede=("For separating couples and parents anywhere in Tasmania, from the south to the Tamar Valley and the north-west "
          "coast. Fixed fees, a free first consultation, and every session available by secure video."),
    takeaway=("Tasmania has three family court locations, in the south, the north and the north-west, but families are "
              "often split between them, or across Bass Strait. Mediating online lets a parent in Burnie and a parent in "
              "Kingston negotiate without either making the drive, and the agreement can then be formalised wherever suits."),
    sections=[
        ("local-court", "Three court locations across the state", """
<p>The Federal Circuit and Family Court of Australia lists three Tasmanian
<a href="https://www.fcfcoa.gov.au/court-locations" rel="noopener" target="_blank">court locations</a>: Hobart,
Launceston and Burnie. In practice that means the south, the north and the north-west coast each have somewhere a family
law matter can be heard.</p>
<p>Before a parenting application, parents are generally required to make a genuine effort at family dispute resolution
and file the certificate. Exceptions exist, particularly where there is family violence, child abuse or urgency. If that
is your situation, start with our page on <a href="/domestic-violence-and-family-law/">family violence and family law</a>
and get legal advice first.</p>
<p>For property, there is no certificate requirement. The court still expects disclosure and a real attempt to settle,
and an agreement reached at mediation can be turned into consent orders by your lawyer.</p>"""),

        ("north-south", "When you live at opposite ends of the island", """
<p>Many separations here involve one person in the south and the other in the north, often because someone moved back
to family after the relationship ended. The Midland Highway between the two is a familiar drive, but asking someone to
make it for a tense meeting, and then again for the follow-up, slows everything down.</p>
<p>The same is true for the north-west. A parent in Devonport, Ulverstone or Burnie may have a long round trip to
either city. With video mediation, each person joins from home or from their lawyer&rsquo;s office. Parenting plans
that span the state also need practical detail: where changeovers happen, how driving is shared, and what happens in
school holidays when the distance makes midweek time impractical.</p>"""),

        ("bass-strait", "Bass Strait and interstate families", """
<p>Some Tasmanian families have one parent on the mainland. The Spirit of Tasmania runs between Devonport and Geelong,
and flights connect both Hobart and Launceston to the mainland, so arrangements often turn on travel costs, school
terms and who accompanies younger children.</p>
<p>Mediation is a good place to work those questions out, because it can cover things a court order rarely spells out:
which parent books and pays for travel, how much notice is given, and how video contact works between visits. If the
other parent lives in Victoria, our <a href="/geelong-mediation/">Geelong page</a> covers that side of the arrangement.</p>"""),

        ("services", "What we mediate in Tasmania", """
<p>Our Tasmanian work is mainly separation and family property:</p>
<ul>
<li><strong>Parenting arrangements</strong>, from a simple parenting plan to detailed long-distance schedules. See our
<a href="/parenting-plans-guide/">parenting plans guide</a>.</li>
<li><strong>Property settlement</strong>, including the home, super, farm and orchard land, and small businesses. Our
<a href="/property-settlement-mediation-guide/">property mediation guide</a> walks through disclosure and valuations.</li>
<li><strong>Estate disputes</strong> between siblings and family members, through our
<a href="/estate-dispute-mediation/">estate dispute mediation</a> service.</li>
<li><strong>Workplace and business disputes</strong>, through <a href="/workplace-mediation/">workplace</a> and
<a href="/commercial-mediation/">commercial</a> mediation, usually by video.</li>
</ul>"""),

        ("free-options", "Legal aid and other options in Tasmania", """
<p>Tasmania Legal Aid runs its own
<a href="https://www.legalaid.tas.gov.au/family-dispute-resolution-fdr/" rel="noopener" target="_blank">family dispute resolution conferences</a>
from its Hobart and Launceston offices. They cover parenting, property and financial matters, run for about three hours
and are held on weekdays. If you are eligible for legal aid, that service may suit you well.</p>
<p>A private mediator suits people who are not eligible, who want sessions online rather than at an office, or who need
times outside standard weekday hours. Neither path is better in itself. The right one is whichever gets both of you
to the table soonest and safely.</p>"""),

        ("costs", "Fixed fees and what else you may pay", """
<p>Our family fee is fixed and agreed before the first session. There is no charge for travel because there is no
travel. You may still choose to pay a lawyer for advice before and after, or a valuer for a property or business.</p>
<p>The alternative is often months of correspondence between lawyers, or a contested case that can take a long time to
reach a hearing. Our page on <a href="/costs-of-going-to-court/">the cost of going to court</a> explains why legal costs
are so hard to predict.</p>"""),

        ("areas", "Where our Tasmanian clients live", """
<p>We don&rsquo;t have a Tasmanian office. Every session runs by secure video, with in-person meetings available at our
mainland offices for anyone travelling. Families we work with come from:</p>
<ul>
<li><strong>The south:</strong> Sandy Bay, Glenorchy, Kingston, Clarence, Sorell, the Huon Valley and the Derwent Valley.</li>
<li><strong>The north:</strong> Launceston, the Tamar Valley, Legana, Longford and Scottsdale.</li>
<li><strong>The north-west and west:</strong> Devonport, Ulverstone, Burnie, Wynyard, Smithton and Queenstown.</li>
<li><strong>The east coast:</strong> St Helens, Swansea and Triabunna.</li>
</ul>"""),
    ],
    faqs=[
        ("Where are the family courts in Tasmania?",
         "The Federal Circuit and Family Court of Australia lists Hobart, Launceston and Burnie as its Tasmanian court locations. Mediation does not depend on any of them, and most families settle without filing."),
        ("We live in Launceston. Can we still use you?",
         "Yes. Launceston and the Tamar Valley are covered by this service. Sessions run by secure video, so it makes no difference whether you live in the north, the south or the north-west."),
        ("One of us lives in Hobart and the other in Burnie. How does that work?",
         "Each of you joins by video from home or from your lawyer&rsquo;s office. The parenting plan can then deal with changeover points, shared driving and school holidays, which matter more when you live hours apart."),
        ("Is Tasmania Legal Aid&rsquo;s mediation an alternative?",
         "It can be. Tasmania Legal Aid runs family dispute resolution conferences of about three hours from its Hobart and Launceston offices on weekdays. Eligibility for legal aid applies. A private mediator is an option if you are not eligible or need online or out-of-hours sessions."),
        ("Can we mediate if one parent lives on the mainland?",
         "Yes. Video sessions work across Bass Strait, and the agreement can cover who pays for ferry or flight travel and how children travel between homes."),
        ("How much does family mediation cost?",
         "A fixed fee of $1,500 + GST per person, or $3,000 + GST in total, with a free first consultation. Reduced-fee Access Mediation starts from $495 + GST per person for eligible participants."),
    ],
    nearby=[("melbourne-mediation", "Mediation in Melbourne"), ("geelong-mediation", "Mediation in Geelong")],
    guides=[("parenting-plans-guide", "Parenting plans guide"),
            ("property-settlement-mediation-guide", "Property settlement mediation guide"),
            ("section-60i-certificate-guide", "Section 60I certificates")],
    area_served=["Hobart", "Tasmania", "Launceston", "Devonport", "Burnie", "Kingston", "Glenorchy", "Tamar Valley"],
    sources=[
        ("FCFCOA Tasmanian court locations: Hobart, Launceston, Burnie", "https://www.fcfcoa.gov.au/court-locations", D),
        ("Tasmania Legal Aid FDR conferences: parenting, property and financial; about 3 hours; from Hobart and Launceston offices; weekdays", "https://www.legalaid.tas.gov.au/family-dispute-resolution-fdr/", D),
        ("Spirit of Tasmania sails Devonport to Geelong", "https://www.spiritoftasmania.com.au/", D),
    ],
)
