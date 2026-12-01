"""gen_blog_batch43.py: two new cornerstones.
1. responding-to-family-court-application
2. emergency-parenting-orders-australia
Based on the Family Law Act 1975 as amended by the Family Law Amendment Act 2023
(commenced 6 May 2024), Federal Circuit and Family Court rules, and published
government guidance. This is general information, not legal advice."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from gen_blog import post, key_takeaway, inline_cta, callout
from authority_sources import cite

# ─────────────────────────────────────────────────────────────────────────────
# 1. Responding to a Family Court Application
# ─────────────────────────────────────────────────────────────────────────────
body1 = (
  key_takeaway("Being served with a family law application does not mean you have lost control. "
               "You generally have 28 days to file a response, and in many cases mediation can "
               "still resolve everything before the matter goes further. Understanding the "
               "deadlines, the paperwork and your options is the first step toward a good outcome.")
  + f"""
<h2 id="what-being-served-means">What being served actually means</h2>
<p>When you receive a family law application — whether it relates to parenting, property or both — a proceeding has been started in the {cite('fcfcoa')}. The person who filed is the applicant; you are the respondent. Being named as a respondent does not mean you are at fault. Australian family law is no-fault, meaning the court is not interested in who caused the relationship breakdown.</p>
<p>Service can happen in person, by post, by email or through the {cite('comcourts_portal')}. However it arrives, the clock starts ticking from the date you are personally served or deemed to have received it. If you have been told documents are coming but have not actually received them, you have not been served yet — but do not ignore the situation.</p>
<p>The application will usually include an Initiating Application and, in parenting matters, a Notice of Risk. Read every page carefully, even if the content is upsetting, because you need to understand exactly what the other party is asking the court to order.</p>
"""
  + inline_cta("Just been served with family law papers? Talk to a mediator about your options before you respond.")
  + f"""
<h2 id="deadlines">Deadlines you must know</h2>
<p>The standard deadline for filing a Response to an Initiating Application is <strong>28 days</strong> from the date you are served. For financial matters filed under the simplified property pathway (cases under $500,000), the timeframe may be shorter. If you are served outside Australia, you may have more time.</p>
<p>Missing the deadline does not automatically end the case — the court can grant leave to file late — but it weakens your position and may result in orders being made without your input at the first hearing. The {cite('fcfcoa')} lists current processing times and hearing dates on its website.</p>
<figure class="tbl"><table><caption>Key deadlines after being served</caption>
  <thead><tr><th>Document or step</th><th>Deadline</th><th>What happens if you miss it</th></tr></thead>
  <tbody>
    <tr><td>Response to Initiating Application</td><td>28 days from service</td><td>Court may proceed without your input; orders can be made in your absence</td></tr>
    <tr><td>Notice of Risk (parenting)</td><td>Filed with your Response</td><td>Court may not have your safety concerns on record at the first hearing</td></tr>
    <tr><td>Financial disclosure</td><td>Within 28 days of the first court date (or as directed)</td><td>Adverse inferences; potential costs orders against you</td></tr>
    <tr><td>Genuine steps certificate</td><td>Filed with Initiating Application or Response</td><td>Required before the court will list the matter for hearing</td></tr>
    <tr><td>Section 60I certificate (parenting)</td><td>Must be filed before or with the application, subject to exemptions</td><td>Application may be dismissed or adjourned</td></tr>
  </tbody>
</table></figure>
<p>If you cannot meet the 28-day deadline, file what you can and ask the court for an extension. It is always better to file something than nothing.</p>
"""
  + inline_cta("Worried about deadlines? A mediator can help you explore resolution before you even need to file a response.")
  + f"""
