"""gen_blog_batch44.py: two new cornerstones.
1. grey-divorce-australia
2. short-marriage-property-settlement-australia
Based on the Family Law Act 1975 (as amended, including the Family Law Amendment
Act 2024 property reforms commenced 10 June 2025), Services Australia and ATO
guidance, and ABS divorce statistics. General information, not legal advice."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from gen_blog import post, key_takeaway, inline_cta, callout
from authority_sources import cite

# ─────────────────────────────────────────────────────────────────────────────
# 1. Grey divorce in Australia (separating over 50)
# ─────────────────────────────────────────────────────────────────────────────
body1 = (
  key_takeaway("Separating after 50 is mostly about retirement security: superannuation is often "
               "the largest asset, there is less time to rebuild, and Age Pension, housing and "
               "estate plans are all affected. The law is the same as for younger couples, but "
               "future needs, spousal maintenance and super splitting carry far more weight — "
               "which is why a carefully prepared mediation usually produces a better result "
               "than years of litigation.")
  + f"""
<h2 id="what-is-grey-divorce">What is grey divorce?</h2>
<p>"Grey divorce" is the informal term for couples separating later in life — usually over 50, often after a long marriage and once the children have grown up. It is not a separate legal category. The same {cite('family_law_act')} rules apply whether you were married for five years or forty. What changes is the practical picture: more assets accumulated over decades, much of it locked in superannuation, and far less time left in the workforce to recover financially.</p>
<p>Later-life separation is no longer unusual. Data from the {cite('abs_divorce')} shows the median age at divorce has crept up into the mid-to-late forties, and a meaningful share of divorces now end marriages of 20 years or more. Many people in this group did not expect to be negotiating a property settlement in their fifties or sixties — and few planned their retirement around it.</p>
<p>Because the stakes are so tied to retirement, the decisions made in the first year of separation matter enormously. A rushed or adversarial process can consume the savings both of you are relying on to live.</p>
"""
  + inline_cta("Separating later in life? A mediator can help you protect the retirement you have both built.")
  + f"""
<h2 id="how-property-is-divided">How property is divided after a long marriage</h2>
<p>Australian courts follow a structured approach, now written directly into the Act by the reforms that commenced in June 2025: identify the property pool, assess each person's contributions, consider current and future circumstances, then check the overall result is just and equitable. You can read more about each step in our guide to <a href="/property-settlement-after-separation/">property settlement after separation</a>.</p>
<p>In a long marriage, contributions tend to even out. Decades of one person earning while the other raised children and ran the household are generally treated as contributions of equal value. Initial contributions — what each person brought in at the start — usually fade in significance after 20 or 30 years, unless they were very large.</p>
<p>Where long marriages differ most is the <strong>future needs</strong> step. Age, health, earning capacity and the ability to rebuild super all count. A 58-year-old who left the workforce for 20 years and has a modest super balance may receive an adjustment in their favour to reflect the reality that they cannot catch up. The {cite('aifs')} has long documented the gap in retirement savings between men and women, and it frequently shapes later-life settlements.</p>
<figure class="tbl"><table><caption>How the property factors typically play out: younger vs later-life separation</caption>
  <thead><tr><th>Factor</th><th>Separating in your 30s</th><th>Separating over 50</th></tr></thead>
  <tbody>
    <tr><td>Biggest asset</td><td>Often the family home (with a large mortgage)</td><td>Often superannuation, then the home (frequently mortgage-free)</td></tr>
    <tr><td>Initial contributions</td><td>Can still carry real weight</td><td>Usually diluted by decades of joint contributions</td></tr>
    <tr><td>Future earning capacity</td><td>Decades left to rebuild</td><td>Limited time; health and age matter more</td></tr>
    <tr><td>Spousal maintenance</td><td>Less common, usually short-term</td><td>More likely, sometimes longer-term</td></tr>
    <tr><td>Centrelink interaction</td><td>Family Tax Benefit, parenting payments</td><td>Age Pension assets and income tests</td></tr>
    <tr><td>Estate planning</td><td>Often overlooked</td><td>Critical — wills, nominations, adult children</td></tr>
  </tbody>
</table></figure>
"""
  + inline_cta("Not sure how decades of contributions will be weighed? Talk through your situation with an experienced family mediator.")
  + f"""
