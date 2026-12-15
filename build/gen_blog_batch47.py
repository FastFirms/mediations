"""gen_blog_batch47.py: two new cornerstones.
1. separation-under-one-roof-australia
2. how-to-prepare-for-family-mediation-australia
Based on the Family Law Act 1975, FCFCOA guidance and Family Relationships
Online resources. General information, not legal advice."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from gen_blog import post, key_takeaway, inline_cta, callout
from authority_sources import cite

# ─────────────────────────────────────────────────────────────────────────────
# 1. Separation under one roof in Australia
# ─────────────────────────────────────────────────────────────────────────────
body1 = (
  key_takeaway("Yes — you can be legally separated while still living in the same house. "
               "Australian family law recognises separation under one roof, but you "
               "may need to prove the date your relationship ended. For a divorce "
               "application, the Federal Circuit and Family Court requires evidence that "
               "the marriage has broken down irretrievably and that you have lived "
               "separately and apart for at least 12 months — even if you shared "
               "the same address for some or all of that time.")
  + f"""
<h2 id="what-is-separation-under-one-roof">What is separation under one roof?</h2>
<p>Separation under one roof means a couple's relationship has ended but they continue living in the same house. It happens more often than people expect — housing costs, children's stability, mortgage commitments or simply having nowhere else to go can make an immediate physical move impossible.</p>
<p>The {cite('family_law_act')} does not require you to move out before you are considered separated. What matters is that the marital relationship has ended in substance, not that you have different addresses. The {cite('fcfcoa_one_roof')} guidance confirms this and explains what the court looks for.</p>
<p>Separation under one roof is relevant to three areas of family law: divorce (the 12-month separation period), property settlement (the date assets and liabilities are valued) and parenting (when new living arrangements need to be formalised). Getting the date right matters for all three.</p>
"""
  + inline_cta("Not sure whether you count as separated? Talk to us confidentially about your situation.")
  + f"""
<h2 id="proving-separation">How to prove the date of separation</h2>
<p>When both parties agree on the date, it is straightforward. Disputes arise when one person says the relationship ended earlier or later than the other remembers. Where you lived together throughout, the court needs more than just your word.</p>
<p>Evidence that helps establish the date includes:</p>
<ul>
  <li>Sleeping in separate bedrooms from a particular date.</li>
  <li>No longer sharing meals, household tasks or social activities as a couple.</li>
  <li>Telling family, friends or a counsellor that the relationship was over.</li>
  <li>Opening separate bank accounts or splitting finances.</li>
  <li>No longer attending events together as a couple.</li>
  <li>Ceasing any intimate relationship.</li>
  <li>One person consulting a lawyer or mediator about separation.</li>
</ul>
<p>No single factor is decisive. The court looks at the overall picture — a genuine change in the nature of the relationship, communicated to the other person, even if daily logistics overlap.</p>
"""
  + inline_cta("Need help documenting your separation date? A mediator can help you and your ex agree on the facts.")
  + f"""
<h2 id="divorce-application">Separation under one roof and divorce</h2>
<p>To apply for a divorce in Australia you must show the court that your marriage has broken down irretrievably and that you have been separated for at least 12 continuous months. If you lived at the same address for any part of that period, the {cite('fcfcoa')} requires additional evidence.</p>
<p>Specifically, you will need to file an affidavit explaining the living arrangements and how the relationship had ended despite sharing a roof. You will also need a supporting affidavit from a third party — someone who knew you both and can confirm the separation. This person might be a friend, relative, neighbour or colleague who observed the change.</p>
<figure class="tbl"><table><caption>Divorce application: standard separation vs under one roof</caption>
  <thead><tr><th>Requirement</th><th>Different addresses</th><th>Same address (under one roof)</th></tr></thead>
  <tbody>
    <tr><td>12-month separation period</td><td>Yes</td><td>Yes</td></tr>
    <tr><td>Application to FCFCOA</td><td>Yes</td><td>Yes</td></tr>
    <tr><td>Affidavit from applicant</td><td>Standard form</td><td>Detailed — explains living arrangements</td></tr>
    <tr><td>Third-party affidavit</td><td>Not required</td><td>Required — confirms separation occurred</td></tr>
    <tr><td>Court hearing</td><td>Often dispensed with</td><td>More likely to require attendance</td></tr>
    <tr><td>Filing fee (2026)</td><td>$1,060 (or $355 reduced)</td><td>Same</td></tr>
  </tbody>