<h2 id="how-to-respond">How to file your response</h2>
<p>Your Response is filed through the {cite('comcourts_portal')} or in hard copy at a court registry. The form itself asks you to set out your position on each order the applicant is seeking — whether you agree, disagree or propose something different.</p>
<p>For parenting matters, you will also need to file a Notice of Risk, which asks about family violence, child abuse, and any other safety issues. Answer honestly; the court treats safety disclosures seriously and they are not held against you.</p>
<p>A genuine steps certificate must accompany your Response. This is a short statement explaining what you have done to try to resolve the dispute before coming to court. Attending mediation, exchanging proposals or making offers all count. If you have not attempted any resolution, say so — the court would rather have an honest certificate than a creative one.</p>
<p>You do not need a lawyer to file a Response, but getting legal advice before you file is strongly recommended. Many family lawyers offer a one-off advice session. If cost is a barrier, {cite('legal_aid')} may be able to help.</p>
"""
  + inline_cta("Need a genuine steps certificate? Attending mediation before filing your response can satisfy this requirement.")
  + f"""
<h2 id="first-court-date">What happens at the first court date</h2>
<p>The first court event is usually a procedural hearing, not a trial. In most registries it is called a Case Assessment Conference or a Compliance and Readiness Hearing. A judge or registrar will review both parties' positions, check that disclosure has started and often refer the matter to mediation or a conciliation conference.</p>
<p>You will not usually be asked to give evidence or be cross-examined at the first hearing. The court's main aim is to work out how to get the matter resolved as quickly and cheaply as possible. Under the {cite('family_law_act')}, the court must consider whether the dispute could be resolved through family dispute resolution before listing it for a final hearing.</p>
<p>If interim orders are needed — for example, temporary parenting arrangements or an injunction to protect property — these can be dealt with early. The court can make interim orders at the first hearing if both parties are ready, or list a separate interim hearing.</p>
<figure class="tbl"><table><caption>Typical stages after being served</caption>
  <thead><tr><th>Stage</th><th>Typical timeframe</th><th>What happens</th></tr></thead>
  <tbody>
    <tr><td>Service</td><td>Day 0</td><td>You receive the application and supporting documents</td></tr>
    <tr><td>Response filed</td><td>Within 28 days</td><td>Your position is on record; court has both sides</td></tr>
    <tr><td>First court event</td><td>6–12 weeks after filing</td><td>Procedural review, disclosure directions, referral to mediation</td></tr>
    <tr><td>Mediation or conciliation</td><td>2–6 months</td><td>Court-referred or private; most cases settle here</td></tr>
    <tr><td>Interim hearing (if needed)</td><td>3–6 months</td><td>Temporary orders while the case progresses</td></tr>
    <tr><td>Final hearing (if needed)</td><td>12–24 months</td><td>Judge decides after evidence and cross-examination</td></tr>
  </tbody>
</table></figure>
"""
  + inline_cta("Most family law cases settle before a final hearing. Mediation is the fastest way to reach an agreement you both control.")
  + """
<h2 id="do-you-need-a-lawyer">Do you need a lawyer?</h2>
<p>You have the right to represent yourself in the Federal Circuit and Family Court. Many people do, particularly in straightforward parenting matters. However, the complexity of family law means that even a few hours of legal advice can save you months of wrong turns.</p>
<p>Consider getting legal advice if:</p>
<ul>
  <li>The application involves allegations of family violence or child abuse</li>
  <li>There are significant assets, businesses or trusts to divide</li>
  <li>The other party has a lawyer and you do not</li>
  <li>Interim orders are being sought that would change your children's living arrangements</li>
  <li>You are unsure how to complete the forms or what to disclose</li>
</ul>
<p>A lawyer and a mediator serve different purposes. A lawyer gives you legal advice about your rights and helps you prepare documents. A mediator helps both of you negotiate an agreement. Many people use both: get legal advice, then mediate. If you reach agreement, a lawyer can then draft consent orders to make it binding.</p>
"""
  + inline_cta("Not sure whether you need a lawyer, a mediator, or both? We can explain how the two roles work together.")
  + f"""