<h2 id="superannuation">Superannuation: often the largest asset</h2>
<p>Superannuation is treated as property for family law purposes, even though it is held in trust and usually cannot be accessed until retirement. Super can be split by agreement (through consent orders or a binding financial agreement) or by court order. A split does not hand you cash — it creates a separate super interest in your name, which stays preserved until you meet a condition of release such as reaching preservation age (now 60) and retiring.</p>
<p>For people over 50, timing and type of fund matter. Accumulation accounts are relatively simple to value. Defined benefit schemes — common for long-serving public servants, police, teachers and defence personnel — need a formal valuation under the family law super regulations and can be worth far more than the statement balance suggests. If either of you is already drawing a pension from super, the split works differently again.</p>
<p>Super can also be traded off against other assets. One person may keep more of their super while the other keeps the house. That flexibility is valuable, but it is also where mistakes happen: a dollar of super is not the same as a dollar of home equity once tax, access age and investment risk are considered. Our guide to <a href="/superannuation-and-divorce/">superannuation and divorce</a> goes deeper, and independent financial advice is strongly recommended before you agree to a super trade-off.</p>
"""
  + inline_cta("Super is too important to split by guesswork. Mediation gives you time to get valuations and advice before you commit.")
  + f"""
<h2 id="age-pension-centrelink">Age Pension and Centrelink</h2>
<p>A property settlement can change your eligibility for the Age Pension, which is currently payable from age 67. Services Australia applies an assets test and an income test, and assessment switches from couple rates to single rates once you are recognised as separated (including separated under one roof).</p>
<p>That shift can work in your favour: single-rate thresholds may mean one or both of you qualify for a part pension you could not get as a couple. But the way assets are divided matters. Super in accumulation phase is generally exempt from the test until you reach Age Pension age, whereas cash and investment property count immediately. Gifting assets to adult children to reduce your assessable assets is caught by the deprivation rules — gifts above $10,000 in a financial year (or $30,000 over five years) continue to be counted.</p>
<p>Good settlements are designed with these rules in mind. Our guide to <a href="/centrelink-after-separation/">Centrelink after separation</a> explains how to tell Services Australia about your change in circumstances and what to expect.</p>
<figure class="tbl"><table><caption>Key ages and time limits for later-life separation</caption>
  <thead><tr><th>Rule</th><th>Age or deadline</th><th>Why it matters</th></tr></thead>
  <tbody>
    <tr><td>Super preservation age</td><td>60 (for anyone born after 30 June 1964)</td><td>Split super generally stays locked until this age and retirement</td></tr>
    <tr><td>Age Pension age</td><td>67</td><td>Assets and income tests apply to the settlement outcome</td></tr>
    <tr><td>Property claim (married)</td><td>12 months after divorce becomes final</td><td>After this you need the court's permission to apply</td></tr>
    <tr><td>Property claim (de facto)</td><td>2 years after separation</td><td>Same — late claims need leave of the court</td></tr>
    <tr><td>Divorce application</td><td>After 12 months' separation</td><td>Divorce does not divide property — that is a separate process</td></tr>
  </tbody>
</table></figure>
"""
  + inline_cta("Want a settlement that works with the Age Pension rules, not against them? Book a free consultation.")
  + """
<h2 id="spousal-maintenance">Spousal maintenance after a long marriage</h2>
<p>Spousal maintenance is separate from property settlement. It is payable where one person cannot adequately support themselves and the other has the capacity to pay. After a long marriage — especially where one person was out of the workforce for many years, has health issues, or is close to retirement with little super — maintenance claims are more common and can last longer than they do for younger couples.</p>
<p>Maintenance can be periodic payments, a lump sum, or folded into the property split (for example, a larger share of assets in exchange for no ongoing payments). Many later-life couples prefer a clean break so they are not financially tied to each other into their seventies. Mediation is an ideal place to explore which structure suits both of you. See our <a href="/spousal-maintenance-guide/">spousal maintenance guide</a> for how claims are assessed.</p>
"""
  + inline_cta("Prefer a clean financial break? A mediator can help you weigh lump sums, property adjustments and ongoing support.")
  + f"""
