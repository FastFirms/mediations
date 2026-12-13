"""gen_blog_batch46.py: two new cornerstones.
1. family-violence-property-settlement-australia
2. changing-childs-surname-after-separation-australia
Based on the Family Law Act 1975 (as amended by the Family Law Amendment
Act 2024), FCFCOA guidance, and state births, deaths and marriages practice.
General information, not legal advice."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from gen_blog import post, key_takeaway, inline_cta, callout
from authority_sources import cite

# ─────────────────────────────────────────────────────────────────────────────
# 1. Family violence and property settlement in Australia
# ─────────────────────────────────────────────────────────────────────────────
body1 = (
  key_takeaway("Yes — family violence can affect a property settlement in Australia. Since "
               "10 June 2025 the Family Law Act expressly requires the court to consider the "
               "effect of family violence (including economic and financial abuse) on each "
               "party's contributions and on their future needs. It is not a penalty or a "
               "compensation claim, but where violence made it significantly harder for one "
               "person to contribute, or has left them with ongoing needs, their share of the "
               "property pool can be adjusted.")
  + f"""
<h2 id="does-violence-affect-property">Does family violence affect property settlement?</h2>
<p>For many years the answer was "sometimes, and only in narrow cases". Property settlement in Australia has never been about punishing bad behaviour — the court divides property according to what each person contributed and what each person will need in future, not according to who was at fault for the separation.</p>
<p>That remains true. But the law now recognises something that separated people affected by violence have long said: abuse during a relationship can make it far harder to contribute, and far harder to rebuild afterwards. Under the {cite('family_law_act')}, as amended by the Family Law Amendment Act 2024, the court must now consider the effect of family violence when it assesses both contributions and future needs.</p>
<p>The definition of family violence in the Act is broad. It covers physical and sexual violence, threats, coercive control, and conduct that is economically or financially abusive — for example, unreasonably withholding money for household expenses, controlling all access to bank accounts, or preventing a partner from working or studying.</p>
"""
  + inline_cta("Worried about how past abuse affects your property settlement? Talk to us confidentially about safe options.")
  + f"""
<h2 id="kennon-principle">The Kennon principle and the 2025 changes</h2>
<p>Before 2025, the main pathway was a case called <em>Kennon v Kennon</em> (1997). The Full Court held that where violence during the relationship had a significant adverse impact on a party's contributions — making them significantly more arduous than they should have been — that could be reflected in the assessment of contributions. Courts applied the principle cautiously, and many people were told their circumstances did not qualify.</p>
<p>The Family Law Amendment Act 2024 codified and extended that approach. From 10 June 2025, the Act lists the effect of family violence as a factor the court must take into account, both in assessing contributions and in assessing current and future circumstances. The same reforms also wrote in the duty of full and frank disclosure, the issue of wastage, and the housing needs of children. Our overview of the <a href="/changes-to-family-law-act-2025/">2025 Family Law Act changes</a> explains the wider package.</p>
<figure class="tbl"><table><caption>Family violence in property settlement: before and after June 2025</caption>
  <thead><tr><th>Issue</th><th>Before 10 June 2025</th><th>From 10 June 2025</th></tr></thead>
  <tbody>
    <tr><td>Legal basis</td><td>Case law (<em>Kennon</em> principle)</td><td>Written into the Family Law Act</td></tr>
    <tr><td>Contributions</td><td>Adjustment only if violence made contributions significantly more arduous</td><td>Effect of family violence is an express factor in assessing contributions</td></tr>
    <tr><td>Future needs</td><td>Considered indirectly via health and earning capacity</td><td>Effect of family violence is an express factor in current and future circumstances</td></tr>
    <tr><td>Economic abuse</td><td>Recognised in definition, rarely central in property cases</td><td>Expressly relevant — financial control and withholding can be weighed</td></tr>
    <tr><td>Purpose</td><td>Not compensation</td><td>Still not compensation — damages claims remain a separate civil matter</td></tr>
  </tbody>