<h2 id="mediation-after-served">Why mediation still works after proceedings start</h2>
<p>Many people assume that once court papers are filed, negotiation is off the table. That is not true. The {cite('fcfcoa_fdr')} pathway exists precisely because the court wants parties to try resolution at every stage. Judges regularly adjourn matters to give parties time to mediate, and they can order parties to attend a conciliation conference run by a court registrar.</p>
<p>Private mediation is also available at any point. If you reach agreement, you can file consent orders that end the proceedings. This saves both parties the emotional and financial cost of a contested hearing.</p>
<p>Even partial agreement helps. If you can agree on parenting but not property, you can consent to parenting orders and litigate only the property dispute, or vice versa. Every issue you resolve outside court is one fewer issue the judge needs to decide.</p>
<p>Mediation after proceedings have started works best when both parties have legal advice, because each person understands their realistic range of outcomes and can negotiate meaningfully. A mediator does not give legal advice but can help you explore options and test proposals.</p>
"""
  + inline_cta("Court proceedings have started but you would still prefer to negotiate? Mediation can run alongside the case.")
  + f"""
<h2 id="costs-and-legal-aid">Costs and getting help</h2>
<p>Filing a Response in the Federal Circuit and Family Court costs $410 as of 2026 (reduced to $82 if you hold a health care card or are on Legal Aid). The court's current fee schedule is published by the {cite('fcfcoa_fees')}.</p>
<p>If you cannot afford legal representation, your options include:</p>
<ul>
  <li><strong>Legal Aid:</strong> means-tested and merit-tested, but available for parenting and property matters involving family violence or child safety concerns. Contact your state Legal Aid commission.</li>
  <li><strong>Community legal centres:</strong> free advice sessions on family law, often by appointment.</li>
  <li><strong>Duty lawyer services:</strong> free legal advice at court on the day of your hearing.</li>
  <li><strong>{cite('frc')}:</strong> free or low-cost family dispute resolution through government-funded Family Relationship Centres.</li>
  <li><strong>Self-represented litigant coordinators:</strong> available at most court registries to help with forms and procedures (not legal advice).</li>
</ul>
<p>Private mediation typically costs between $1,500 and $5,000 for a full property and parenting resolution — a fraction of contested litigation, which commonly runs to $30,000–$100,000 or more per party.</p>
"""
  + inline_cta("Worried about costs? Ask about our fee options, including reduced rates for health care card holders.")
  + f"""
<h2 id="common-mistakes">Common mistakes when responding</h2>
<p>Family lawyers and mediators see the same errors repeatedly. Avoiding them puts you in a stronger position from day one.</p>
<ul>
  <li><strong>Ignoring the application.</strong> This is the worst thing you can do. The court can make orders in your absence, and setting them aside later is difficult and expensive.</li>
  <li><strong>Responding emotionally.</strong> Your Response is a legal document, not a letter to your ex. Stick to the facts and what orders you want. The court does not care about blame.</li>
  <li><strong>Withholding financial information.</strong> The duty of disclosure under the {cite('family_law_act')} is ongoing and absolute. Failing to disclose can result in adverse findings, costs orders and even criminal penalties.</li>
  <li><strong>Making verbal agreements instead of filing consent orders.</strong> If you agree on something, formalise it. A handshake deal has no legal force.</li>
  <li><strong>Posting about the case on social media.</strong> Anything you post can be put before the court. Assume it will be.</li>
  <li><strong>Refusing to try mediation.</strong> Courts view a refusal to mediate negatively. Attending in good faith, even if it does not resolve everything, strengthens your position.</li>
