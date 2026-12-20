"""gen_blog_batch48.py: two new cornerstones.
1. child-support-care-percentage-australia
2. family-law-time-limits-australia
Based on the Family Law Act 1975, Child Support (Assessment) Act 1989 and
Services Australia guidance. General information, not legal advice."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from gen_blog import post, key_takeaway, inline_cta, callout
from authority_sources import cite

# ─────────────────────────────────────────────────────────────────────────────
# 1. Child support care percentage in Australia
# ─────────────────────────────────────────────────────────────────────────────
body1 = (
  key_takeaway("Your care percentage is the share of nights a child spends in your care "
               "each year. Services Australia converts it into a cost percentage, then "
               "compares that with your share of the parents' combined income. The bigger "
               "the gap between your income share and your cost share, the more child "
               "support flows one way. Small changes in nights, especially around the "
               "14%, 35%, 48% and 65% thresholds, can change the assessment a lot.")
  + f"""
<h2 id="what-is-care-percentage">What is a care percentage?</h2>
<p>In the Australian child support scheme, a <strong>care percentage</strong> measures how much of the year a child is in each parent's care. It is usually worked out by counting the nights the child is expected to spend with each parent over a 12-month period, then turning that into a percentage of 365 nights.</p>
<p>The care percentage matters because the formula assumes that a parent who has the child overnight is already meeting part of the child's costs directly: food, housing, transport and everyday spending. {cite('services_australia_cs')} uses the care percentage to work out each parent's <em>cost percentage</em>, which is the share of the child's costs they are treated as covering through care.</p>
<p>The care percentage is separate from <a href="/sole-parental-responsibility-australia/">parental responsibility</a>, which is about who makes major long-term decisions. A parent can share decision-making equally and still have a much smaller care percentage, or the other way round.</p>
"""
  + inline_cta("Working out a care schedule that suits your children? A mediator can help you agree on nights before the numbers become a dispute.")
  + f"""
<h2 id="how-care-is-calculated">How care is calculated</h2>
<p>Services Australia normally relies on the care arrangement that applies: a <a href="/parenting-plans-guide/">parenting plan</a>, parenting orders, or the pattern of care actually happening. Where a written plan or orders exist and are being followed, the assessment usually uses the nights set out in them. Where there is no agreement, or the pattern on paper differs from reality, it looks at the care that is actually occurring.</p>
<p>Some practical points:</p>
<ul>
  <li><strong>Nights, not hours.</strong> The usual measure is overnight care. Daytime-only time with a child normally does not lift a care percentage unless it is substantial and Services Australia decides to count it in hours.</li>
  <li><strong>Over 12 months.</strong> A fortnightly rotation is projected over a full year, so holiday periods and special days are included if your plan or orders deal with them.</li>
  <li><strong>Each child separately.</strong> Where siblings have different arrangements, each child has their own care percentage.</li>
  <li><strong>Changes must be reported.</strong> If the care pattern changes, either parent should tell Services Australia promptly. The new percentage usually takes effect from the date of the change if it is reported in time.</li>
</ul>
<p>The legal framework sits in the Child Support (Assessment) Act, which works alongside the {cite('family_law_act')}. Parenting arrangements are made under family law; child support follows them.</p>
"""
  + inline_cta("Not sure what your current arrangement counts as? Book a free consultation and we'll walk through it with you.")
  + f"""
<h2 id="care-and-cost-table">Care percentage and cost percentage table</h2>
<p>This is the core of how care feeds into the formula. The care percentage is converted to a cost percentage using fixed bands:</p>
<figure class="tbl"><table><caption>How care percentage converts to cost percentage</caption>
  <thead><tr><th>Nights per year (approx.)</th><th>Care percentage</th><th>Care level</th><th>Cost percentage</th></tr></thead>
  <tbody>
    <tr><td>0–51</td><td>0% to less than 14%</td><td>Below regular care</td><td>0%</td></tr>
    <tr><td>52–127</td><td>14% to less than 35%</td><td>Regular care</td><td>24%</td></tr>
    <tr><td>128–175</td><td>35% to less than 48%</td><td>Shared care</td><td>25% plus 2% for each percentage point over 35%</td></tr>
    <tr><td>176–189</td><td>48% to 52%</td><td>Shared care</td><td>50%</td></tr>
    <tr><td>190–237</td><td>More than 52% to 65%</td><td>Shared care</td><td>51% plus 2% for each percentage point over 53%</td></tr>
    <tr><td>238–313</td><td>More than 65% to 86%</td><td>Primary care</td><td>76%</td></tr>
    <tr><td>314–365</td><td>More than 86% to 100%</td><td>Major care</td><td>100%</td></tr>
  </tbody>