</table></figure>
"""
  + inline_cta("Not sure whether the 2025 changes apply to your matter? Book a free consultation to understand where you stand.")
  + f"""
<h2 id="contributions">How violence affects the contributions assessment</h2>
<p>Contributions include financial contributions (income, savings, assets brought into the relationship), non-financial contributions (renovating, managing the home) and contributions as a homemaker and parent. If one person was subjected to violence, the same contributions may have come at a far greater personal cost.</p>
<p>A parent who raised young children while living with abuse, or who kept working while being controlled and intimidated, may have contributed under conditions that made every task harder. The court can now give weight to that. In practice, adjustments are usually measured in percentage points rather than dramatic swings, and they depend heavily on evidence of the impact — not just the fact that violence occurred.</p>
<p>The same applies where one person's conduct reduced the pool — for example, gambling away savings or deliberately destroying property. That conduct may also be treated as wastage and added back notionally. Our guide to <a href="/what-is-in-the-property-pool/">what is in the property pool</a> explains how the pool is identified first.</p>
"""
  + inline_cta("Need help identifying the full property pool before negotiations start? Our property mediators can guide the process.")
  + f"""
<h2 id="future-needs">How violence affects future needs</h2>
<p>The second limb looks forward. The court considers each person's age, health, earning capacity, care of children and financial resources. Family violence can affect every one of these. A person living with trauma, a physical injury, or a career that was deliberately interrupted may need a larger share to rebuild.</p>
<p>Where children are involved, the new factor about the housing needs of children often sits alongside this. If the primary carer of the children has also experienced violence, both factors may point the same way. Under the reforms, the {cite('fcfcoa_safety_risk')} framework that guides children's matters also informs how the court approaches safety and risk more broadly.</p>
"""
  + callout("This is not a damages claim",
            "A family law property adjustment recognises the effect of violence on contributions and needs. "
            "It is not compensation for the harm itself. Separate civil claims for personal injury may be "
            "possible in some cases — get independent legal advice about both.")
  + inline_cta("Thinking about your future needs after separation? A mediator can help structure a settlement that reflects them.")
  + f"""
<h2 id="evidence">What evidence helps</h2>
<p>Because the focus is on the <strong>effect</strong> of the violence, evidence matters. The court needs to understand what happened and how it changed your ability to contribute or your circumstances now. Useful material often includes:</p>
<ul>
  <li>Protection orders (AVO, IVO, DVO or similar) and police reports.</li>
  <li>Medical, psychological or counselling records describing injuries or trauma.</li>
  <li>Bank statements showing financial control — for example, all income paid into an account you could not access.</li>
  <li>Messages, emails or diary notes recorded at the time.</li>
  <li>Evidence of career interruption, such as resignation letters or lost promotions.</li>
  <li>Statements from people who saw the impact first-hand.</li>
</ul>
<p>Both parties still have a duty of full and frank financial disclosure. The {cite('fcfcoa_disclosure')} sets out what must be exchanged, and this applies whether you reach agreement in mediation or go to court.</p>
"""
  + inline_cta("Gathering documents for a property settlement? We can explain what to bring to mediation and why.")
  + f"""
<h2 id="mediation-safety">Is mediation safe when there has been violence?</h2>
<p>Mediation is not appropriate for everyone. Every family dispute resolution practitioner must screen for family violence and safety risk before mediation begins, and some matters are not suitable at all. Where there is ongoing risk, coercive control that would prevent genuine negotiation, or urgent safety issues, court or other protective processes may be the right path. Our guide to <a href="/domestic-violence-and-family-law/">domestic violence and family law</a> explains the exemptions.</p>
<p>Where mediation can proceed safely, the model can be adapted. <a href="/shuttle-mediation-guide/">Shuttle mediation</a> keeps the parties in separate rooms (or separate online sessions) so they never have to face each other. Each person can have a lawyer present or on call, a support person can attend, and arrival and departure times can be staggered. Property disputes are often well suited to this format because the issues are financial and document-based.</p>
<p>If you are in immediate danger, call 000. For confidential support, contact {cite('respect_1800')} on 1800 737 732, available 24 hours a day.</p>
"""
  + inline_cta("Want to know whether shuttle mediation could work safely for your property matter? Speak to an intake specialist.")
  + f"""