</ul>
"""
  + inline_cta("Avoid the most common mistakes. Book a free consultation and get clear on your next steps.")
)

qa1 = [
  ("How long do I have to respond to a family court application?",
   "You generally have 28 days from the date you are personally served to file a Response. If you cannot meet this deadline, file what you can and request an extension from the court."),
  ("Can I ignore a family court application?",
   "No. If you do not respond, the court can make orders without hearing your side. Those orders are enforceable and difficult to change later."),
  ("Do I need a lawyer to file a response?",
   "You are not required to have a lawyer, but legal advice is strongly recommended. Many family lawyers offer a one-off advice session, and Legal Aid or community legal centres can help if cost is a barrier."),
  ("Can I still mediate after court papers are filed?",
   "Yes. The court encourages mediation at every stage. If you reach agreement through mediation, you can file consent orders to end the proceedings."),
  ("How much does it cost to file a response?",
   "The court filing fee for a Response is $410 as of 2026, reduced to $82 with a health care card or if you receive Legal Aid. Private mediation to resolve the whole dispute typically costs a fraction of contested litigation."),
]

post(
  "responding-to-family-court-application",
  "Responding to a Family Court Application",
  "Served with family law papers? Deadlines, how to file a response, what happens at the first court date and why mediation is still an option.",
  "Family Law",
  "Responding to a <em>family court application</em>",
  "Being served with family law papers is stressful but you have options. This guide covers deadlines, filing a response, what to expect at the first hearing, costs, and why mediation can still resolve everything.",
  [("what-being-served-means", "What being served means"),
   ("deadlines", "Deadlines you must know"),
   ("how-to-respond", "How to file your response"),
   ("first-court-date", "What happens at the first court date"),
   ("do-you-need-a-lawyer", "Do you need a lawyer?"),
   ("mediation-after-served", "Mediation after proceedings start"),
   ("costs-and-legal-aid", "Costs and getting help"),
   ("common-mistakes", "Common mistakes when responding")],
  body1, qa1,
  [("family-court-process", "The Family Court Process"),
   ("family-court-process-2026", "Family Court Process (2026)"),
   ("section-60i-certificate-guide", "Section 60I Certificate Guide"),
   ("is-family-law-mediation-compulsory", "Is Mediation Compulsory?"),
   ("consent-orders-explained", "Consent Orders Explained"),
   ("what-happens-if-mediation-fails", "What If Mediation Fails?")],
  read_min=10,
)

# ─────────────────────────────────────────────────────────────────────────────
# 2. Emergency Parenting Orders in Australia
# ─────────────────────────────────────────────────────────────────────────────
body2 = (
  key_takeaway("When a child is at immediate risk of harm or has not been returned after "
               "parenting time, the Federal Circuit and Family Court can hear an urgent "
               "application within hours or days. Recovery orders, injunctions and interim "
               "parenting orders are the main tools — but you need evidence, the right form "
               "and usually a lawyer to move quickly enough.")
  + f"""
<h2 id="when-urgent">When is a parenting matter urgent?</h2>
<p>Not every disagreement about children is an emergency. The {cite('fcfcoa')} treats a matter as urgent when there is an <strong>unacceptable risk of harm</strong> to a child that cannot wait for the normal court timetable. Common situations include:</p>
<ul>
  <li>A child has not been returned after court-ordered or agreed parenting time</li>
  <li>A parent plans to remove the child from Australia without consent or a court order</li>
  <li>There is credible evidence of physical or sexual abuse of the child</li>
  <li>A parent is exposing the child to serious family violence or substance abuse</li>
  <li>A parent is about to relocate interstate with the child without agreement</li>
</ul>
<p>If you are unsure whether your situation qualifies as urgent, contact the court registry or a family lawyer. Filing a non-urgent matter as urgent can damage your credibility with the judge.</p>
<p>Where family violence is involved, the court's guidance on {cite('fcfcoa_safety_risk')} explains how risk is assessed. If you or your child are in immediate danger, call 000 first.</p>
"""
  + inline_cta("Unsure if your situation is urgent? Call us for a quick assessment and we can point you in the right direction.")
  + f"""
