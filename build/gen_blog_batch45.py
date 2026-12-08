"""gen_blog_batch45.py: two new cornerstones.
1. intervention-orders-family-law-australia
2. enforcing-consent-orders-australia
Based on the Family Law Act 1975 (as amended), state protection-order
legislation, FCFCOA contravention guidance, and AIFS research.
General information, not legal advice."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from gen_blog import post, key_takeaway, inline_cta, callout
from authority_sources import cite

# ─────────────────────────────────────────────────────────────────────────────
# 1. Intervention orders and family law in Australia
# ─────────────────────────────────────────────────────────────────────────────
body1 = (
  key_takeaway("An intervention order — called an AVO in NSW, an IVO in Victoria, a DVO in "
               "Queensland or a violence restraining order in WA — can run alongside family "
               "law proceedings, but the two regimes operate independently. A protection "
               "order does not decide custody. It can, however, change where handovers happen, "
               "restrict communication and shape the parenting arrangements a court will "
               "approve. Getting legal advice early is critical because conditions on one "
               "order can accidentally breach the other.")
  + f"""
<h2 id="what-are-intervention-orders">What is an intervention order?</h2>
<p>An intervention order is a court order that restricts one person's behaviour toward another to prevent family violence, threats or harassment. Every Australian state and territory has its own legislation and terminology, but the purpose is the same: to protect the person named on the order (and usually their children) from further harm.</p>
<p>Intervention orders are made by state or territory magistrates' courts, not by the {cite('fcfcoa')}. Family law matters — parenting and property — are dealt with under the {cite('family_law_act')} in the federal system. The two systems run in parallel, and each court can make orders that the other must respect, but neither court automatically knows what the other has done.</p>
<p>That overlap is where problems start. A parenting order might require a father to collect the children from the mother's home every second Friday. An intervention order might prohibit him from coming within 200 metres of that address. Without careful drafting, one order can make the other impossible to follow.</p>
"""
  + inline_cta("Dealing with a protection order and a parenting dispute? A mediator experienced in family violence matters can help you navigate both.")
  + f"""
<h2 id="types-by-state">How protection orders differ by state</h2>
<p>The core protections are similar across Australia, but the names, the courts and some procedural rules differ. The table below summarises the main order types. If you are unsure which applies to you, a family lawyer in your state can advise.</p>
<figure class="tbl"><table><caption>Protection order types by state and territory</caption>
  <thead><tr><th>State / Territory</th><th>Order name</th><th>Legislation</th><th>Court</th></tr></thead>
  <tbody>
    <tr><td>NSW</td><td>Apprehended Violence Order (AVO)</td><td>Crimes (Domestic and Personal Violence) Act 2007</td><td>Local Court</td></tr>
    <tr><td>VIC</td><td>Intervention Order (IVO)</td><td>Family Violence Protection Act 2008</td><td>Magistrates' Court</td></tr>
    <tr><td>QLD</td><td>Domestic Violence Order (DVO)</td><td>Domestic and Family Violence Protection Act 2012</td><td>Magistrates Court</td></tr>
    <tr><td>WA</td><td>Violence Restraining Order (VRO)</td><td>Restraining Orders Act 1997</td><td>Magistrates Court</td></tr>
    <tr><td>SA</td><td>Intervention Order</td><td>Intervention Orders (Prevention of Abuse) Act 2009</td><td>Magistrates Court</td></tr>
    <tr><td>TAS</td><td>Family Violence Order (FVO)</td><td>Family Violence Act 2004</td><td>Magistrates Court</td></tr>
    <tr><td>ACT</td><td>Family Violence Order (FVO)</td><td>Family Violence Act 2016</td><td>Magistrates Court</td></tr>
    <tr><td>NT</td><td>Domestic Violence Order (DVO)</td><td>Domestic and Family Violence Act 2007</td><td>Local Court</td></tr>
  </tbody>
</table></figure>
<p>Orders made in one state are automatically recognised Australia-wide under the National Domestic Violence Order Scheme, which commenced in 2017. That means an IVO made in Melbourne is enforceable in Sydney or Brisbane without a fresh application.</p>
"""
  + inline_cta("Not sure which order applies in your state? Book a free consultation and we can point you to the right support.")
  + f"""