</table></figure>
<p class="source-note">Bands as published by {cite('services_australia_cs')}. Night counts are rounded guides; always check your own assessment.</p>
<p>The flat bands explain why parents sometimes focus closely on a handful of nights. Moving from 51 to 52 nights a year takes a parent from a 0% to a 24% cost percentage. Within the shared-care band, each extra percentage point of care moves the cost percentage by two points.</p>
"""
  + inline_cta("Arguing over a few nights a year? Mediation keeps the focus on what works for the children, not just the formula.")
  + f"""
<h2 id="how-it-affects-child-support">How care affects the amount you pay or receive</h2>
<p>The child support formula has several steps, but the key comparison is simple:</p>
<ol>
  <li>Each parent's taxable income is adjusted, and a self-support amount (indexed each year) is deducted.</li>
  <li>The two adjusted incomes are added together to find the combined income.</li>
  <li>Each parent's <strong>income percentage</strong> is their share of the combined income.</li>
  <li>Each parent's <strong>cost percentage</strong> comes from the care table above.</li>
  <li>Income percentage minus cost percentage gives the <strong>child support percentage</strong>. A parent with a positive result pays child support to the other.</li>
  <li>The child support percentage is applied to the cost of the children, which is set from published tables based on combined income and the children's ages.</li>
</ol>
<figure class="tbl"><table><caption>Worked example: same incomes, different care</caption>
  <thead><tr><th>Scenario</th><th>Parent A income share</th><th>Parent A care</th><th>Parent A cost %</th><th>Child support % (A)</th><th>Result</th></tr></thead>
  <tbody>
    <tr><td>Every second weekend</td><td>60%</td><td>~15% (55 nights)</td><td>24%</td><td>36%</td><td>A pays B</td></tr>
    <tr><td>Weekends plus half holidays</td><td>60%</td><td>~30% (110 nights)</td><td>24%</td><td>36%</td><td>A pays B (unchanged)</td></tr>
    <tr><td>5 nights a fortnight</td><td>60%</td><td>~36% (131 nights)</td><td>27%</td><td>33%</td><td>A pays B (less)</td></tr>
    <tr><td>Week about</td><td>60%</td><td>50% (182 nights)</td><td>50%</td><td>10%</td><td>A pays B (much less)</td></tr>
  </tbody>
</table></figure>
<p class="source-note">Simplified illustration only. Real assessments also consider other children, multiple cases and other adjustments. Use the Services Australia estimator for your own figures.</p>
<p>Notice the second row: increasing care from 15% to 30% does not change the result at all, because both sit in the same 24% band. That is often a surprise, and it is one reason why care arrangements should be built around the children rather than around the assessment.</p>
"""
  + inline_cta("Want to understand how a proposed schedule might affect child support before you agree to it? Talk to us.")
  + f"""
<h2 id="ftb-and-centrelink">Care percentage, Family Tax Benefit and Centrelink</h2>
<p>The same care percentage is generally used for Family Tax Benefit. A parent usually needs at least 35% care to share in FTB for that child, and a parent with less than 35% care may still have access to some related assistance in limited circumstances. See our guide to <a href="/centrelink-after-separation/">Centrelink after separation</a> for more detail.</p>
<p>Because one number drives both child support and family payments, a change in care can affect your household budget twice. It is worth modelling both before you sign a parenting plan or consent orders.</p>
"""
  + inline_cta("Separating and trying to plan your budget? We can help you and your ex agree a care and cost-sharing arrangement together.")
  + f"""
<h2 id="when-care-does-not-match-orders">When actual care doesn't match the plan</h2>
<p>A common source of conflict is when the care on paper is not what happens in practice. One parent may stop using their time, or a child may start spending more nights at one house.</p>
<ul>
  <li>If care has genuinely changed, either parent can tell Services Australia and ask for the care percentage to be updated.</li>
  <li>If there are parenting orders or a written plan and one parent is not following them, Services Australia may keep using the agreed care for a period while the other parent takes reasonable steps to have the arrangement followed. After that, it may assess the care actually occurring.</li>
  <li>Keep a simple calendar of nights. It is the best evidence if the care percentage is disputed.</li>