<h2 id="home-and-housing">The family home and housing in retirement</h2>
<p>For many couples over 50, the home is mortgage-free and carries deep emotional weight. Common options include selling and dividing the proceeds, one person buying the other out, or one person keeping the home in exchange for a smaller share of super. Each has consequences. Keeping the home can leave you asset-rich but cash-poor in retirement; selling may mean neither of you can buy in the same area.</p>
<p>Lenders are more cautious with older borrowers, so refinancing to buy out a former partner can be harder after 55. Before agreeing to keep the home, check that you can genuinely afford rates, insurance and maintenance on a single income or pension. Our guide to <a href="/buying-out-your-ex-family-home-australia/">buying out your ex</a> covers the mechanics, and {cite('moneysmart_separation')} has practical budgeting tools for separated people.</p>
"""
  + inline_cta("Torn about the family home? Mediation lets you test each option against your real retirement budget.")
  + f"""
<h2 id="wills-and-estate-planning">Wills, super nominations and adult children</h2>
<p>Estate planning is where later-life separations most often go wrong. In most states, divorce revokes gifts to a former spouse in a will — but <strong>separation alone does not</strong>. If you die after separating but before divorcing, your old will may still leave everything to your former partner. Update your will as soon as you separate.</p>
<p>Superannuation is not automatically covered by your will. A binding death benefit nomination in favour of your spouse generally survives separation and even divorce unless you change it. The {cite('ato_death_benefits')} explains how death benefits are paid and taxed. Review every nomination, life insurance policy and enduring power of attorney.</p>
<p>Adult children are often caught in the middle. They may be worried about their inheritance, asked to take sides, or living at home. Keeping them informed without involving them in the negotiation is usually the healthiest approach — and it is one reason many families prefer the privacy of mediation over a public court process.</p>
"""
  + inline_cta("Separating with adult children in the picture? We help families reach agreements that keep relationships intact.")
  + f"""
<h2 id="why-mediation">Why mediation suits later-life separation</h2>
<p>Court has its place — but rarely the best place to start, and especially not after 50. Contested property litigation can cost each person $30,000 to $100,000 or more and take two years or longer. Every dollar spent on legal fees is a dollar that will not fund your retirement, and every year of delay is a year you cannot plan.</p>
<p>Mediation lets you control the timeline, bring in your financial adviser and accountant, obtain proper super valuations, and design a settlement around pension rules and housing — things a court order rarely does with the same care. Many of our mediators are experienced family lawyers, and we encourage each person to get independent legal advice before finalising anything. Once you agree, your settlement can be formalised as <a href="/consent-orders-explained/">consent orders</a> filed with the {cite('fcfcoa_consent_orders')}.</p>
<p>Mediation is not right for everyone. If there is family violence, elder abuse, or serious concerns about financial control or capacity, specialist support and legal advice come first. Call 000 in an emergency, or 1800RESPECT (1800 737 732) for confidential support. Our <a href="/domestic-violence-and-family-law/">family violence guide</a> explains the exemptions that apply.</p>
"""
  + inline_cta("Ready to plan your next chapter without court? Book a free consultation with Mediations Australia.")
)

qa1 = [
  ("What is grey divorce?",
   "Grey divorce is the informal term for couples separating later in life, usually over 50 and often after a long marriage. The same Family Law Act rules apply, but superannuation, retirement income, the Age Pension and estate planning become central issues."),
  ("Is property split 50/50 after a long marriage?",
   "There is no automatic 50/50 rule in Australia. After a long marriage contributions are often treated as roughly equal, but the final split can be adjusted for future needs such as age, health, earning capacity and super balances."),
  ("Can I get my ex's super when we separate over 50?",
   "Super is treated as property and can be split by agreement or court order. A split creates a separate super interest in your name, which generally stays preserved until you reach preservation age (60) and meet a condition of release."),
  ("Will a property settlement affect my Age Pension?",
   "It can. Services Australia assesses your assets and income at single rates after separation. How assets are divided — cash, property or super — affects eligibility, so it is worth designing the settlement with the pension rules in mind."),
  ("Does separation cancel my will?",
   "No. In most states divorce revokes gifts to a former spouse, but separation alone does not. Update your will and review your super death benefit nominations as soon as you separate."),
  ("Is mediation a good option for separating after 50?",
   "For most couples, yes. Mediation is faster and far cheaper than litigation, preserves retirement savings, and allows financial advisers and super valuations to be built into the agreement. It is not appropriate where there is family violence or elder abuse."),
]

post(
  "grey-divorce-australia",
  "Grey Divorce in Australia: Separating Over 50",
  "Separating after 50? How super, the Age Pension, the family home, spousal maintenance and wills are handled in a later-life divorce in Australia.",
  "Property",
  "Grey divorce in Australia <em>after 50</em>",
  "Separating later in life brings different stakes: superannuation, retirement income, the Age Pension and estate plans. This guide explains how the law treats long marriages and how to protect your retirement without court.",
  [("what-is-grey-divorce", "What is grey divorce?"),
   ("how-property-is-divided", "Property after a long marriage"),
   ("superannuation", "Superannuation"),
   ("age-pension-centrelink", "Age Pension and Centrelink"),
   ("spousal-maintenance", "Spousal maintenance"),
   ("home-and-housing", "The family home"),
   ("wills-and-estate-planning", "Wills and estate planning"),
   ("why-mediation", "Why mediation suits later life")],
  body1, qa1,
  [("superannuation-and-divorce", "Superannuation and Divorce"),
   ("spousal-maintenance-guide", "Spousal Maintenance Guide"),
   ("centrelink-after-separation", "Centrelink After Separation"),
   ("buying-out-your-ex-family-home-australia", "Buying Out Your Ex"),
   ("property-settlement-mediation-guide", "Property Settlement Mediation"),
   ("what-is-in-the-property-pool", "What Is in the Property Pool?")],
  read_min=10,
)

# ─────────────────────────────────────────────────────────────────────────────
# 2. Property settlement after a short marriage
# ─────────────────────────────────────────────────────────────────────────────
body2 = (
  key_takeaway("There is no automatic 50/50 split after a short marriage in Australia. Where a "
               "marriage or de facto relationship lasted only a few years — especially without "
               "children — courts often focus on what each person brought in, which can mean "
               "each party leaves with something close to what they started with. Every case "
               "still turns on contributions, future needs and whether any change is just and "
               "equitable.")
  + f"""