<h2 id="options">Your options for resolving property</h2>
<figure class="tbl"><table><caption>Pathways for property settlement where there has been family violence</caption>
  <thead><tr><th>Pathway</th><th>Best suited to</th><th>Typical timeframe</th><th>Safety features</th></tr></thead>
  <tbody>
    <tr><td>Lawyer-assisted negotiation</td><td>Clear disclosure, both legally represented</td><td>1–4 months</td><td>No direct contact required</td></tr>
    <tr><td>Shuttle mediation</td><td>Past violence, risk assessed as manageable</td><td>1–3 months</td><td>Separate rooms, screening, lawyers present</td></tr>
    <tr><td>Arbitration</td><td>Complex finances, wish for a binding private decision</td><td>3–6 months</td><td>Can be run on documents and separate sessions</td></tr>
    <tr><td>Court proceedings</td><td>Ongoing risk, non-disclosure, urgent orders needed</td><td>12–36 months</td><td>Court security, protective orders, safe rooms</td></tr>
  </tbody>
</table></figure>
<p class="source-note">Timeframes are indicative and vary with complexity and court lists.</p>
<p>Any agreement reached should be formalised, usually by consent orders. The court checks that the division is just and equitable before approving them, which provides an additional safeguard where there has been an imbalance of power.</p>
"""
  + inline_cta("Ready to explore a safer path to a property agreement? Book a free, confidential consultation.")
  + f"""
<h2 id="getting-help">Where to get help</h2>
<p>Get independent legal advice early — ideally before any negotiation. {cite('legal_aid')} commissions in each state and community legal centres can assist people affected by family violence, and some offer specialist property advice. For practical money guidance during separation, {cite('moneysmart_separation')} is a useful starting point.</p>
<p>Family lawyers and mediators work together on these matters. A lawyer can assess whether an adjustment for family violence is likely and how much evidence is needed; a mediator trained in family violence can then help the parties reach a settlement without the cost, delay and stress of a contested hearing — where that is safe to do.</p>
"""
  + inline_cta("Talk to a family violence–informed mediator today about your property settlement.")
)

qa1 = [
  ("Does family violence affect property settlement in Australia?",
   "Yes. Since 10 June 2025 the Family Law Act requires the court to consider the effect of family violence on each party's contributions and on their current and future circumstances. This can lead to an adjustment in the division of property."),
  ("Is economic abuse considered in property settlement?",
   "Yes. Economic and financial abuse — such as controlling all money, withholding funds for necessities or preventing a partner from working — falls within the Act's definition of family violence and can be relevant to the property assessment."),
  ("Is a family violence adjustment the same as compensation?",
   "No. The adjustment reflects the effect of violence on contributions and future needs. It is not damages for the harm itself. Separate civil claims may be possible and need separate legal advice."),
  ("How much is a Kennon adjustment?",
   "There is no fixed amount. Adjustments are usually modest percentage changes and depend on evidence of how the violence affected contributions or needs. A family lawyer can advise on likely ranges for your circumstances."),
  ("Can I mediate my property settlement if there was family violence?",
   "Sometimes. Every mediator must screen for violence and risk first. Where it is safe, shuttle mediation with lawyers present can work well. Where there is ongoing risk or coercive control, mediation may not be appropriate and exemptions apply."),
]

post(
  "family-violence-property-settlement-australia",
  "Family Violence and Property Settlement Australia",
  "How family violence and economic abuse affect property settlement in Australia under the 2025 Family Law Act changes — evidence, Kennon and safe options.",
  "Property",
  "Family violence and property <em>settlement</em>",
  "Family violence can now be expressly weighed in a property settlement. This guide explains the 2025 changes, how the Kennon principle works, what evidence helps, and how to resolve property safely — including when mediation is and is not appropriate.",
  [("does-violence-affect-property", "Does violence affect property?"),
   ("kennon-principle", "Kennon and the 2025 changes"),
   ("contributions", "Effect on contributions"),
   ("future-needs", "Effect on future needs"),
   ("evidence", "What evidence helps"),
   ("mediation-safety", "Is mediation safe?"),
   ("options", "Your options"),
   ("getting-help", "Where to get help")],
  body1, qa1,
  [("domestic-violence-and-family-law", "Domestic Violence & Family Law"),
   ("intervention-orders-family-law-australia", "Intervention Orders and Family Law"),
   ("what-is-in-the-property-pool", "What Is in the Property Pool?"),
   ("changes-to-family-law-act-2025", "Family Law Act Changes 2025"),
   ("shuttle-mediation-guide", "Shuttle Mediation Guide"),
   ("property-settlement-mediation-guide", "Property Settlement Mediation Guide")],
  read_min=10,
)

# ─────────────────────────────────────────────────────────────────────────────
# 2. Changing a child's surname after separation
# ─────────────────────────────────────────────────────────────────────────────
body2 = (
  key_takeaway("In Australia, one parent cannot simply change a child's surname after "
               "separation. A change of name is a major long-term issue under the Family Law "
               "Act, so you generally need the other parent's written consent or a court "
               "order before the state births, deaths and marriages registry will register "
               "it. If you cannot agree, family dispute resolution is usually required before "
               "you can apply to court, and the court decides based on the child's best "
               "interests.")
  + f"""