</table></figure>
<p class="source-note">Filing fees are set by the {cite('fcfcoa_fees')} and may change. Check the current schedule before applying.</p>
"""
  + inline_cta("Planning to apply for divorce after separating under one roof? Book a free consultation to understand what evidence you need.")
  + f"""
<h2 id="property-settlement">How it affects property settlement</h2>
<p>The date of separation also matters for <a href="/property-settlement-after-separation/">property settlement</a>. Contributions made after separation are assessed differently from contributions during the relationship, and the value of the asset pool is usually calculated close to the date of hearing or agreement — but what each person did with money and assets after separation can be scrutinised.</p>
<p>When you live under one roof, the financial lines can blur. Continuing to pay into a joint mortgage, share grocery costs or maintain a shared credit card does not mean you are still together — but it can complicate arguments about post-separation contributions if records are unclear.</p>
<p>Practical steps that help:</p>
<ul>
  <li>Open a separate bank account as soon as possible after the separation date.</li>
  <li>Keep a written record of who pays which bills from that date.</li>
  <li>If you continue paying the mortgage jointly, note each person's share.</li>
  <li>Agree in writing on interim household expenses — a mediator can help structure this.</li>
</ul>
"""
  + inline_cta("Living together but separated? A property mediator can help you sort out finances without moving out first.")
  + f"""
<h2 id="children-parenting">Children and parenting arrangements</h2>
<p>Many parents separate under one roof specifically to minimise disruption for the children. This can work well in the short term, but it also creates challenges. Children may not understand that the relationship has ended, boundaries between parents can be unclear, and it becomes harder to establish the independent routines that a <a href="/parenting-plans-guide/">parenting plan</a> will eventually need.</p>
<p>If you are separated under one roof with children, consider:</p>
<ul>
  <li>Telling the children in age-appropriate language that the relationship has changed, even if the living situation has not.</li>
  <li>Creating separate parenting routines — for example, one parent does school mornings, the other does bedtime — so the children experience the new structure gradually.</li>
  <li>Starting to draft a parenting plan that covers what happens now and what happens when one parent eventually moves out.</li>
  <li>Keeping conflict away from the children — shared spaces make this harder, so agree on ground rules early.</li>
</ul>
"""
  + inline_cta("Need a parenting plan that works while you're still under one roof? Talk to a family mediator.")
  + f"""
<h2 id="practical-tips">Practical tips for living under one roof</h2>
<figure class="tbl"><table><caption>Making separation under one roof manageable</caption>
  <thead><tr><th>Area</th><th>What to do</th><th>Why it matters</th></tr></thead>
  <tbody>
    <tr><td>Sleeping</td><td>Move to separate bedrooms</td><td>Clearest single indicator of separation</td></tr>
    <tr><td>Finances</td><td>Open separate accounts; split bills in writing</td><td>Protects both parties and simplifies property settlement</td></tr>
    <tr><td>Social life</td><td>Attend events separately; tell close contacts</td><td>Builds third-party evidence of the separation date</td></tr>
    <tr><td>Household tasks</td><td>Stop doing each other's laundry, cooking, shopping</td><td>Demonstrates the relationship has changed in substance</td></tr>
    <tr><td>Communication</td><td>Keep exchanges practical and child-focused</td><td>Reduces conflict and models healthy boundaries for children</td></tr>
    <tr><td>Legal steps</td><td>See a lawyer or mediator; put the date in writing</td><td>Creates a contemporaneous record of when separation began</td></tr>
  </tbody>
</table></figure>
<p>None of this needs to be hostile. Many couples manage a respectful transition under one roof, especially when they agree on a rough timeline for one person to move out and use that period to sort out finances and parenting through mediation rather than waiting for court.</p>
"""
  + inline_cta("Ready to start sorting things out while you're still living together? Book a free consultation.")
  + f"""