</ul>
<p>If you disagree with a care decision, you can object within the time limits Services Australia sets out, and then seek external review. Many disputes are better solved by first talking through why the pattern changed. Our guide on <a href="/ex-not-following-parenting-orders/">an ex not following parenting orders</a> covers the parenting side.</p>
"""
  + callout("A note on safety",
            "If a change in care is linked to family violence or a child's safety, put safety first. Call 000 in an emergency and contact 1800RESPECT on 1800 737 732. Mediation may not be suitable, and exemptions apply. See our <a href=\"/domestic-violence-and-family-law/\">family violence guide</a>.")
  + inline_cta("Care has drifted from your plan? A mediator can help you update arrangements without going back to court.")
  + f"""
<h2 id="agreements-and-mediation">Agreeing on care and child support in mediation</h2>
<p>Parents do not have to leave child support entirely to the formula. You can agree on care arrangements in a parenting plan, and agree on child support through a limited or binding child support agreement, or through non-agency payments such as school fees. {cite('sa_non_agency')} explains how these payments can be credited against an assessment.</p>
<p>Mediation is often the most practical place to have that conversation, because care and money are linked. A mediator can help you:</p>
<ul>
  <li>build a care schedule around school, work, travel distance and the children's ages;</li>
  <li>understand how that schedule will likely flow through to child support and FTB;</li>
  <li>agree on extra costs, such as school fees and activities, that the formula does not specifically cover;</li>
  <li>put everything in writing so it can become a parenting plan or, with legal advice, consent orders.</li>
</ul>
<p>If special circumstances mean the formula gives an unfair result, you can also ask Services Australia to {cite('sa_change_assessment')}.</p>
"""
  + inline_cta("Ready to agree care and costs in one conversation? Book a free consultation with a family mediator.")
  + f"""
<h2 id="getting-help">Where to get help</h2>
<p>Useful starting points:</p>
<ul>
  <li>{cite('services_australia_cs')} for the care and cost tables, the online estimator and how to report changes.</li>
  <li>{cite('frc')} for information about parenting arrangements and Family Relationship Centres.</li>
  <li>{cite('legal_aid')} for free or low-cost legal advice about child support and parenting orders.</li>
  <li>Research from the {cite('aifs')} on post-separation parenting and shared care.</li>
</ul>
<p>Family lawyers and mediators work well together here. A lawyer can advise on your rights and any agreement's binding effect; a mediator can help the two of you reach an arrangement you can both live with, without court. You can also read our broader <a href="/child-support-guide/">child support guide</a>.</p>
"""
  + inline_cta("Questions about care percentages and child support? Talk to our team in confidence.")
)

qa1 = [
  ("What is a care percentage in child support?",
   "It is the share of nights a child spends with each parent over a year. Services Australia converts it into a cost percentage, which is then compared with each parent's income share to work out child support."),
  ("How many nights is 35% care?",
   "Around 128 nights a year, or roughly five nights a fortnight. At 35% care a parent enters the shared-care band, and it is usually also the level at which a parent can share in Family Tax Benefit."),
  ("Does more time with my child always reduce child support?",
   "Not always. Between 14% and 35% care the cost percentage stays fixed at 24%, so extra nights within that band do not change the assessment. Changes in the shared-care band have a bigger effect."),
  ("What if my ex isn't following the care arrangement?",
   "Tell Services Australia. Where a plan or orders exist, it may keep using the agreed care for a period while you take reasonable steps to have it followed, and then assess the actual care. Keep a record of nights."),
  ("Can we agree on child support ourselves?",
   "Yes. Parents can make a limited or binding child support agreement, or agree on non-agency payments. Binding agreements need independent legal advice for each parent. Mediation is a practical place to work out the terms."),
]

post(
  "child-support-care-percentage-australia",
  "Child Support Care Percentage Explained (Australia)",
  "How care percentage works in Australian child support: the night thresholds, cost percentage table, worked examples and how to agree care in mediation.",
  "Child support",
  "Child support care percentage <em>explained simply</em>",
  "The number of nights your child spends with you is one of the biggest drivers of child support. Here is how the care percentage works, where the thresholds sit, and how to agree on arrangements calmly.",
  [("what-is-care-percentage", "What is a care percentage?"),
   ("how-care-is-calculated", "How care is calculated"),
   ("care-and-cost-table", "Care and cost table"),
   ("how-it-affects-child-support", "How it affects the amount"),
   ("ftb-and-centrelink", "FTB and Centrelink"),
   ("when-care-does-not-match-orders", "When care doesn't match"),
   ("agreements-and-mediation", "Agreements and mediation"),
   ("getting-help", "Where to get help")],
  body1, qa1,
  [("child-support-guide", "Child Support Guide"),
   ("parenting-plans-guide", "Parenting Plans Guide"),
   ("centrelink-after-separation", "Centrelink After Separation"),
   ("who-pays-school-fees-after-separation", "Who Pays School Fees?"),
   ("child-support-arrears-australia", "Child Support Arrears"),
   ("co-parenting-mediation", "Co-Parenting Mediation")],
  read_min=9,
)

# ─────────────────────────────────────────────────────────────────────────────
# 2. Family law time limits in Australia
# ─────────────────────────────────────────────────────────────────────────────
body2 = (
  key_takeaway("The two family law deadlines most people need to know are 12 months and "
               "2 years. Married couples must start property or spousal maintenance "
               "proceedings within 12 months of their divorce taking effect. De facto "
               "couples have 2 years from the date they separated. Miss either and you "
               "need the court's permission, which is not guaranteed. Parenting matters "
               "have no equivalent deadline, but appeals and reviews have short ones.")
  + f"""