<h2 id="how-they-affect-parenting">How intervention orders affect parenting arrangements</h2>
<p>A protection order does not decide who the children live with or how much time they spend with each parent. That is a family law matter. But the conditions on a protection order can directly shape what parenting arrangements are practical and safe.</p>
<p>Common conditions include prohibiting the respondent from approaching, contacting or being within a set distance of the protected person and their home, school or workplace. Where children are named on the order, the conditions may also restrict contact with them — sometimes completely, sometimes except in accordance with a family law order or agreement.</p>
<p>Since 2025 the {cite('family_law_act')} requires the court to give greater weight to protecting children from harm, including from exposure to family violence, when deciding parenting matters. The court must also consider any family violence order that is in force, and the {cite('fcfcoa_safety_risk')} explains how safety concerns are assessed in children's cases.</p>
<p>In practice, an intervention order often leads to supervised handovers, supervised visitation, or communication only through a parenting app or a third party. These are practical solutions that protect safety while preserving the child's relationship with both parents where it is safe to do so. Our guide to <a href="/supervised-visitation-australia/">supervised visitation</a> explains how it works.</p>
"""
  + inline_cta("Need parenting arrangements that work around a protection order? A family mediator can help design safe, practical solutions.")
  + f"""
<h2 id="applying-for-an-order">How to apply for an intervention order</h2>
<p>Applications are made to your local magistrates' or local court, not to the family court. In most states you can apply in person at the court registry, and in some states police can apply on your behalf — often at the scene of an incident. Legal aid services and community legal centres can help you prepare the application at no cost.</p>
<p>The court can make a <strong>temporary (interim) order</strong> quickly, sometimes the same day, to provide immediate protection. A final order is made after a hearing where both parties can give evidence. Final orders typically last for a set period — often 12 months to two years, though they can be longer or indefinite in serious cases.</p>
<p>If you are in immediate danger, call 000. For confidential support and safety planning, contact {cite('respect_1800')} on 1800 737 732. If the violence is not an emergency but you need advice, a community legal centre or {cite('legal_aid')} can help you understand your options.</p>
"""
  + inline_cta("Unsure whether to apply for a protection order? Talk to us — we can connect you with legal advice and safety support.")
  + f"""
<h2 id="overlap-with-family-law">The overlap between protection orders and family law</h2>
<p>The biggest risk in having both a protection order and a parenting order is inconsistency. If a parenting order says the father must collect the children at 5 pm on Friday and the protection order says he must not come within 200 metres of the mother's home, he faces a choice between breaching one or the other.</p>
<p>Under the Family Law Act, a family law order prevails over a state protection order to the extent of any inconsistency — but only in relation to contact with the child. The protection order remains in force for the protected person. Getting the wording right is essential, and both orders should be drafted with the other in mind.</p>
<p>This is one of the strongest arguments for reaching parenting arrangements through mediation (where it is safe to do so) or by consent in the family court, rather than having two courts make orders independently. When both parties and their lawyers can see the protection order, the parenting arrangements can be tailored to work within its conditions — for example, by specifying a neutral handover location, supervised changeover, or communication only via a nominated app.</p>
<figure class="tbl"><table><caption>Protection orders vs family law orders: key differences</caption>
  <thead><tr><th>Feature</th><th>Protection order (state)</th><th>Family law order (federal)</th></tr></thead>
  <tbody>
    <tr><td>Purpose</td><td>Protect a person from violence, threats or harassment</td><td>Decide parenting arrangements or divide property</td></tr>
    <tr><td>Court</td><td>State magistrates' / local court</td><td>Federal Circuit and Family Court of Australia</td></tr>
    <tr><td>Legislation</td><td>State or territory domestic violence act</td><td>Family Law Act 1975 (Cth)</td></tr>
    <tr><td>Who can apply</td><td>The person at risk, police, or a third party</td><td>Either parent (or other person with standing)</td></tr>
    <tr><td>Speed</td><td>Interim order often same-day or next day</td><td>Interim orders take weeks; final orders months to years</td></tr>
    <tr><td>Breach</td><td>Criminal offence — arrest and charges</td><td>Contravention — civil penalties, possible imprisonment</td></tr>
  </tbody>
</table></figure>
"""
  + inline_cta("Worried about conflicting orders? Mediation can produce a parenting plan that respects both your safety and your children's needs.")
  + f"""