<h2 id="types-of-orders">Types of emergency orders</h2>
<p>The {cite('family_law_act')} gives the court several tools for urgent situations. Each serves a different purpose and has different requirements.</p>
<figure class="tbl"><table><caption>Emergency order types compared</caption>
  <thead><tr><th>Order type</th><th>When it is used</th><th>How quickly it can be made</th><th>Key section of the Act</th></tr></thead>
  <tbody>
    <tr><td>Recovery order</td><td>A child has been taken or not returned</td><td>Within hours if filed early in the day</td><td>Section 67Q</td></tr>
    <tr><td>Location order</td><td>A child's whereabouts are unknown</td><td>Same day or next business day</td><td>Section 67J</td></tr>
    <tr><td>Airport watchlist request</td><td>Risk the child will be taken overseas</td><td>Immediate on application to the AFP</td><td>Section 67ZD</td></tr>
    <tr><td>Injunction (s 68B)</td><td>To restrain a party from doing something harmful</td><td>Can be made ex parte in extreme cases</td><td>Section 68B</td></tr>
    <tr><td>Urgent interim parenting order</td><td>Temporary arrangements needed before a full hearing</td><td>Days to weeks depending on complexity</td><td>Part VII</td></tr>
  </tbody>
</table></figure>
<p>A recovery order directs the Australian Federal Police or state police to find, recover and return a child. It is the most powerful tool and courts take applications very seriously. You will need to show that the child is being held in breach of an order or that there is an unacceptable risk of harm.</p>
"""
  + inline_cta("If the immediate crisis is resolved, mediation can help you agree parenting arrangements that prevent it happening again.")
  + f"""
<h2 id="how-to-apply">How to apply for an urgent order</h2>
<p>Urgent applications are filed through the {cite('comcourts_portal')} or in person at a court registry. The process is faster than a standard application but still requires specific forms and evidence.</p>
<p>For a recovery order, you file an Initiating Application (if proceedings have not already started) together with an Application in a Case for the recovery order and a supporting affidavit. The affidavit must set out:</p>
<ul>
  <li>The existing parenting arrangements (orders, parenting plan or informal agreement)</li>
  <li>What has happened — when the child was due to be returned and what the other parent has done or said</li>
  <li>Why the matter is urgent — the specific risk to the child</li>
  <li>What efforts you have made to contact the other parent</li>
  <li>Any family violence or safety concerns</li>
</ul>
<p>If there is a risk the child will be taken overseas, you should also apply to the {cite('afp_watchlist')} to have the child placed on the Family Law Watchlist. This alerts the Australian Border Force to prevent the child leaving Australia. The AFP can place a child on the watchlist immediately on application.</p>
<p>The court can hear an urgent application the same day if it is filed early enough and the duty judge is available. In practice, most urgent matters are heard within one to three business days.</p>
"""
  + inline_cta("Need help preparing an urgent application? Talk to a family lawyer immediately — time is critical in these matters.")
  + f"""
<h2 id="ex-parte">Can the court make orders without the other parent knowing?</h2>
<p>In exceptional cases, yes. An <strong>ex parte</strong> order is made without the other party being notified or present. Courts are very reluctant to make ex parte orders because they affect a person's rights without giving them a chance to be heard, but they will do so when notice itself could put a child at risk — for example, if alerting a parent would prompt them to flee with the child.</p>
<p>Ex parte orders are always temporary. The court will list the matter for a hearing on notice as soon as possible, usually within days, so the other parent can respond. If you obtain an ex parte order, expect to return to court quickly.</p>
<p>Recovery orders are sometimes made ex parte, particularly where the child's location is unknown or the risk of flight is high. Location orders, which require third parties such as airlines or government agencies to provide information about a child's whereabouts, are routinely made without notice to the other party.</p>
"""
  + inline_cta("Once the immediate crisis is managed, mediation can help rebuild a workable co-parenting arrangement.")
  + f"""