<h2 id="why-time-limits-matter">Why family law time limits matter</h2>
<p>Time limits are one of the few parts of family law with almost no flexibility. They exist so that people can eventually move on with certainty. But they also catch people out, especially those who separated amicably, divided things informally and never formalised the arrangement.</p>
<p>The key limits are set by the {cite('family_law_act')}. Some apply to starting court proceedings; others apply to appealing a decision or objecting to a child support assessment. Knowing which clock is running, and when it started, is the first step.</p>
<p>The good news is that most deadlines are long enough to resolve matters through mediation first. The risk is leaving it so late that the pressure of the deadline pushes you towards court rather than agreement.</p>
"""
  + inline_cta("Not sure which deadline applies to you? Book a free consultation and we'll help you map out your timeline.")
  + f"""
<h2 id="time-limits-table">Key family law time limits at a glance</h2>
<figure class="tbl"><table><caption>Australian family law time limits (summary)</caption>
  <thead><tr><th>Matter</th><th>Time limit</th><th>Clock starts</th></tr></thead>
  <tbody>
    <tr><td>Apply for divorce</td><td>Not before 12 months' separation</td><td>Date of separation</td></tr>
    <tr><td>Property settlement (married)</td><td>Within 12 months</td><td>Divorce order takes effect</td></tr>
    <tr><td>Spousal maintenance (married)</td><td>Within 12 months</td><td>Divorce order takes effect</td></tr>
    <tr><td>Property settlement (de facto)</td><td>Within 2 years</td><td>Date of separation</td></tr>
    <tr><td>De facto maintenance</td><td>Within 2 years</td><td>Date of separation</td></tr>
    <tr><td>Parenting orders</td><td>No time limit (until child turns 18)</td><td>N/A</td></tr>
    <tr><td>Appeal a final family law decision</td><td>Generally 28 days</td><td>Date orders were made</td></tr>
    <tr><td>Object to a child support decision</td><td>Generally 28 days (90 days if overseas)</td><td>Date you were notified</td></tr>
    <tr><td>Family dispute resolution certificate</td><td>Generally filed within 12 months of issue</td><td>Date certificate issued</td></tr>
  </tbody>
</table></figure>
<p class="source-note">Summary only. Western Australia has its own court for de facto matters and some local differences. Confirm your deadline with the {cite('fcfcoa')} or a family lawyer.</p>
"""
  + inline_cta("Close to a deadline? Talk to us now about resolving things through mediation before the clock runs out.")
  + f"""