<h2 id="how-long">How long can you stay separated under one roof?</h2>
<p>There is no legal time limit. Some couples live under one roof for a few weeks while arrangements are made; others stay for a year or more — sometimes long enough to complete the 12-month separation period needed for divorce without either person moving out.</p>
<p>The risk of staying too long is that the lines blur. If you resume the relationship — even briefly — the 12-month clock may restart. A short reconciliation of up to three months is allowed under the Act without resetting the period, but anything beyond that starts the count again.</p>
<p>If you are considering staying under one roof, get advice early. {cite('legal_aid')} commissions and community legal centres can help, and the {cite('frc')} can connect you with family dispute resolution services in your area.</p>
"""
  + inline_cta("Don't wait until things get difficult. Talk to a mediator now about a plan for the transition.")
  + f"""
<h2 id="getting-help">Where to get help</h2>
<p>If you are living with your ex-partner and considering separation — or already separated but unsure how to move forward — these resources can help:</p>
<ul>
  <li>The {cite('fcfcoa_one_roof')} guidance explains what the court expects when you apply for divorce after separating under one roof.</li>
  <li>{cite('frc')} can connect you with a Family Relationship Centre for counselling, mediation and practical support.</li>
  <li>{cite('legal_aid')} commissions in each state provide free or low-cost legal advice about separation, property and parenting.</li>
  <li>{cite('moneysmart_separation')} has practical guidance on managing money during and after separation.</li>
</ul>
<p>A family mediator can help you agree on living arrangements, finances and parenting while you are still under one roof — often making the transition smoother for everyone, especially children.</p>
"""
  + inline_cta("Talk to us today about making separation under one roof work for your family.")
)

qa1 = [
  ("Can you be legally separated while living in the same house in Australia?",
   "Yes. Australian family law recognises separation under one roof. What matters is that the relationship has ended in substance — you do not need to live at different addresses to be considered separated."),
  ("How do you prove separation under one roof for divorce?",
   "You need to file a detailed affidavit explaining the living arrangements and how the relationship ended, plus a supporting affidavit from a third party who can confirm the separation. Evidence includes separate bedrooms, separate finances, and no longer socialising as a couple."),
  ("Does the 12-month separation period still apply if you live together?",
   "Yes. You must still be separated for at least 12 continuous months before applying for divorce. Living under one roof does not change the timeframe — it only changes the evidence required."),
  ("Does separation under one roof affect property settlement?",
   "The date of separation affects how contributions are assessed and can influence the division of assets. Keeping clear financial records from the separation date is important when you share a household."),
  ("Can you reconcile briefly without resetting the 12-month period?",
   "Yes. The Family Law Act allows a reconciliation of up to three months without restarting the 12-month separation period. If the reconciliation lasts longer than three months, the clock resets."),
]

post(
  "separation-under-one-roof-australia",
  "Separation Under One Roof in Australia",
  "Can you be separated while living together in Australia? How to prove it for divorce, property settlement tips, and practical advice for sharing a home.",
  "Separation",
  "Separation under one roof <em>in Australia</em>",
  "Many couples separate but keep living in the same house. This guide explains how separation under one roof works legally, what evidence you need for divorce, how it affects property and parenting, and practical tips for the transition.",
  [("what-is-separation-under-one-roof", "What is separation under one roof?"),
   ("proving-separation", "How to prove the date"),
   ("divorce-application", "Divorce application"),
   ("property-settlement", "Property settlement"),
   ("children-parenting", "Children and parenting"),
   ("practical-tips", "Practical tips"),
   ("how-long", "How long can you stay?"),
   ("getting-help", "Where to get help")],
  body1, qa1,
  [("separation-guide", "Separation Guide"),
   ("how-to-get-a-divorce-in-australia-a-step-by-step-guide", "How to Get a Divorce"),
   ("property-settlement-after-separation", "Property Settlement After Separation"),
   ("should-i-move-out-of-the-family-home", "Should I Move Out of the Family Home?"),
   ("parenting-plans-guide", "Parenting Plans Guide"),
   ("who-pays-bills-during-separation", "Who Pays Bills During Separation?")],
  read_min=9,
)

# ─────────────────────────────────────────────────────────────────────────────
# 2. How to prepare for family mediation in Australia
# ─────────────────────────────────────────────────────────────────────────────
body2 = (
  key_takeaway("Good preparation is the single biggest factor in a successful family "
               "mediation. Before your session, gather your financial documents, write "
               "down your priorities (and your non-negotiables), think about what your "
               "ex-partner is likely to want, and understand the process so you can "
               "focus on solutions rather than surprises. A well-prepared participant "
               "is more likely to reach an agreement — and less likely to need court.")
  + f"""