<h2 id="mediation-with-an-order">Can you mediate with an intervention order in place?</h2>
<p>Yes — in many cases you can, and it is often the safest and most practical way to resolve parenting arrangements. But the process must be adapted to protect the person who holds the order.</p>
<p>If a protection order is in force, face-to-face mediation is usually replaced by <strong>shuttle mediation</strong>, where each person sits in a separate room (or joins a separate video call) and the mediator moves between them. There is no direct contact. Our <a href="/shuttle-mediation-guide/">shuttle mediation guide</a> explains the process in detail.</p>
<p>There is an exemption from mandatory family dispute resolution (FDR) where there has been family violence or where there are reasonable grounds to believe one party is unable to negotiate freely. A Section 60I certificate can be issued on that basis, allowing you to go straight to court if mediation is not safe. Our <a href="/section-60i-certificate-guide/">Section 60I certificate guide</a> explains how exemptions work.</p>
<p>Mediators accredited under the {cite('amdras')} are trained to screen for family violence and to decide whether mediation is appropriate. If it is not, they will issue a certificate and refer you to legal and safety support.</p>
"""
  + inline_cta("Shuttle mediation lets you negotiate safely without being in the same room. Book a free consultation to find out if it suits your situation.")
  + f"""
<h2 id="breach-consequences">What happens if an intervention order is breached</h2>
<p>Breaching an intervention order is a <strong>criminal offence</strong> in every state and territory. Penalties vary but can include fines, community correction orders and imprisonment. In NSW, for example, the maximum penalty for breaching an AVO is two years' imprisonment (or five years for a subsequent offence). Police can arrest without a warrant if they believe a breach has occurred.</p>
<p>A breach can also affect family law proceedings. If a parent is charged with or convicted of breaching a protection order, the family court will consider that when assessing risk to the children. It may lead to reduced time, supervised contact, or conditions on communication. A pattern of breaches is a strong indicator of ongoing risk.</p>
<p>If the other parent is breaching your protection order, report every incident to police and keep a written record. Do not vary the arrangements informally — if the order says no contact, any agreed variation should be formalised through the court or through mediation with legal advice. Our guide on <a href="/ex-not-following-parenting-orders/">what to do when your ex isn't following orders</a> covers the practical steps.</p>
"""
  + inline_cta("Is your ex breaching a protection order? Get advice on your options — safety comes first.")
  + f"""
<h2 id="varying-or-revoking">Varying or revoking an intervention order</h2>
<p>Either party can apply to the court that made the order to have it varied (changed) or revoked (cancelled). The protected person can also consent to a variation — for example, to allow contact for parenting purposes — but the court must still approve the change.</p>
<p>Variation applications are common when parenting arrangements change. If you reach a new parenting agreement in mediation, you may need to apply to vary the protection order so that the two sets of conditions are consistent. A family lawyer can prepare both applications together.</p>
<p>Courts are cautious about revoking protection orders, particularly where there are children involved. The fact that both parties want the order removed is not enough on its own — the court must be satisfied that the risk has genuinely reduced. If you are thinking about asking for an order to be revoked, get legal advice first.</p>
"""
  + inline_cta("Need to vary a protection order to match new parenting arrangements? A mediator and a family lawyer working together can get it right.")
  + f"""