<h2 id="married-couples">Married couples: the 12-month rule</h2>
<p>For married couples, the property and spousal maintenance clock does <strong>not</strong> start at separation. It starts when the divorce order takes effect, which is usually one month and one day after the divorce hearing. From that date you have 12 months to file an application for property or maintenance orders.</p>
<p>This catches people who divorce quickly and assume the money side can wait. A divorce is only the legal end of the marriage. It does not divide property, split superannuation or deal with maintenance. If you apply for a divorce before property is resolved, diarise the 12-month deadline.</p>
<p>Before applying for divorce, many couples first agree on property in mediation and formalise it with <a href="/consent-orders-explained/">consent orders</a> or a <a href="/binding-financial-agreements-guide/">binding financial agreement</a>. That removes the deadline pressure entirely. See also <a href="/how-long-does-a-divorce-take/">how long a divorce takes</a>.</p>
"""
  + inline_cta("Divorced or about to be? Let's make sure property is settled well inside the 12-month window.")
  + f"""
<h2 id="de-facto-couples">De facto couples: the 2-year rule</h2>
<p>De facto couples have 2 years from the date of separation to apply for property or maintenance orders. Because there is no divorce to start a second clock, the separation date is critical. If it is disputed, it can affect whether an application is in time at all.</p>
<p>To use the Family Law Act for property, a de facto relationship must also meet a threshold: generally a relationship of at least 2 years, a child of the relationship, a registered relationship, or substantial contributions where failing to make orders would cause serious injustice. Our <a href="/de-facto-relationships-guide/">de facto relationships guide</a> covers this in detail.</p>
<p>In Western Australia, de facto property matters are dealt with under state law in the {cite('family_court_wa')}, with a similar 2-year limit. Get local advice if you are in WA.</p>
"""
  + inline_cta("Separated from a de facto partner? Talk to a mediator about settling property before the 2 years are up.")
  + f"""
<h2 id="missed-deadline">What if you've missed the deadline?</h2>
<p>Missing a deadline does not always end your claim, but it makes things harder and more expensive. You need the court's permission (called <em>leave</em>) to start proceedings out of time.</p>
<p>Under section 44 of the Act, the court may grant leave if refusing it would cause <strong>hardship</strong> to you or to a child of the relationship. For maintenance, the court considers whether you would be unable to support yourself without an income-tested pension or benefit. The court also looks at:</p>
<ul>
  <li>how long the delay is and the reasons for it;</li>
  <li>whether you have a genuine claim with reasonable prospects;</li>
  <li>whether the other party would be prejudiced, for example because they relied on the matter being finished;</li>
  <li>whether you were misled or pressured into not acting.</li>
</ul>
<p>Where both parties agree, the Act allows consent proceedings to be brought out of time, although the court must still be satisfied the proposed orders are just and equitable. That makes mediation useful even after a deadline has passed: if you can reach agreement, you avoid an argument about leave altogether.</p>
"""
  + inline_cta("Missed the deadline? An agreed outcome may still be possible. Book a free consultation to explore your options.")
  + f"""
<h2 id="parenting-and-child-support">Parenting and child support time limits</h2>
<p>There is no deadline for parenting orders. Parents can apply, or agree on new arrangements, at any time until a child turns 18. In most cases you must first attempt family dispute resolution and obtain a <a href="/section-60i-certificate-guide/">section 60I certificate</a>, unless an exemption such as family violence or urgency applies. {cite('frol_fdr')} explains the process.</p>
<p>Child support has its own short deadlines. If you disagree with a decision, you generally have 28 days to lodge an objection with {cite('services_australia_cs')}, or 90 days if you live overseas. After an objection decision, there are further time limits for external review. Arrears and back-dated assessments have their own rules; see our <a href="/child-support-arrears-australia/">child support arrears guide</a>.</p>
"""
  + callout("Safety first",
            "If you are experiencing family violence, time limits should not stop you from getting safe. Call 000 in an emergency or 1800RESPECT on 1800 737 732. Urgent orders and exemptions from mediation are available. See our <a href=\"/domestic-violence-and-family-law/\">family violence guide</a>.")
  + inline_cta("Need a parenting arrangement in place? Mediation is usually the first step and can be arranged quickly.")
  + f"""