<h2 id="no-minimum-length">Is there a minimum length for a property claim?</h2>
<p>For married couples, no. Under the {cite('family_law_act')} you can seek a property settlement after any marriage, however brief. What a short marriage changes is not <em>whether</em> you can make a claim, but how the court is likely to weigh each person's contributions.</p>
<p>De facto couples are different. To bring a property claim you generally need to show at least one of the following: the relationship lasted at least two years in total; there is a child of the relationship; one person made substantial contributions and serious injustice would result if no order were made; or the relationship was registered under a state or territory scheme. Our <a href="/de-facto-relationships-guide/">de facto relationships guide</a> explains how the court decides whether a de facto relationship existed at all.</p>
<p>Married for less than two years and wanting a divorce? You must either attend counselling with a family counsellor and file a certificate, or obtain the court's permission before applying. Divorce itself, however, never divides property — that is always a separate step.</p>
"""
  + inline_cta("Unsure whether your relationship was long enough to make a claim? Talk it through with a family mediator.")
  + f"""
<h2 id="how-courts-approach">How courts approach short relationships</h2>
<p>The property process follows the same steps as any other case: identify the property pool, assess contributions, consider each person's current and future circumstances, and check the result is just and equitable. Since June 2025 these steps are set out directly in the Act. The High Court has also made clear that the court must first be satisfied it is just and equitable to make <em>any</em> order at all — a threshold that can matter in short relationships where finances were kept largely separate.</p>
<p>In a long relationship, each person's contributions blend together over time. In a short one, they often do not. The court frequently starts by looking at what each person brought into the relationship and what has changed since. If one person owned a home outright before moving in and the relationship ended two years later, it is common for most of that asset to remain with them.</p>
<p>This is sometimes described as restoring each person to their starting position. It is a useful way to think about short relationships, but it is not a rule — direct financial contributions during the relationship, homemaker contributions, care of children and future needs can all shift the outcome.</p>
"""
  + inline_cta("Want to understand how your contributions will be weighed? Book a free consultation.")
  + f"""