<h2 id="getting-help">Where to get help</h2>
<p>If you or your children are in immediate danger, call <strong>000</strong>. For confidential advice, safety planning and referrals, contact {cite('respect_1800')} on <strong>1800 737 732</strong> (available 24/7). {cite('legal_aid')} funds free legal advice in every state and territory for people experiencing family violence, and many community legal centres run specialist family violence units.</p>
<p>If you are safe enough to mediate, Mediations Australia offers shuttle mediation with accredited family dispute resolution practitioners who are trained to screen for violence and adapt the process. We can also help you coordinate with your lawyer so that any parenting agreement works within the conditions of your protection order.</p>
<p>Mediation is not appropriate for everyone. If there is a serious safety risk, coercive control, or either person cannot negotiate freely, the right path may be legal representation and a court application. Our <a href="/domestic-violence-and-family-law/">family violence and family law guide</a> explains the full range of options.</p>
"""
  + inline_cta("Ready to discuss safe parenting arrangements? Book a free, confidential consultation with Mediations Australia.")
)

qa1 = [
  ("Does an intervention order affect custody?",
   "An intervention order does not decide custody. That is a family law matter. But the conditions on a protection order — such as no-contact or distance restrictions — can shape what parenting arrangements are practical and safe, and the family court must consider any order in force when making parenting decisions."),
  ("Can I still see my children if there is an AVO?",
   "It depends on the conditions. Some AVOs prohibit all contact with the children; others allow contact in accordance with a family law order or parenting plan. If your AVO does not specifically address the children, you should get legal advice before assuming you can or cannot have contact."),
  ("Can you do mediation with an intervention order?",
   "Yes, in many cases. Shuttle mediation — where each person is in a separate room — is commonly used so there is no direct contact. However, mediation is not appropriate where there is a serious safety risk or coercive control. The mediator will screen for this before the process begins."),
  ("What happens if my ex breaches an intervention order?",
   "Breaching an intervention order is a criminal offence. Report every breach to police. Penalties can include fines, community correction orders and imprisonment. A pattern of breaches will also be considered by the family court when assessing risk to the children."),
  ("Are intervention orders recognised across states?",
   "Yes. Under the National Domestic Violence Order Scheme, an order made in any Australian state or territory is automatically enforceable in every other state and territory without a new application."),
]

post(
  "intervention-orders-family-law-australia",
  "Intervention Orders and Family Law Australia",
  "How AVOs, IVOs and DVOs work alongside family law, parenting orders and mediation in Australia — state-by-state guide with practical steps.",
  "High Conflict",
  "Intervention orders and <em>family law</em>",
  "Protection orders and parenting orders operate in parallel — and conflicting conditions can leave you breaching one to follow the other. This guide explains how the two systems interact, state-by-state order types, and how shuttle mediation keeps children safe.",
  [("what-are-intervention-orders", "What is an intervention order?"),
   ("types-by-state", "Order types by state"),
   ("how-they-affect-parenting", "Impact on parenting"),
   ("applying-for-an-order", "How to apply"),
   ("overlap-with-family-law", "Protection orders vs family law"),
   ("mediation-with-an-order", "Mediation with an order in place"),
   ("breach-consequences", "If an order is breached"),
   ("varying-or-revoking", "Varying or revoking an order"),
   ("getting-help", "Where to get help")],
  body1, qa1,
  [("domestic-violence-and-family-law", "Domestic Violence & Family Law"),
   ("high-conflict-family-law-mediation", "High-Conflict Family Law Mediation"),
   ("emergency-parenting-orders-australia", "Emergency Parenting Orders"),
   ("supervised-visitation-australia", "Supervised Visitation Australia"),
   ("shuttle-mediation-guide", "Shuttle Mediation Guide"),
   ("ex-not-following-parenting-orders", "Ex Not Following Parenting Orders")],
  read_min=10,
)

# ─────────────────────────────────────────────────────────────────────────────
# 2. Enforcing consent orders in Australia
# ─────────────────────────────────────────────────────────────────────────────
body2 = (
  key_takeaway("Consent orders carry the same legal force as any court order. If your ex is "
               "not following them, you have the right to enforce them — but courts expect "
               "you to try to resolve the breach informally or through mediation first. A "
               "contravention application asks the court to find that the other person "
               "breached the order, and penalties range from make-up time and community "
               "service to fines and, in serious cases, imprisonment.")
  + f"""
<h2 id="what-is-a-contravention">What is a contravention of consent orders?</h2>
<p>A contravention occurs when a person does something that the order says they must not do, or fails to do something that the order requires. Under the {cite('family_law_act')}, a contravention of a parenting order is dealt with in Division 13A of Part VII, while property order contraventions fall under Part XIIIA.</p>
<p>Common examples include one parent refusing to make the children available for the other parent's time, not returning the children on the agreed date, withholding a child's passport, failing to pay a lump-sum property settlement by the due date, or refusing to sign a transfer of property. Each of these can be the subject of a contravention application to the {cite('fcfcoa')}.</p>
<p>Consent orders, once approved by the court, have exactly the same force as orders made after a contested hearing. The court takes breaches seriously — but the process for enforcement is not instant, and understanding the steps involved can save you time, cost and frustration.</p>
"""
  + inline_cta("Is your ex ignoring your consent orders? Talk to a mediator about your options before the situation escalates.")
  + f"""