<h2 id="appeals-and-other-limits">Appeals and other deadlines</h2>
<p>If a court makes final orders you disagree with, an appeal generally must be filed within 28 days of the orders. Appeals are limited to errors of law or process; they are not a fresh hearing. Interim orders and some other decisions may have different rules, and you may need leave to appeal.</p>
<p>Other deadlines that sometimes overlap with family matters include:</p>
<ul>
  <li><strong>Family provision (will) claims</strong>: these are set by state law and are often much shorter. In NSW, for example, a claim generally must be made within 12 months of death. See our guide to <a href="/contesting-a-will-nsw/">contesting a will in NSW</a>.</li>
  <li><strong>Superannuation splitting</strong>: this is part of property settlement, so the same 12-month or 2-year limit applies.</li>
  <li><strong>Setting aside orders</strong>: there is no fixed limit, but delay counts against you, and the grounds are narrow.</li>
</ul>
"""
  + inline_cta("Unhappy with an outcome? Before an appeal, ask whether a negotiated variation is possible. We can help.")
  + f"""
<h2 id="beat-the-deadline">How to resolve matters well before the deadline</h2>
<p>The best way to manage time limits is to settle the issues early and formalise the result. A practical sequence for many families:</p>
<ol>
  <li>Write down your separation date, and the date your divorce took effect if you are married.</li>
  <li>Exchange financial information. The {cite('fcfcoa_disclosure')} applies whether you settle or litigate.</li>
  <li>Attend <a href="/property-settlement-mediation-guide/">property settlement mediation</a> to reach an agreement.</li>
  <li>Formalise it through consent orders or a binding financial agreement, with legal advice.</li>
  <li>Then apply for the divorce if you have not already.</li>
</ol>
<p>Our <a href="/property-settlement-timeline/">property settlement timeline</a> shows how long each step typically takes. Court has its place, especially when deadlines are tight or one party will not engage, but it is rarely the best place to start. Mediation can often be arranged within weeks, which leaves plenty of room inside even the 12-month window.</p>
"""
  + inline_cta("Want certainty without court? Book a free consultation and start resolving things now.")
)

qa2 = [
  ("How long after divorce can you claim property in Australia?",
   "Married couples have 12 months from the date the divorce order takes effect to start property settlement or spousal maintenance proceedings. After that, the court's permission is needed."),
  ("What is the time limit for de facto property settlement?",
   "De facto couples have 2 years from the date of separation to apply for property or maintenance orders. In Western Australia a similar 2-year limit applies under state law."),
  ("Can I still make a claim after the time limit?",
   "Possibly. You can ask the court for leave to apply out of time, and it may grant leave if refusing would cause hardship to you or a child. If both parties consent, out-of-time consent orders may also be possible."),
  ("Is there a time limit for parenting orders?",
   "No. Parenting orders can be sought or changed at any time until a child turns 18, though you usually need to attempt family dispute resolution first."),
  ("Does separation start the property settlement clock for married couples?",
   "No. For married couples the 12-month clock starts when the divorce takes effect, not at separation. For de facto couples, separation starts the 2-year clock."),
  ("How long do I have to appeal a family court decision?",
   "Generally 28 days from the date the orders were made. Appeals are limited to legal or procedural errors, so get advice quickly."),
]

post(
  "family-law-time-limits-australia",
  "Family Law Time Limits in Australia (2026 Guide)",
  "Family law deadlines in Australia: 12 months after divorce, 2 years for de facto couples, appeals, child support objections and what to do if you miss one.",
  "Property &amp; finances",
  "Family law time limits <em>you can't miss</em>",
  "Some family law deadlines are strict and easy to overlook. Here are the key time limits for divorce, property, de facto claims, parenting and appeals, and how to resolve things comfortably inside them.",
  [("why-time-limits-matter", "Why time limits matter"),
   ("time-limits-table", "Time limits at a glance"),
   ("married-couples", "Married couples: 12 months"),
   ("de-facto-couples", "De facto couples: 2 years"),
   ("missed-deadline", "If you've missed the deadline"),
   ("parenting-and-child-support", "Parenting and child support"),
   ("appeals-and-other-limits", "Appeals and other deadlines"),
   ("beat-the-deadline", "Resolve it before the deadline")],
  body2, qa2,
  [("property-settlement-after-separation", "Property Settlement After Separation"),
   ("property-settlement-timeline", "Property Settlement Timeline"),
   ("delaying-property-settlement", "Delaying Property Settlement"),
   ("de-facto-relationships-guide", "De Facto Relationships Guide"),
   ("consent-orders-explained", "Consent Orders Explained"),
   ("how-long-does-a-divorce-take", "How Long Does a Divorce Take?")],
  read_min=9,
)