<h2 id="can-you-change">Can one parent change a child's surname?</h2>
<p>Not on their own, in most cases. The {cite('family_law_act')} treats changes to a child's name as a "major long-term issue" — in the same category as education, religion and health. Where parents share decision-making responsibility, they are expected to consult and make that decision jointly.</p>
<p>The practical gatekeeper is the births, deaths and marriages registry in the state or territory where the child's birth was registered. Registries generally require an application signed by both parents named on the birth certificate, or by one parent with a court order, or by one parent where the other has died or is not listed. Some states also require an older child's own consent.</p>
<p>This comes up often after separation — a parent resumes their former name and wants the children to share it, or a parent repartners and the family wants one name across the household. Both are understandable reasons, but neither allows one parent to act alone.</p>
"""
  + inline_cta("Disagreeing with your ex about your child's surname? A mediator can help you reach a practical agreement.")
  + f"""
<h2 id="registry-rules">How the registry process works by state</h2>
<p>Each state and territory runs its own registry, with its own forms and fees. The core requirement — both parents or a court order — is consistent, but the detail varies.</p>
<figure class="tbl"><table><caption>Where to register a child's change of name</caption>
  <thead><tr><th>State / Territory</th><th>Registry</th><th>Usual requirement for a child</th></tr></thead>
  <tbody>
    <tr><td>NSW</td><td>NSW Registry of Births, Deaths &amp; Marriages</td><td>Both parents, or one parent with court approval</td></tr>
    <tr><td>VIC</td><td>Births, Deaths and Marriages Victoria</td><td>Both parents, or one parent with court order</td></tr>
    <tr><td>QLD</td><td>Queensland Registry of BDM</td><td>Both parents, or one parent with court order</td></tr>
    <tr><td>WA</td><td>WA Registry of BDM</td><td>Both parents, or one parent with court order</td></tr>
    <tr><td>SA</td><td>Consumer and Business Services (BDM)</td><td>Both parents, or one parent with court order</td></tr>
    <tr><td>TAS</td><td>Births, Deaths and Marriages Tasmania</td><td>Both parents, or one parent with court order</td></tr>
    <tr><td>ACT</td><td>Access Canberra (BDM)</td><td>Both parents, or one parent with court order</td></tr>
    <tr><td>NT</td><td>NT Registry of BDM</td><td>Both parents, or one parent with court order</td></tr>
  </tbody>