<h2 id="common-breaches">Common types of consent order breaches</h2>
<p>Breaches fall broadly into two categories: parenting order breaches and property or financial order breaches. The enforcement process differs for each.</p>
<figure class="tbl"><table><caption>Common breaches and enforcement paths</caption>
  <thead><tr><th>Type of breach</th><th>Examples</th><th>Enforcement path</th></tr></thead>
  <tbody>
    <tr><td>Withholding children</td><td>Not making the child available for the other parent's scheduled time</td><td>Contravention application (parenting)</td></tr>
    <tr><td>Changing arrangements unilaterally</td><td>Enrolling the child in a new school or relocating without consent</td><td>Contravention application or urgent application to vary</td></tr>
    <tr><td>Failing to communicate</td><td>Blocking the other parent's calls or refusing to share information about the child</td><td>Contravention application (parenting)</td></tr>
    <tr><td>Not transferring property</td><td>Refusing to sign a property transfer or mortgage discharge</td><td>Enforcement application (property) — court can appoint a registrar to sign</td></tr>
    <tr><td>Failing to pay a lump sum</td><td>Missing a property settlement payment deadline</td><td>Enforcement warrant, debt recovery, or sequestration</td></tr>
    <tr><td>Disposing of assets</td><td>Selling or giving away an asset the order says must be kept</td><td>Injunction, contempt, or compensation order</td></tr>
  </tbody>
</table></figure>
<p>Not every disagreement is a breach. If the orders are ambiguous — for example, they say "reasonable time" without specifying dates — the court may find there was no clear obligation to contravene. That is why well-drafted orders with specific dates, times and obligations are so important. Our guide to <a href="/consent-orders-explained/">consent orders</a> explains how to get the drafting right.</p>
"""
  + inline_cta("Worried about how your consent orders are worded? A mediator can help you negotiate clearer terms that are easier to enforce.")
  + f"""
<h2 id="before-going-to-court">Steps to take before going to court</h2>
<p>Courts expect you to make a genuine effort to resolve a breach before filing an application. Under the Act, a contravention application for a parenting order must include details of what steps you have taken to try to resolve the matter, unless there are safety concerns or it is not reasonable in the circumstances.</p>
<p>Practical steps include:</p>
<ul>
  <li><strong>Put it in writing.</strong> Send a clear, calm message (email or text) pointing out the specific obligation, the breach, and asking the other person to comply. Keep a copy.</li>
  <li><strong>Suggest mediation.</strong> A single mediation session focused on enforcement can often resolve the issue in a few hours, at a fraction of the cost of a court application. Many of our mediators are experienced family lawyers who can help both parties understand what the orders actually require.</li>
  <li><strong>Get legal advice.</strong> A family lawyer can tell you whether what happened is a contravention, whether you have enough evidence, and whether there is a faster path than a court application.</li>
  <li><strong>Keep records.</strong> Document every missed handover, every refused communication, every late payment. Dates, times, screenshots and witness details matter.</li>
</ul>
<p>If the breach is urgent — for example, the other parent has left the country with the child, or is disposing of assets in breach of an injunction — you can apply to the court without attempting mediation first.</p>
"""
  + inline_cta("Before filing a contravention application, try mediation. It is faster, cheaper and less damaging to co-parenting.")
  + f"""
<h2 id="contravention-application">Filing a contravention application</h2>
<p>If informal steps and mediation have not worked, you can file a contravention application with the {cite('fcfcoa')}. For parenting orders you use the <em>Application — Contravention</em> form. For property orders you may need an enforcement application or, in some cases, a contempt application.</p>
<p>The application must set out the specific order that was breached, what the other person did or failed to do, the date and circumstances of each contravention, and what orders you are seeking (such as make-up time, a variation, costs, or penalties). Filing fees apply — the current fee is published on the {cite('fcfcoa')} website.</p>
<p>Once filed, the court will list the matter for a hearing. The respondent is served with the application and has a chance to file a response. If the respondent admits the contravention, the court can make orders immediately. If they deny it, the matter proceeds to a defended hearing where you will need to prove the breach on the balance of probabilities.</p>
<p>Legal representation is not compulsory but is strongly recommended for contravention proceedings. Many legal aid offices provide duty lawyer services at the court for people who cannot afford private representation.</p>
"""
  + inline_cta("Need help preparing a contravention application? A family mediator or lawyer can help you document the breach properly.")
  + f"""