<h2 id="evidence">What evidence do you need?</h2>
<p>The strength of your evidence determines whether the court will act quickly. Judges making urgent decisions have limited time and need clear, specific information rather than general assertions. Useful evidence includes:</p>
<ul>
  <li><strong>Text messages and emails:</strong> showing the other parent's refusal to return the child, threats to leave the jurisdiction, or admissions of harmful behaviour</li>
  <li><strong>Police reports:</strong> if you have reported a child's non-return or a family violence incident</li>
  <li><strong>Medical records:</strong> if the child has injuries or if a doctor or hospital has raised concerns</li>
  <li><strong>School or childcare records:</strong> showing unexplained absences or a parent withdrawing the child</li>
  <li><strong>Photographs or screenshots:</strong> of injuries, drug paraphernalia, unsafe living conditions or social media posts</li>
  <li><strong>Existing court orders or parenting plans:</strong> proving the arrangements that have been breached</li>
</ul>
<p>All evidence must be presented in an affidavit — a sworn statement filed with the court. Under the {cite('family_law_act')}, you must be truthful in your affidavit. Exaggerating or fabricating claims is a criminal offence and will destroy your credibility.</p>
<p>If you are a victim of family violence, {cite('respect_1800')} provides free counselling and can help you understand your legal options. Police can also apply for a family violence intervention order independently of the family court process.</p>
"""
  + inline_cta("Gathering evidence can be overwhelming. A family lawyer or mediator can help you understand what the court needs to see.")
  + f"""
<h2 id="costs-timeframes">Costs and timeframes</h2>
<p>Urgent applications carry the same court filing fees as standard applications. As of 2026, an Initiating Application costs $410 (reduced to $82 with a health care card). An Application in a Case — the form used for a recovery order within existing proceedings — costs $82. The {cite('fcfcoa_fees')} lists all current fees.</p>
<figure class="tbl"><table><caption>Typical costs for urgent parenting applications</caption>
  <thead><tr><th>Item</th><th>Approximate cost</th><th>Notes</th></tr></thead>
  <tbody>
    <tr><td>Court filing fee</td><td>$82–$410</td><td>Depends on form type and concession eligibility</td></tr>
    <tr><td>Lawyer for urgent application</td><td>$3,000–$8,000</td><td>Includes drafting affidavit, filing and one hearing</td></tr>
    <tr><td>AFP Watchlist application</td><td>No fee</td><td>Applied for directly through the AFP</td></tr>
    <tr><td>Barrister for hearing (if engaged)</td><td>$2,500–$5,000 per day</td><td>Not always necessary; many solicitors appear themselves</td></tr>
    <tr><td>Mediation (after the crisis)</td><td>$1,500–$5,000</td><td>To agree ongoing arrangements and avoid repeat applications</td></tr>
  </tbody>
</table></figure>
<p>Legal Aid may cover urgent matters involving family violence or child safety. Contact your state Legal Aid commission immediately — most have a priority pathway for urgent family law applications.</p>
"""
  + inline_cta("Once the urgent matter is resolved, mediation is the most cost-effective way to agree long-term parenting arrangements.")
  + f"""
<h2 id="after-crisis">After the crisis — preventing it happening again</h2>
<p>An emergency order resolves the immediate situation but does not fix the underlying conflict. Unless the parents agree on sustainable arrangements, the same crisis is likely to repeat. This is where mediation adds the most value.</p>
<p>After an urgent hearing, courts routinely refer parties to family dispute resolution under the {cite('fcfcoa_fdr')} pathway. Even where there has been family violence, shuttle mediation (where the parties are in separate rooms) or legally assisted mediation can be appropriate if safety measures are in place.</p>
<p>A mediated parenting plan or consent orders should address the specific triggers that caused the crisis: handover logistics, communication protocols, travel restrictions, what happens if arrangements are not followed, and how disputes will be resolved in future. Building in a review mechanism — for example, returning to mediation in six months — can give both parents confidence that the arrangement will adapt as circumstances change.</p>
<p>If a recovery order was made, the court will usually list the matter for a further hearing to decide longer-term arrangements. The stronger your proposal for sustainable parenting, the more favourably the court will view your position.</p>
"""
  + inline_cta("Ready to build a stable parenting plan after the crisis? Our mediators specialise in high-conflict family situations.")
  + f"""