<h2 id="why-preparation-matters">Why preparation matters</h2>
<p>Mediation works best when both people come ready to negotiate. That does not mean having a fixed position you refuse to move from — it means understanding the issues, knowing your numbers, and being clear about what matters most to you and your children.</p>
<p>Research from the {cite('aifs')} consistently shows that families who reach agreement in mediation report higher satisfaction and better compliance than those who have orders imposed by a court. Preparation is what turns a conversation into an agreement.</p>
<p>This guide covers what to do before a family mediation session — whether it is about parenting, property or both. It applies to private mediation, Family Relationship Centre sessions and lawyer-assisted mediation alike.</p>
"""
  + inline_cta("Want help getting ready for mediation? Book a free consultation and we'll walk you through it.")
  + f"""
<h2 id="documents-to-gather">Documents to gather before mediation</h2>
<p>If your mediation involves property or finances, you will need to exchange financial disclosure. Even if the session is primarily about parenting, having a clear picture of your financial situation helps you make realistic proposals. The {cite('fcfcoa_disclosure')} sets out the duty of full and frank disclosure that applies whether you settle in mediation or go to court.</p>
<figure class="tbl"><table><caption>Financial documents checklist for mediation</caption>
  <thead><tr><th>Category</th><th>Documents to gather</th><th>Why it matters</th></tr></thead>
  <tbody>
    <tr><td>Income</td><td>Last 2 tax returns, recent payslips, business financials</td><td>Establishes earning capacity for property and support</td></tr>
    <tr><td>Property</td><td>Title searches, recent valuations or appraisals, mortgage statements</td><td>Identifies the family home's equity position</td></tr>
    <tr><td>Superannuation</td><td>Latest member statements for all funds</td><td>Super is usually the second-largest asset after the home</td></tr>
    <tr><td>Bank accounts</td><td>Statements for all accounts (joint and individual) for the last 12 months</td><td>Shows savings, spending patterns and any post-separation movements</td></tr>
    <tr><td>Debts</td><td>Credit card statements, personal loans, HECS-HELP balance, car finance</td><td>Debts reduce the net property pool</td></tr>
    <tr><td>Insurance</td><td>Life, income protection, health insurance policies</td><td>May be relevant to future needs and ongoing costs</td></tr>
    <tr><td>Children's expenses</td><td>School fees, childcare, extracurricular costs, medical</td><td>Informs child support and parenting cost-sharing</td></tr>
  </tbody>
</table></figure>
<p>You do not need to have everything perfectly organised before the first session — your mediator will tell you what is essential. But the more you bring, the more productive the conversation will be.</p>
"""
  + inline_cta("Not sure which documents you need? Our intake team can send you a personalised checklist.")
  + f"""
<h2 id="know-your-priorities">Know your priorities — and your limits</h2>
<p>Before mediation, sit down and write out three things:</p>
<ol>
  <li><strong>Your ideal outcome</strong> — what would the best realistic result look like?</li>
  <li><strong>Your non-negotiables</strong> — what can you absolutely not accept? Keep this list short and genuine.</li>
  <li><strong>Your flexibility zone</strong> — where are you willing to compromise to reach an agreement?</li>
</ol>
<p>Most successful mediations happen in the flexibility zone. If you go in with only non-negotiables, there is no room to move. If you go in with no boundaries, you may agree to something you regret. The goal is to know the difference before you sit down.</p>
<p>For parenting matters, think about what your children actually need, not just what you want. Children benefit from a stable routine, meaningful time with both parents (where safe), and parents who can communicate without conflict. A <a href="/parenting-plans-guide/">parenting plan</a> that works in practice is worth more than one that looks fair on paper but falls apart in the first school holidays.</p>
"""
  + inline_cta("Struggling to separate what you want from what you need? A pre-mediation consultation can help you clarify.")
  + f"""