<h2 id="penalties">Penalties for breaching consent orders</h2>
<p>The penalties depend on whether the contravention is found to be without reasonable excuse, and whether it is the first or a repeat breach.</p>
<figure class="tbl"><table><caption>Contravention penalties under the Family Law Act</caption>
  <thead><tr><th>Finding</th><th>Possible orders</th></tr></thead>
  <tbody>
    <tr><td>Contravention established, reasonable excuse found</td><td>Variation of the order, make-up time, the person to attend a parenting program, costs</td></tr>
    <tr><td>First contravention, no reasonable excuse</td><td>Make-up time, community service order (up to 200 hours), bond, fine, costs, variation of the order, the person to attend a post-separation parenting program</td></tr>
    <tr><td>Repeat contravention or serious breach</td><td>All of the above plus imprisonment (up to 12 months), and the court may reconsider the parenting arrangements entirely</td></tr>
    <tr><td>Property order enforcement</td><td>Court can direct a registrar to sign documents, issue enforcement warrants, make sequestration orders, or award compensation and costs</td></tr>
  </tbody>
</table></figure>
<p>Courts use imprisonment only as a last resort. The more common outcome for a first contravention is make-up time (extra days to compensate for missed contact) and a costs order against the person who breached. A finding of contravention is also placed on the court record and can be referenced in any future application.</p>
"""
  + inline_cta("Facing a contravention application? Mediation can often produce a resolution the court will accept — before penalties are imposed.")
  + f"""
<h2 id="reasonable-excuse">When there is a reasonable excuse</h2>
<p>Not every breach leads to penalties. The Act recognises that a person may have a reasonable excuse for not complying with a parenting order. Specifically, a reasonable excuse exists where the person believed on reasonable grounds that their actions were necessary to protect the health or safety of a person (including the child), or where the contravention lasted no longer than was necessary for that purpose.</p>
<p>A reasonable excuse is <strong>not</strong> available simply because the person disagreed with the order, the child did not want to go, or the other parent said something hurtful. The threshold is genuine risk to health or safety — for example, the child was ill and needed medical attention, or there was a credible threat of family violence.</p>
<p>If you believe you had a reasonable excuse for not complying, you must still respond to the contravention application and present your evidence. Getting legal advice early is important, because the court's interpretation of "reasonable excuse" is strict. Our guide to <a href="/how-to-change-parenting-orders/">how to change parenting orders</a> explains the proper process for varying an order you believe is no longer working.</p>
"""
  + inline_cta("Think you had a reasonable excuse? Get legal advice — and consider mediation to renegotiate arrangements that aren't working.")
  + f"""
<h2 id="mediation-for-enforcement">How mediation can resolve consent order breaches</h2>
<p>Mediation is not just a box to tick before court. For many families it is the fastest and least destructive way to resolve a breach — and to prevent future ones.</p>
<p>A skilled mediator can help both parties understand exactly what the orders require, identify why the breach happened (miscommunication, changed circumstances, logistics), and negotiate a practical fix. If the orders need updating, the mediator can help you draft new terms that both parties can live with, which can then be filed as amended consent orders through the {cite('fcfcoa_consent_orders')}.</p>
<p>Mediation is especially valuable when the breach is about parenting time. Taking a co-parent to court for enforcement poisons the co-parenting relationship further, and the children are caught in the middle. A single mediation session can often restore compliance and rebuild enough trust to keep things on track. Our <a href="/co-parenting-mediation/">co-parenting mediation</a> page explains the approach.</p>
<p>Mediation is not appropriate where there is family violence, coercive control, or a deliberate and repeated pattern of defiance. In those cases, court enforcement — and possibly a {cite('respect_1800')} referral — is the right path.</p>
"""
  + inline_cta("A breach doesn't have to mean court. Book a mediation session to get your consent orders back on track.")
  + f"""