<h2 id="contributions">What counts as a contribution</h2>
<p>Contributions are broader than money. The court considers financial contributions (income, savings, property brought in, inheritances and gifts), non-financial contributions (renovations, managing a business, improving property), and contributions to the welfare of the family as homemaker and parent. The 2025 reforms also require the court to consider the economic effects of any family violence on a person's ability to contribute.</p>
<p>In a short relationship, the timing of each contribution matters a great deal. A large deposit paid by one person at the start, or an inheritance received during the relationship, can dominate the analysis. Our guide to <a href="/inheritance-in-property-settlement-australia/">inheritance in property settlement</a> explains how gifts and inheritances are treated.</p>
<figure class="tbl"><table><caption>How common contributions are often treated in short vs long relationships</caption>
  <thead><tr><th>Contribution</th><th>Short relationship (under ~5 years)</th><th>Long relationship (15+ years)</th></tr></thead>
  <tbody>
    <tr><td>Property owned before the relationship</td><td>Usually carries significant weight</td><td>Often diluted over time</td></tr>
    <tr><td>House deposit paid by one person</td><td>Often credited to that person</td><td>Usually absorbed into joint contributions</td></tr>
    <tr><td>Inheritance received during the relationship</td><td>Often kept largely with the recipient</td><td>Depends on timing and how it was used</td></tr>
    <tr><td>Wedding gifts</td><td>May be traced to the family who gave them</td><td>Usually treated as joint property</td></tr>
    <tr><td>Homemaker and parenting contributions</td><td>Recognised, but over a shorter period</td><td>Commonly weighted equally with earnings</td></tr>
    <tr><td>Future needs (children, health, income)</td><td>Can still justify a meaningful adjustment</td><td>Often a major adjustment factor</td></tr>
  </tbody>
</table></figure>
"""
  + inline_cta("Brought a home or a large deposit into the relationship? A mediator can help you negotiate a fair recognition of it.")
  + """
<h2 id="children-change-everything">When a child changes the picture</h2>
<p>A short relationship with a young child is a very different case from a short relationship without children. The parent with primary care of a baby or toddler often has reduced earning capacity for years and significant future needs. The court can make a substantial adjustment for this, even where that parent brought in fewer assets.</p>
<p>The 2025 reforms also direct the court to consider the need to provide housing for children under 18. In practice this can mean the primary carer receives a larger share of the pool, or keeps the home, even after only a few years together. Child support is assessed separately by Services Australia and sits alongside — not inside — the property settlement. Our <a href="/parenting-arrangements-for-babies-australia/">parenting arrangements for babies</a> guide covers the parenting side.</p>
"""
  + inline_cta("Separating with a young child after a short relationship? We can help with parenting and property in one process.")
  + f"""
<h2 id="common-scenarios">Common short-marriage scenarios</h2>
<p>Every case is different, but these patterns come up again and again in mediation:</p>
<ul>
  <li><strong>One person owned the home, the other moved in.</strong> The owner often retains most of the equity they brought in, with the other person receiving some share of any increase in value and recognition of what they paid toward the mortgage or renovations.</li>
  <li><strong>Both contributed to a deposit unequally.</strong> Each person's starting contribution is commonly traced and credited, with growth shared according to contributions during the relationship.</li>
  <li><strong>Finances were kept entirely separate.</strong> The court may find it is not just and equitable to change ownership at all — each person keeps what is in their own name.</li>
  <li><strong>A large inheritance or windfall arrived mid-relationship.</strong> In a short relationship it is often kept largely with the person who received it, particularly if it was not mixed with joint funds.</li>
  <li><strong>Super grew during the relationship.</strong> The growth in super during the relationship may be shared; super accumulated before is more likely to be left with its owner.</li>
</ul>
<p>Getting accurate figures is essential. Both people have a duty to provide full and frank financial disclosure, and the {cite('fcfcoa_disclosure')} sets out what must be exchanged.</p>
"""
  + inline_cta("Recognise your situation in one of these scenarios? Mediation can turn it into a written agreement quickly.")
  + f"""
<h2 id="time-limits">Time limits you must not miss</h2>
<p>Short relationships often end with each person wanting to move on quickly — and that is exactly when deadlines get missed. If you were married, you have <strong>12 months from the date your divorce becomes final</strong> to start property proceedings. If you were in a de facto relationship, you have <strong>two years from separation</strong>. After that you need the court's permission, which is not guaranteed.</p>
<figure class="tbl"><table><caption>Key thresholds and time limits</caption>
  <thead><tr><th>Situation</th><th>Rule</th></tr></thead>
  <tbody>
    <tr><td>Married, any length</td><td>Property claim available; 12 months after divorce is final</td></tr>
    <tr><td>De facto, 2+ years</td><td>Property claim available; 2 years after separation</td></tr>
    <tr><td>De facto, under 2 years</td><td>Only with a child, substantial contributions or a registered relationship</td></tr>
    <tr><td>Married under 2 years, seeking divorce</td><td>Counselling certificate or court permission required</td></tr>
    <tr><td>Divorce application</td><td>12 months' separation required in all cases</td></tr>
  </tbody>