</table></figure>
<p class="source-note">Exceptions apply where a parent has died, is not on the birth certificate, or in limited other circumstances. Check your registry's current form and fee before applying.</p>
<p>Once the registry approves the change, the child receives a change of name certificate. You will then need to update school records, Medicare, banks and the child's passport. For passports, both parents' consent is again normally required — see the {cite('passports_consent')} guidance.</p>
"""
  + inline_cta("Need help getting both parents' consent on paper? We can help you document an agreement properly.")
  + f"""
<h2 id="best-interests">How the court decides: the child's best interests</h2>
<p>If parents cannot agree, either can apply to the {cite('fcfcoa')} for a specific issues order about the child's name. The court's paramount consideration is the child's best interests. Long-standing cases such as <em>Flanagan &amp; Handcock</em> (2001) identify factors the court weighs, which remain relevant under the current best-interests framework:</p>
<ul>
  <li>the short- and long-term effects of a change on the child;</li>
  <li>any confusion of identity the child may experience;</li>
  <li>the impact on the child's relationship with the parent whose name would be removed;</li>
  <li>the embarrassment or inconvenience of having a different name from the parent they live with or their siblings;</li>
  <li>the child's own views, weighted by age and maturity; and</li>
  <li>any history of family violence or safety concerns.</li>
</ul>
<p>Courts are often reluctant to remove a parent's name entirely where that parent has an ongoing, meaningful relationship with the child. Hyphenated or double-barrelled surnames are a common middle ground.</p>
"""
  + inline_cta("Want to understand how a court would likely see your situation? Book a free consultation first.")
  + f"""
<h2 id="common-scenarios">Common scenarios after separation</h2>
<figure class="tbl"><table><caption>Typical surname disputes and realistic outcomes</caption>
  <thead><tr><th>Scenario</th><th>Typical concern</th><th>Common resolution</th></tr></thead>
  <tbody>
    <tr><td>Parent resumes former surname</td><td>Child has a different name from their primary carer</td><td>Hyphenated name, or child keeps existing name</td></tr>
    <tr><td>Parent repartners</td><td>Wish for one family name in the new household</td><td>Usually no change; "known as" name at school considered</td></tr>
    <tr><td>Other parent absent for years</td><td>Name links child to a parent who is not involved</td><td>Change more likely to be approved by court</td></tr>
    <tr><td>Family violence history</td><td>Safety, or child's distress at carrying the name</td><td>Court gives significant weight to safety and wellbeing</td></tr>
    <tr><td>Older child requests change</td><td>Child's own identity and wishes</td><td>Child's views carry substantial weight from around early teens</td></tr>
  </tbody>
</table></figure>
<p>Every case turns on its own facts, but the pattern is consistent: the closer and more active the relationship with the parent whose name would be dropped, the harder it is to justify removing it.</p>
"""
  + inline_cta("Every family is different. Talk to a mediator about an outcome that works for your child.")
  + f"""
<h2 id="known-as">Using a "known as" name instead</h2>
<p>Many families find a practical step short of a legal change. Schools, sporting clubs and doctors can often record a preferred or "known as" name while the legal name stays the same. This can ease day-to-day friction — such as a child feeling different from siblings — without permanently changing the child's identity.</p>
<p>Be careful, though. Using a different name informally without the other parent's agreement can itself cause conflict, and courts may view it as an attempt to sidestep joint decision-making. It is best agreed in writing, ideally as part of a <a href="/parenting-plans-guide/">parenting plan</a>.</p>
"""
  + callout("Tip: put it in writing",
            "If you agree on a name change or a \"known as\" arrangement, record it in a parenting plan or consent orders. "
            "Clear written terms prevent disputes later when the child changes schools or applies for a passport.")
  + inline_cta("Want your name agreement included in a parenting plan? We can help you draft one together.")
  + f"""