<h2 id="preventing-future-breaches">Preventing future breaches</h2>
<p>The best enforcement strategy is prevention. Orders that are specific, practical and realistic are far less likely to be breached than vague ones. When negotiating consent orders — whether in mediation or through lawyers — build in the detail:</p>
<ul>
  <li><strong>Exact dates and times</strong> for changeovers, not "every other weekend".</li>
  <li><strong>A nominated changeover location</strong> (school, a relative's home, a contact centre) rather than "as agreed".</li>
  <li><strong>Communication rules</strong> — which app or method, how often, and what constitutes a reasonable response time.</li>
  <li><strong>A process for changes</strong> — who proposes, how much notice, and what happens if the other person does not respond.</li>
  <li><strong>A dispute resolution clause</strong> — an agreement to attend mediation before filing any future court application.</li>
</ul>
<p>Well-drafted orders also include a <strong>liberty to apply</strong> clause, which allows either party to come back to the court quickly if circumstances change. That safety valve reduces the temptation to take matters into your own hands.</p>
<p>If your existing orders are vague or outdated, you do not have to wait for a breach. You can negotiate updated orders by consent at any time. See our <a href="/consent-orders-2026-update/">consent orders 2026 update</a> for the current process, or <a href="/how-to-change-parenting-orders/">how to change parenting orders</a> for the variation path.</p>
"""
  + inline_cta("Prevention is better than enforcement. Let us help you draft consent orders that are clear, practical and built to last.")
)

qa2 = [
  ("What can I do if my ex is not following consent orders?",
   "Start by documenting the breach and putting the issue in writing. Try to resolve it through mediation or negotiation. If that fails, you can file a contravention application with the Federal Circuit and Family Court. Courts expect you to show you tried to resolve it first unless there are safety concerns."),
  ("What are the penalties for breaching consent orders?",
   "Penalties range from make-up time and community service orders to fines and, for repeat or serious breaches, imprisonment of up to 12 months. The court may also vary the orders and award costs against the person who breached."),
  ("Is a consent order the same as a court order?",
   "Yes. Once approved by the court, consent orders have exactly the same legal force as orders made after a contested hearing. They are enforceable through the same contravention and enforcement processes."),
  ("Can I go straight to court for a breach?",
   "In most parenting cases, the court expects you to attempt mediation or other dispute resolution first. Exceptions include cases involving family violence, urgency, or where the other person has shown they will not engage. For property enforcement, court applications can usually be made directly."),
  ("What is a reasonable excuse for breaching consent orders?",
   "A reasonable excuse exists where the person believed on reasonable grounds that their actions were necessary to protect someone's health or safety, and the contravention lasted no longer than was necessary. Disagreeing with the order, or the child not wanting to go, is not a reasonable excuse."),
  ("Can consent orders be changed instead of enforced?",
   "Yes. If the orders are no longer working, you can negotiate a variation through mediation and file amended consent orders. This is often more productive than enforcement, especially when the breach stems from changed circumstances rather than defiance."),
]

post(
  "enforcing-consent-orders-australia",
  "Enforcing Consent Orders in Australia",
  "What to do when your ex breaches consent orders — contravention applications, penalties, reasonable excuse, enforcement and mediation options.",
  "Mediation",
  "Enforcing consent orders <em>in Australia</em>",
  "Consent orders have the force of law — but breaches still happen. This guide covers the contravention process, penalties, what counts as a reasonable excuse, and how mediation can resolve breaches faster than court.",
  [("what-is-a-contravention", "What is a contravention?"),
   ("common-breaches", "Common breaches"),
   ("before-going-to-court", "Before going to court"),
   ("contravention-application", "Filing a contravention application"),
   ("penalties", "Penalties"),
   ("reasonable-excuse", "Reasonable excuse"),
   ("mediation-for-enforcement", "Mediation for enforcement"),
   ("preventing-future-breaches", "Preventing future breaches")],
  body2, qa2,
  [("consent-orders-explained", "Consent Orders Explained"),
   ("consent-orders-2026-update", "Consent Orders 2026 Update"),
   ("ex-not-following-parenting-orders", "Ex Not Following Parenting Orders"),
   ("how-to-change-parenting-orders", "How to Change Parenting Orders"),
   ("co-parenting-mediation", "Co-Parenting Mediation"),
   ("what-happens-if-mediation-fails", "What If Mediation Fails?")],
  read_min=10,
)