</table></figure>
<p>An informal agreement is not enough to protect you. Formalise what you agree as consent orders or a binding financial agreement — our guide to <a href="/consent-orders-explained/">consent orders</a> explains how, and the {cite('fcfcoa_consent_orders')} publishes the forms.</p>
"""
  + inline_cta("Close to a property deadline? Mediation can move faster than you might think.")
  + f"""
<h2 id="why-mediation">Why mediation suits short relationships</h2>
<p>Short relationships usually involve smaller, simpler property pools — and that makes the cost of litigation even harder to justify. Spending $30,000 or more each on lawyers to argue over a pool of a few hundred thousand dollars rarely makes sense. Court has its place, but it is rarely the best place to start.</p>
<p>A property mediation for a short relationship can often be completed in a single session once disclosure is done, typically costing a fraction of litigation. You keep control of the outcome, can agree on practical details like who keeps the car or the furniture, and can be finished within weeks rather than years. Many of our mediators are experienced family lawyers, and we recommend each person obtains independent legal advice before signing. If you cannot afford private mediation, a government-funded {cite('frc')} may be able to help.</p>
<p>Mediation is not appropriate where there is family violence or a safety risk. In an emergency call 000, or contact 1800RESPECT on 1800 737 732. Our <a href="/domestic-violence-and-family-law/">family violence guide</a> explains the alternatives.</p>
"""
  + inline_cta("Want a quick, fair property agreement after a short relationship? Book a free consultation with Mediations Australia.")
)

qa2 = [
  ("Is property split 50/50 after a short marriage?",
   "No. There is no automatic 50/50 rule in Australia. After a short marriage, especially without children, courts often give significant weight to what each person brought in, which can mean each person leaves with close to what they started with."),
  ("Can I make a property claim if we were only married a year?",
   "Yes. Married couples can seek a property settlement after any length of marriage. The length affects how contributions are weighed, not whether you can make a claim. You must apply within 12 months of the divorce becoming final."),
  ("What if we were de facto for less than two years?",
   "You can usually only make a property claim if there is a child of the relationship, one person made substantial contributions and serious injustice would result otherwise, or the relationship was registered under state or territory law."),
  ("Does my ex get half the house I owned before we married?",
   "Not automatically. In a short relationship, property one person owned beforehand often stays largely with that person, though the other may receive a share of any growth and recognition of mortgage payments or renovations they contributed."),
  ("How long do I have to settle property after a short marriage?",
   "Married couples have 12 months from the date the divorce becomes final. De facto couples have two years from separation. After those deadlines you need the court's permission to apply."),
]

post(
  "short-marriage-property-settlement-australia",
  "Property Settlement After a Short Marriage",
  "How property is divided after a short marriage or de facto relationship in Australia — contributions, the 2-year de facto rule, time limits and mediation.",
  "Property",
  "Property settlement after a <em>short marriage</em>",
  "A short marriage or de facto relationship does not mean an automatic 50/50 split. This guide explains how courts weigh contributions in brief relationships, the de facto two-year rule, time limits, and how to settle without court.",
  [("no-minimum-length", "Is there a minimum length?"),
   ("how-courts-approach", "How courts approach short relationships"),
   ("contributions", "What counts as a contribution"),
   ("children-change-everything", "When a child changes the picture"),
   ("common-scenarios", "Common scenarios"),
   ("time-limits", "Time limits"),
   ("why-mediation", "Why mediation suits short relationships")],
  body2, qa2,
  [("property-settlement-after-separation", "Property Settlement After Separation"),
   ("de-facto-relationships-guide", "De Facto Relationships Guide"),
   ("inheritance-in-property-settlement-australia", "Inheritance in Property Settlement"),
   ("what-is-in-the-property-pool", "What Is in the Property Pool?"),
   ("binding-financial-agreements-guide", "Binding Financial Agreements"),
   ("consent-orders-explained", "Consent Orders Explained")],
  read_min=9,
)