<h2 id="understand-the-process">Understand the mediation process</h2>
<p>Knowing what to expect removes anxiety and lets you focus on the substance. While every mediator runs sessions slightly differently, most family mediations follow a similar structure:</p>
<figure class="tbl"><table><caption>Typical family mediation session structure</caption>
  <thead><tr><th>Stage</th><th>What happens</th><th>Your role</th></tr></thead>
  <tbody>
    <tr><td>Intake and screening</td><td>Mediator meets each person separately to assess suitability and safety</td><td>Be honest about any concerns, including family violence</td></tr>
    <tr><td>Opening statements</td><td>Each person outlines the issues and what they hope to achieve</td><td>Stay calm, factual and forward-looking</td></tr>
    <tr><td>Issue identification</td><td>Mediator helps both parties agree on what needs to be resolved</td><td>Listen to your ex-partner's concerns — you may learn something</td></tr>
    <tr><td>Exploration and negotiation</td><td>Options are generated, tested and refined</td><td>Propose solutions, not just problems</td></tr>
    <tr><td>Private sessions (caucus)</td><td>Mediator may meet each person separately to work through sticking points</td><td>Use this time to reality-test your position</td></tr>
    <tr><td>Agreement</td><td>Terms are written up and signed</td><td>Read carefully — you can take it to a lawyer before signing</td></tr>
  </tbody>
</table></figure>
<p>Family Relationship Centres funded by the {cite('ag_frc')} offer free or low-cost mediation for parenting disputes. Private mediators often handle both parenting and property in a single process, which can be more efficient when both need resolving.</p>
"""
  + inline_cta("First time in mediation? Book a free consultation and we'll explain exactly how our process works.")
  + f"""
<h2 id="think-about-their-perspective">Think about your ex-partner's perspective</h2>
<p>This is uncomfortable advice, but it is the most effective preparation you can do. Before mediation, ask yourself:</p>
<ul>
  <li>What is my ex-partner most worried about?</li>
  <li>What do they value most — time with the children, financial security, the family home, certainty?</li>
  <li>What would they see as a fair outcome?</li>
  <li>Where are they likely to be flexible, and where will they dig in?</li>
</ul>
<p>You do not have to agree with their perspective. But understanding it helps you propose solutions they might actually accept, which is how agreements get made. Mediation is not about winning — it is about finding an outcome both people can live with.</p>
"""
  + inline_cta("Worried about how your ex will approach mediation? We screen and prepare both parties to keep the process productive.")
  + f"""
<h2 id="emotional-preparation">Emotional preparation</h2>
<p>Mediation can be stressful. You are discussing some of the most important decisions of your life with someone you are in conflict with. Some practical steps that help:</p>
<ul>
  <li><strong>Get support beforehand.</strong> Talk to a counsellor, a trusted friend or a family member. The {cite('frc')} can connect you with free counselling services.</li>
  <li><strong>Sleep and eat well</strong> before the session. Fatigue and low blood sugar make everything harder.</li>
  <li><strong>Plan your transport and childcare.</strong> Arriving flustered because you could not find parking or had to rush from drop-off makes a poor start.</li>
  <li><strong>Bring a support person</strong> if the mediator allows it. Some services permit a friend or family member to wait nearby, even if they do not sit in the room.</li>
  <li><strong>Know your triggers.</strong> If certain topics or behaviours from your ex-partner upset you, plan how you will respond. A pause, a deep breath, or asking the mediator for a break are all acceptable.</li>
</ul>
<p>If there is a history of <a href="/domestic-violence-and-family-law/">family violence</a>, tell the mediator during intake. Mediators are trained to screen for safety risks and can offer <a href="/shuttle-mediation-guide/">shuttle mediation</a> (separate rooms) or other adjustments to keep the process safe.</p>
"""
  + inline_cta("Feeling anxious about your upcoming session? Our mediators are trained to make the process as comfortable as possible.")
  + f"""
<h2 id="legal-advice">Should you get legal advice before mediation?</h2>
<p>Yes — if you can. You do not need a lawyer to attend mediation, but getting legal advice beforehand helps you understand your rights, the likely range of outcomes, and whether a proposal is reasonable. Many people find that one or two sessions with a family lawyer before mediation is the most cost-effective legal spending they do.</p>
<p>{cite('legal_aid')} commissions in each state offer free or low-cost advice for eligible people. Community legal centres can also help. If you cannot afford private legal advice, at minimum read the {cite('fcfcoa')}'s self-help resources on the issues relevant to your matter.</p>
<p>Some mediations are lawyer-assisted, meaning both parties bring their lawyer to the session. This is more common for property and financial matters, especially where the pool is complex. Your mediator can advise whether lawyer-assisted mediation is appropriate for your situation.</p>
"""
  + inline_cta("Want to make sure you're legally prepared? We can connect you with a family lawyer before your mediation.")
  + f"""