<h2 id="when-mediation-not-appropriate">When mediation is not appropriate</h2>
<p>Mediation is not suitable for every emergency parenting situation. Under the {cite('family_law_act')}, there are specific exemptions from the requirement to attempt family dispute resolution before filing court proceedings:</p>
<ul>
  <li>There are reasonable grounds to believe a child has been abused or is at risk of abuse</li>
  <li>Family violence is involved and attending mediation would put a party or child at risk</li>
  <li>The matter is urgent — a child's safety requires immediate court intervention</li>
  <li>A party is unable to participate effectively (for example, due to mental illness, distance or incapacity)</li>
</ul>
<p>These exemptions are recorded on the Section 60I certificate, which the family dispute resolution practitioner issues. Our <a href="/section-60i-certificate-guide/">Section 60I certificate guide</a> explains the four certificate types and when each applies.</p>
<p>Even when mediation is not appropriate now, it may become appropriate later once safety measures are in place. Many families that begin in crisis go on to mediate successfully once the immediate danger has passed and both parents have legal advice.</p>
"""
  + inline_cta("Not sure if mediation is safe for your situation? We can assess your circumstances confidentially and advise on your options.")
)

qa2 = [
  ("Can I get an emergency parenting order the same day?",
   "Yes, in some cases. If you file early in the day and the duty judge is available, a recovery order or injunction can be heard and made the same day. In practice, most urgent matters are listed within one to three business days."),
  ("What if my child has been taken interstate?",
   "The Federal Circuit and Family Court has national jurisdiction. A recovery order made in one state is enforceable across Australia. The Australian Federal Police can assist with locating and recovering a child across state borders."),
  ("Do I need a lawyer for an urgent application?",
   "You are not required to have a lawyer, but urgent applications are time-sensitive and evidence-intensive. A family lawyer experienced in urgent matters can prepare and file the application much faster than a self-represented person."),
  ("Can I put my child on the airport watchlist?",
   "Yes. You can apply directly to the Australian Federal Police to have your child placed on the Family Law Watchlist. This alerts the Australian Border Force to prevent the child from leaving Australia. There is no fee and it can be done immediately."),
  ("What happens after a recovery order is made?",
   "The Australian Federal Police or state police will locate and recover the child. The court will then list the matter for a further hearing to decide longer-term parenting arrangements. The parent who breached the orders may face penalties including fines, community service or imprisonment."),
  ("Is mediation possible after an emergency?",
   "Yes. Once the immediate crisis is resolved and safety measures are in place, mediation can help parents agree sustainable arrangements. Courts routinely refer parties to mediation after urgent hearings."),
]

post(
  "emergency-parenting-orders-australia",
  "Emergency Parenting Orders in Australia",
  "When a child is at risk or not returned, an urgent court application can secure safety within hours. Steps, evidence, costs and what to expect.",
  "Parenting",
  "Emergency parenting orders <em>in Australia</em>",
  "When a child is at immediate risk or has not been returned, the court can act within hours. This guide covers recovery orders, injunctions, the airport watchlist, evidence, costs and what to do after the crisis.",
  [("when-urgent", "When is a matter urgent?"),
   ("types-of-orders", "Types of emergency orders"),
   ("how-to-apply", "How to apply"),
   ("ex-parte", "Orders without notice"),
   ("evidence", "What evidence do you need?"),
   ("costs-timeframes", "Costs and timeframes"),
   ("after-crisis", "After the crisis"),
   ("when-mediation-not-appropriate", "When mediation is not appropriate")],
  body2, qa2,
  [("interim-parenting-orders-australia", "Interim Parenting Orders"),
   ("ex-not-following-parenting-orders", "Ex Not Following Orders"),
   ("domestic-violence-and-family-law", "Family Violence and Family Law"),
   ("child-refuses-to-see-other-parent", "Child Refuses Contact"),
   ("supervised-visitation-australia", "Supervised Visitation"),
   ("travelling-overseas-with-children-after-separation", "Overseas Travel After Separation")],
  read_min=11,
)
print("batch43 built")