<h2 id="mediation-first">Why mediation is usually the first step</h2>
<p>Before applying to court about a parenting issue — including a child's name — you generally need a section 60I certificate showing you have attempted family dispute resolution, unless an exemption applies (such as family violence or urgency). The {cite('frol_fdr')} explains how the process works.</p>
<p>Name disputes are often more emotional than they first appear. For one parent the name represents belonging in a new household; for the other it represents their place in the child's life. A mediator can help both parents move past positions to underlying concerns, and explore options such as hyphenation, a "known as" name, or revisiting the question when the child is older.</p>
<p>A mediated agreement is also far quicker and cheaper than a court application. A contested specific issues order can take many months and cost thousands of dollars in legal fees, often for a decision both parents could have reached themselves.</p>
"""
  + inline_cta("Start with a free consultation and find out whether mediation can resolve your name dispute.")
  + f"""
<h2 id="next-steps">Next steps</h2>
<ol>
  <li>Check the current form and requirements with the registry in the state where the child's birth was registered.</li>
  <li>Raise the proposal with the other parent calmly and in writing, explaining your reasons.</li>
  <li>If you agree, both sign the registry application and update the parenting plan.</li>
  <li>If you cannot agree, book family dispute resolution to try to reach agreement and obtain a section 60I certificate if needed.</li>
  <li>Get legal advice before applying to court — {cite('legal_aid')} and community legal centres can help if cost is a concern.</li>
</ol>
"""
  + inline_cta("Talk to us today about resolving your child's name dispute without court.")
)

qa2 = [
  ("Can I change my child's surname without the father's consent in Australia?",
   "Generally no. Registries require both parents named on the birth certificate to consent, or a court order. Limited exceptions apply, such as where the other parent has died or is not listed on the birth certificate."),
  ("How does the court decide whether to change a child's surname?",
   "The court decides based on the child's best interests, weighing factors such as the effect on the child's identity, their relationship with each parent, any embarrassment from having a different name, the child's views and any safety concerns."),
  ("Can my child use my surname at school without a legal change?",
   "Many schools will record a preferred or \"known as\" name. However, doing this without the other parent's agreement can cause conflict and may be viewed poorly by a court. It is best agreed in writing."),
  ("Do I need mediation before going to court about a name change?",
   "Usually yes. A child's name is a parenting issue, so you generally need a section 60I certificate from family dispute resolution before applying, unless an exemption such as family violence or urgency applies."),
  ("At what age can a child choose their own surname?",
   "There is no single age. Courts give increasing weight to a child's views as they mature, and some state registries require an older child's own consent to a change. Once a person turns 18 they can change their name themselves."),
]

post(
  "changing-childs-surname-after-separation-australia",
  "Changing a Child's Surname After Separation (AU)",
  "Can you change your child's surname after separation in Australia? Consent rules, state registries, how courts decide, and how mediation resolves disputes.",
  "Parenting",
  "Changing a child's surname <em>after separation</em>",
  "A child's surname is a major long-term decision, so neither parent can usually change it alone. This guide explains registry rules by state, how courts weigh best interests, practical alternatives, and how to reach agreement without court.",
  [("can-you-change", "Can one parent change it?"),
   ("registry-rules", "Registry rules by state"),
   ("best-interests", "How the court decides"),
   ("common-scenarios", "Common scenarios"),
   ("known-as", "Using a \"known as\" name"),
   ("mediation-first", "Why mediation comes first"),
   ("next-steps", "Next steps")],
  body2, qa2,
  [("parenting-plans-guide", "Parenting Plans Guide"),
   ("sole-parental-responsibility-australia", "Sole Parental Responsibility"),
   ("section-60i-certificate-guide", "Section 60I Certificate Guide"),
   ("new-partner-after-separation", "New Partner After Separation"),
   ("how-to-change-parenting-orders", "How to Change Parenting Orders"),
   ("travelling-overseas-with-children-after-separation", "Travelling Overseas With Children")],
  read_min=9,
)