<h2 id="on-the-day">On the day: a quick checklist</h2>
<figure class="tbl"><table><caption>Mediation day checklist</caption>
  <thead><tr><th>Item</th><th>Details</th></tr></thead>
  <tbody>
    <tr><td>Documents</td><td>Financial documents, any existing court orders, your parenting plan draft</td></tr>
    <tr><td>Notes</td><td>Your priorities list, questions for the mediator, proposed schedules or figures</td></tr>
    <tr><td>Identification</td><td>Photo ID if attending for the first time</td></tr>
    <tr><td>Practical</td><td>Water, snacks, phone charger, tissues</td></tr>
    <tr><td>Mindset</td><td>Focus on solutions, not blame. Listen as much as you speak</td></tr>
    <tr><td>Contact</td><td>Your lawyer's phone number in case you want to check something during a break</td></tr>
  </tbody>
</table></figure>
<p>Arrive a few minutes early. If you are attending <a href="/online-mediation-australia/">online mediation</a>, test your internet connection, camera and microphone beforehand, and find a quiet, private space where you will not be interrupted.</p>
"""
  + inline_cta("Ready to book your mediation session? Start with a free consultation to make sure you're fully prepared.")
)

qa2 = [
  ("What documents do I need for family mediation?",
   "For property mediation, gather tax returns, payslips, bank statements, superannuation statements, mortgage documents and any valuations. For parenting mediation, bring any existing court orders, a draft parenting schedule and a list of the children's expenses and routines."),
  ("Should I get legal advice before family mediation?",
   "Yes, if you can. Legal advice helps you understand your rights and the likely range of outcomes so you can assess proposals during mediation. Legal Aid and community legal centres offer free or low-cost advice for eligible people."),
  ("How should I behave during family mediation?",
   "Stay calm, listen to the other person, focus on solutions rather than blame, and be willing to compromise where you can. If you need a break, ask the mediator. Avoid personal attacks — they shut down negotiation."),
  ("Can I bring a lawyer to family mediation?",
   "Yes. Some mediations are lawyer-assisted, with both parties bringing their lawyer. This is more common for property and financial matters. Your mediator can advise whether it is appropriate for your situation."),
  ("What if I'm not prepared and mediation is soon?",
   "Contact your mediator and ask what is essential for the first session. Most mediators would rather you come partially prepared than postpone indefinitely. The first session is often about identifying issues, with detailed negotiation in later sessions."),
  ("How long does preparation for mediation take?",
   "Allow one to two weeks to gather financial documents and get legal advice. Emotional preparation — thinking through priorities, understanding the process and managing anxiety — is just as important and can begin as soon as mediation is booked."),
]

post(
  "how-to-prepare-for-family-mediation-australia",
  "How to Prepare for Family Mediation (AU Guide)",
  "Practical steps to prepare for family mediation in Australia — documents, priorities, what to expect, and how to get the best outcome for your family.",
  "Mediation",
  "How to prepare for family <em>mediation</em>",
  "Good preparation makes the difference between a mediation that reaches agreement and one that stalls. This guide covers what documents to gather, how to set your priorities, what the process looks like, and how to walk in ready to negotiate.",
  [("why-preparation-matters", "Why preparation matters"),
   ("documents-to-gather", "Documents to gather"),
   ("know-your-priorities", "Know your priorities"),
   ("understand-the-process", "Understand the process"),
   ("think-about-their-perspective", "Their perspective"),
   ("emotional-preparation", "Emotional preparation"),
   ("legal-advice", "Legal advice first?"),
   ("on-the-day", "On the day checklist")],
  body2, qa2,
  [("what-is-mediation-in-family-law", "What Is Mediation in Family Law?"),
   ("how-long-does-mediation-take", "How Long Does Mediation Take?"),
   ("how-much-does-mediation-cost", "How Much Does Mediation Cost?"),
   ("property-settlement-mediation-guide", "Property Settlement Mediation Guide"),
   ("co-parenting-mediation", "Co-Parenting Mediation"),
   ("what-happens-if-mediation-fails", "What Happens If Mediation Fails?")],
  read_min=10,
)
