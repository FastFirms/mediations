"""gen_blog_batch51.py: two new cornerstones.
1. adult-child-maintenance-australia
2. medical-decisions-for-children-after-separation
Sources: Family Law Act 1975 (Cth) ss 4, 61C, 61D, 66F, 66L; Child Support
(Assessment) Act 1989 (Cth); Services Australia child support guidance;
Secretary, Department of Health and Community Services v JWB and SMB (1992)
("Marion's case"). Law as at 28 Dec 2026. General information, not legal advice."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from gen_blog import post, key_takeaway, inline_cta, callout
from authority_sources import cite


# ─────────────────────────────────────────────────────────────────────────────
# 1. Adult child maintenance
# ─────────────────────────────────────────────────────────────────────────────
body1 = (
  key_takeaway("Child support assessed by Services Australia normally stops when a child turns 18, "
               "or at the end of that school year if a parent applies in time. After that, a parent "
               "or the young person can ask for adult child maintenance under section 66L of the "
               "Family Law Act, but only where support is necessary to finish their education or "
               "because of a disability. Most families agree it, rather than ask a court.")
  + f"""
<h2 id="what-it-is">What adult child maintenance is</h2>
<p>Adult child maintenance is financial support paid by a parent for a son or daughter who is 18 or older. It is not the same as child support. Child support is a formula assessment run by Services Australia under the Child Support (Assessment) Act, and it is built for children under 18. Adult child maintenance sits in the {cite('family_law_act')}, and it is decided by agreement or by a court, not by a formula.</p>
<p>The test is narrow on purpose. Section 66L says a court must not make a maintenance order for a child aged 18 or over unless it is satisfied the maintenance is <strong>necessary</strong>:</p>
<ul>
  <li>to enable the child to complete their education, whether at school, university, TAFE, college or another institution; or</li>
  <li>because of a mental or physical disability of the child.</li>
</ul>
<p>There is no general right to be supported as an adult simply because a parent can afford it. That is the most common misunderstanding we hear, and it shapes every conversation about the topic.</p>
"""
  + inline_cta("Child turning 18 and support about to stop? A short, confidential consultation can help you plan the next step together.")
  + f"""
<h2 id="when-child-support-ends">When child support ends, and the school-year extension</h2>
<p>A child support assessment ends on the day the child turns 18. There is one important exception. If the child is in full-time secondary school when they turn 18, the parent receiving child support can apply to have it continue until the last day of that school year. The application has to be made <strong>before</strong> the child's 18th birthday, so diarise it early. {cite('services_australia_cs')} explains the process and how to apply.</p>
<figure class="tbl"><table><caption>Support for a young person at a glance</caption>
  <thead><tr><th>Situation</th><th>What usually applies</th><th>Who decides</th></tr></thead>
  <tbody>
    <tr><td>Under 18</td><td>Child support assessment (formula)</td><td>Services Australia, or a child support agreement</td></tr>
    <tr><td>Turns 18 during Year 12</td><td>Child support can continue to the end of the school year if applied for before the birthday</td><td>Services Australia</td></tr>
    <tr><td>18+ and studying at university or TAFE</td><td>Possible adult child maintenance, if necessary to complete education</td><td>Parents by agreement, or a court under s 66L</td></tr>
    <tr><td>18+ with a mental or physical disability</td><td>Possible adult child maintenance, often longer term</td><td>Parents by agreement, or a court under s 66L</td></tr>
    <tr><td>18+, working or not studying, no disability</td><td>Generally no maintenance obligation</td><td>N/A</td></tr>
  </tbody>
</table></figure>
<p class="source-note">Summary only. Individual circumstances, including any existing orders or agreements, can change the answer.</p>
<p>For how the under-18 formula works, see our <a href="/child-support-guide/">child support guide</a>.</p>
"""
  + inline_cta("Not sure whether to extend child support or plan for maintenance after school? Talk it through with a mediator first.")
  + f"""
<h2 id="education">Maintenance for university, TAFE and other study</h2>
<p>Tertiary study is the most common reason adult child maintenance comes up. The word that matters is "necessary". A court is not asking whether support would be nice to have. It is asking whether, without it, the young person could not reasonably complete their course.</p>
<p>In practice, the questions that usually decide it are:</p>
<ul>
  <li><strong>Is the course realistic and being pursued seriously?</strong> Enrolment, results and a sensible plan to finish all matter.</li>
  <li><strong>What can the young person contribute?</strong> Part-time work, savings, scholarships and government payments are counted.</li>
  <li><strong>What can each parent afford?</strong> The parents' income, earning capacity, property and other commitments, including other children.</li>
  <li><strong>What did the family expect?</strong> Where a child was always going to go to university and both parents supported that, it carries weight.</li>
</ul>
<p>Government support is part of the picture. Many full-time students under 22 are assessed for Youth Allowance through Services Australia using a parental income test, so the parents' own income can reduce what the student receives from Centrelink. That is one reason these conversations work best with real figures on the table. Our guide to <a href="/centrelink-after-separation/">Centrelink after separation</a> covers the wider payments picture.</p>
"""
  + inline_cta("Planning for a child's university years? Mediation lets both parents agree a fair contribution without a court application.")
  + f"""
<h2 id="disability">Maintenance for an adult child with a disability</h2>
<p>Where a young person has a mental or physical disability, maintenance can continue well into adulthood, and sometimes indefinitely. The question is still whether support is necessary because of the disability, so the court looks at the young person's needs, their own income (including any disability support pension or NDIS-funded supports) and what each parent can contribute.</p>
<p>These arrangements tend to be long, so they benefit from being clear. Useful things to agree in writing include:</p>
<ul>
  <li>which costs are shared (therapies, equipment, transport, housing, respite) and in what proportions;</li>
  <li>how and when the arrangement is reviewed, for example every two years or when funding changes;</li>
  <li>who manages payments if the young person is not able to; and</li>
  <li>what happens if one parent's income falls or rises significantly.</li>
</ul>
<p>Parents in this position are often already exhausted. A structured mediation keeps the focus on the young person's needs rather than on the history between the adults.</p>
"""
  + inline_cta("Supporting an adult child with a disability? We can help you agree a clear, reviewable arrangement.")
  + f"""
<h2 id="who-can-apply">Who can apply, and how</h2>
<p>Under section 66F of the Family Law Act, an application for child maintenance can be made by the child, a parent, a grandparent, or any other person concerned with the child's care, welfare or development. An 18-year-old can therefore apply in their own name, although most applications are made by the parent the young person lives with.</p>
<p>The application is filed in the {cite('fcfcoa')} (or the Family Court of Western Australia in WA). Before filing, the court's pre-action procedures for financial matters expect the parties to exchange information and make a genuine attempt to resolve the dispute, usually through mediation or another form of dispute resolution, unless an exception applies.</p>
<p>A maintenance order can also be made <em>before</em> a child turns 18 and be expressed to continue after their birthday, if the court is satisfied the test will be met. That can avoid a gap in support for a child who will still be at school or is about to start a course.</p>
"""
  + inline_cta("Want to resolve adult child maintenance without filing? Start with a free consultation.")
  + f"""
<h2 id="agreeing-it">Agreeing adult child maintenance without court</h2>
<p>Most families never go near a courtroom on this. They agree an amount, or a split of specific costs, and record it. The main options are:</p>
<figure class="tbl"><table><caption>Ways to formalise adult child maintenance</caption>
  <thead><tr><th>Option</th><th>Enforceable?</th><th>Best for</th></tr></thead>
  <tbody>
    <tr><td>Informal arrangement (email or written plan)</td><td>No</td><td>Parents who communicate well and want flexibility</td></tr>
    <tr><td>Signed agreement reached at mediation</td><td>Not by itself, but strong evidence of what was agreed</td><td>A clear, shared record without court involvement</td></tr>
    <tr><td>Consent orders for adult child maintenance</td><td>Yes, as a court order</td><td>Larger or longer-term payments, or where certainty matters</td></tr>
  </tbody>
</table></figure>
<p>If you choose consent orders, the court still has to be satisfied that the section 66L test is met, so the application should explain the course or the disability and why the maintenance is necessary. Our guide to <a href="/consent-orders-explained/">consent orders</a> explains the process.</p>
<p>Common structures include a fixed weekly or monthly amount, direct payment of specific costs (course fees, textbooks, rent, a car), or a mix. Paying some costs directly can reduce friction, because each parent can see exactly where the money goes.</p>
"""
  + inline_cta("Mediation helps you choose the structure that suits your family, then put it in writing.")
  + f"""
<h2 id="mediation">How mediation helps with adult child maintenance</h2>
<p>Court has its place, but it is rarely the best place to start a conversation about a young adult's future. An application can take many months, costs often exceed the support in dispute, and the young person may be asked to give evidence about their own studies or health, which can strain their relationship with both parents.</p>
<p>In mediation, an accredited mediator helps both parents (and, where appropriate, the young person) work through:</p>
<ol>
  <li>the young person's actual budget for study or living costs;</li>
  <li>what they can contribute themselves, including government payments;</li>
  <li>each parent's capacity to contribute; and</li>
  <li>how long the arrangement lasts and when it is reviewed.</li>
</ol>
<p>Young adults often respond better to a plan they helped shape. If cost is a concern, see our guide to <a href="/cant-afford-mediation/">mediation when money is tight</a>, and for help finding services, {cite('frc')} lists Family Relationship Centres nationally.</p>
"""
  + inline_cta("Help your family agree support for a young adult calmly and privately. Book a free consultation.")
  + f"""
<h2 id="mistakes">Common mistakes to avoid</h2>
<ul>
  <li><strong>Missing the school-year deadline.</strong> The extension must be requested before the 18th birthday.</li>
  <li><strong>Assuming child support simply continues.</strong> It does not continue for university or TAFE.</li>
  <li><strong>Leaving the young person out entirely.</strong> They are an adult and their plans, earnings and preferences are central.</li>
  <li><strong>Agreeing a vague amount with no end date.</strong> Tie payments to enrolment, a course length or a review date.</li>
  <li><strong>Forgetting tax and Centrelink effects.</strong> Payments can interact with Youth Allowance and other benefits, so check before you sign.</li>
</ul>
<p>For broader advice, a family lawyer can confirm whether the section 66L test is likely to be met in your circumstances. Family lawyers and mediators often work together on these questions, and {cite('legal_aid')} can point you to free legal information in your state.</p>
"""
  + inline_cta("Ready to plan support for your adult child without court? Book a free initial consultation.")
)

qa1 = [
  ("Does child support stop at 18 in Australia?",
   "Yes, a child support assessment normally ends when the child turns 18. If the child is in full-time secondary school at 18, the receiving parent can apply before the birthday to continue it to the end of the school year."),
  ("Do I have to pay for my child's university in Australia?",
   "Not automatically. A court can order adult child maintenance only if it is necessary for the child to complete their education, considering the child's own resources and each parent's capacity to pay."),
  ("Can an 18-year-old apply for maintenance from a parent?",
   "Yes. Under section 66F of the Family Law Act, the young person can apply in their own name, as can a parent, grandparent or another person concerned with their welfare."),
  ("How long does maintenance for an adult child with a disability last?",
   "It can last as long as the support remains necessary because of the disability, which may be many years. Agreements usually include regular reviews."),
  ("Can we agree adult child maintenance without going to court?",
   "Yes. Most families agree it informally or at mediation, and some record it as consent orders so it is enforceable."),
]

related1 = [
  ("child-support-guide", "Child support in Australia"),
  ("child-support-care-percentage-australia", "Child support care percentage"),
  ("child-support-arrears-australia", "Child support arrears"),
  ("consent-orders-explained", "Consent orders explained"),
  ("centrelink-after-separation", "Centrelink after separation"),
  ("parenting-arrangements-for-teenagers-australia", "Parenting arrangements for teenagers"),
]

post(
  "adult-child-maintenance-australia",
  "Adult Child Maintenance in Australia (2026 Guide)",
  "When support for a child over 18 is payable in Australia: university, disability, the school-year extension, s 66L, and agreeing it without court.",
  "Child support",
  "Adult child maintenance <em>beyond age 18</em>",
  "Child support usually ends at 18, but a young adult's needs often don't. Here is when a parent can be asked to keep contributing, and how families agree it without a court application.",
  [("what-it-is", "What adult child maintenance is"),
   ("when-child-support-ends", "When child support ends"),
   ("education", "University, TAFE and study"),
   ("disability", "Adult child with a disability"),
   ("who-can-apply", "Who can apply, and how"),
   ("agreeing-it", "Agreeing it without court"),
   ("mediation", "How mediation helps"),
   ("mistakes", "Common mistakes to avoid")],
  body1, qa1, related1, read_min=9,
)


# ─────────────────────────────────────────────────────────────────────────────
# 2. Medical decisions for children after separation
# ─────────────────────────────────────────────────────────────────────────────
body2 = (
  key_takeaway("After separation, each parent keeps parental responsibility for their child, including "
               "health decisions, unless a court order says otherwise. If orders require joint "
               "decision-making on major long-term issues, parents must consult and genuinely try to "
               "agree on non-urgent medical treatment. Emergencies can always be treated straight away. "
               "Where parents can't agree, mediation is usually the first step before court.")
  + f"""
<h2 id="who-decides">Who decides about a child's medical treatment</h2>
<p>Under section 61C of the {cite('family_law_act')}, each parent of a child under 18 has parental responsibility, and separation does not change that. Parental responsibility includes decisions about the child's health. It only changes if a court makes a parenting order that allocates responsibility differently, for example to one parent alone, or jointly.</p>
<p>The Act treats a child's health as a <strong>major long-term issue</strong>, alongside education, religious and cultural upbringing, the child's name and significant changes to where the child lives. Day-to-day health matters, such as giving paracetamol, taking a child to the GP for a cold or a routine dental check, are part of everyday care and are generally handled by whichever parent the child is with.</p>
<p>Since the May 2024 reforms there is no longer a presumption that parents share major decisions equally. Instead, a court can order joint decision-making or sole decision-making on particular issues, depending on what is in the child's best interests. Our guide to <a href="/sole-parental-responsibility-australia/">sole parental responsibility</a> explains how those orders work.</p>
"""
  + inline_cta("Disagreeing with your co-parent about a health decision? A mediator can help you reach a decision that puts your child first.")
  + f"""
<h2 id="types-of-decision">Which health decisions need both parents</h2>
<p>The answer depends on whether there are orders, and what they say. As a general guide:</p>
<figure class="tbl"><table><caption>Health decisions after separation: who usually decides</caption>
  <thead><tr><th>Decision</th><th>Type</th><th>No orders</th><th>Orders for joint decision-making on health</th></tr></thead>
  <tbody>
    <tr><td>GP visit, minor illness, routine dental</td><td>Day-to-day</td><td>Parent caring for the child</td><td>Parent caring for the child</td></tr>
    <tr><td>Emergency treatment</td><td>Urgent</td><td>Whichever parent is present, or the hospital</td><td>Whichever parent is present, or the hospital</td></tr>
    <tr><td>Planned surgery, ongoing specialist treatment</td><td>Major long-term</td><td>Either parent can consent, but should consult</td><td>Must consult and genuinely try to agree</td></tr>
    <tr><td>Psychology, counselling, psychiatric medication</td><td>Major long-term (usually)</td><td>Either parent can consent; many practitioners ask for both</td><td>Must consult and genuinely try to agree</td></tr>
    <tr><td>Vaccination under the national schedule</td><td>Usually treated as major</td><td>Either parent can consent</td><td>Must consult and genuinely try to agree</td></tr>
    <tr><td>Special medical procedures (for example, sterilisation)</td><td>Outside parental authority</td><td>Court authorisation required</td><td>Court authorisation required</td></tr>
  </tbody>
</table></figure>
<p class="source-note">General information only. Always read your own orders: the wording decides who must be consulted.</p>
"""
  + inline_cta("Unsure what your parenting orders require for medical decisions? Book a free consultation to talk it through.")
  + f"""
<h2 id="joint-decision-making">What joint decision-making means in practice</h2>
<p>Where orders give parents joint decision-making about a child's health, the Act requires each parent to consult the other about the decision and to make a genuine effort to reach a joint decision. It does not require them to agree on everything, and it does not apply to day-to-day matters while the child is in one parent's care.</p>
<p>A genuine effort usually looks like:</p>
<ul>
  <li>telling the other parent about the proposed treatment in writing, with enough detail to understand it;</li>
  <li>sharing the doctor's advice, reports or referral;</li>
  <li>giving a reasonable time to respond, and offering to talk or attend the appointment together; and</li>
  <li>considering the other parent's concerns, including asking for a second opinion.</li>
</ul>
<p>Going ahead with major non-urgent treatment without consulting, when orders require it, can be a breach of the orders. Our guide to an <a href="/ex-not-following-parenting-orders/">ex not following parenting orders</a> covers what happens next.</p>
"""
  + inline_cta("Communication breaking down over appointments and treatment? Co-parenting mediation can set clear ground rules.")
  + f"""
<h2 id="common-disputes">Common medical disputes between separated parents</h2>
<p>The disagreements we see most often fall into a few groups:</p>
<ul>
  <li><strong>Vaccination.</strong> One parent wants to follow the national immunisation schedule and the other does not. Immunisation also affects Child Care Subsidy and the Family Tax Benefit Part A supplement, and several states restrict childcare enrolment for children who are not up to date. These disputes usually start in {cite('ag_fdr', 'family dispute resolution')}, and where parents still cannot agree, courts have generally given significant weight to mainstream medical advice. See <a href='https://www.health.gov.au/topics/immunisation' target='_blank' rel='noopener'>Department of Health: Immunisation</a>.</li>
  <li><strong>Mental health support.</strong> One parent wants the child to see a psychologist; the other worries about what the child will say or who chose the practitioner. A practical fix is to agree the practitioner together.</li>
  <li><strong>ADHD and other assessments, and medication.</strong> Parents may disagree about whether to assess, or whether to medicate after a diagnosis.</li>
  <li><strong>Elective or cosmetic procedures,</strong> such as orthodontics, grommets or tonsils, which also raise who pays. See <a href="/who-pays-school-fees-after-separation/">who pays school fees</a> for how extra costs are often shared.</li>
  <li><strong>Gender-related care.</strong> Where parents dispute treatment for gender dysphoria, the Family Court has held that the matter must go to court (Re Imogen (No 6) [2020]). Specialist legal advice is essential.</li>
</ul>
"""
  + inline_cta("Most health disagreements can be resolved with good information and a structured conversation. Start with a free consultation.")
  + f"""
<h2 id="mature-minors">When a teenager can consent for themselves</h2>
<p>Australian law recognises that older children can make some medical decisions on their own. Since <em>Marion's case</em> in the High Court (1992), a child who has sufficient understanding and intelligence to fully understand what is proposed (often called a "mature minor" or "Gillick competent") can consent to their own treatment. There is no fixed age, and it depends on the young person and the treatment.</p>
<p>A few practical points:</p>
<ul>
  <li>From age 14, a young person can manage their own Medicare account, and parents generally can't see their claims without consent.</li>
  <li>Doctors decide competence for each treatment. A 15-year-old may be competent to consent to contraception or counselling, but not to major surgery.</li>
  <li>The young person's views are a relevant factor in any parenting dispute, and courts give them more weight as children mature.</li>
</ul>
<p>For how a child's views play out in living arrangements, see our guide to <a href="/what-age-can-a-child-choose-which-parent-to-live-with/">what age a child can choose which parent to live with</a>.</p>
"""
  + inline_cta("Navigating a teenager's health decisions with a co-parent? A mediator can help you include your child's voice safely.")
  + f"""
<h2 id="when-you-disagree">What to do when you can't agree</h2>
<p>If talking directly has not worked, these steps usually resolve the issue faster and with less harm than going straight to court:</p>
<ol>
  <li><strong>Get the medical information in writing.</strong> Ask the treating doctor for a short summary of the diagnosis, options, risks and what happens if nothing is done.</li>
  <li><strong>Offer a second opinion.</strong> An independent specialist both parents trust often settles it.</li>
  <li><strong>Try family dispute resolution.</strong> A mediator helps you focus on the child's needs rather than the history between you. Before most parenting applications, the court requires a <a href="/section-60i-certificate-guide/">section 60I certificate</a> showing you attempted this.</li>
  <li><strong>Record the agreement.</strong> A parenting plan or consent orders can set out how future health decisions are made, so you don't repeat the dispute each time.</li>
  <li><strong>Apply to court as a last step.</strong> A court can make a specific issues order, for example allowing one parent to consent to a particular treatment.</li>
</ol>
<figure class="tbl"><table><caption>Options when parents disagree about treatment</caption>
  <thead><tr><th>Option</th><th>Typical timeframe</th><th>Relative cost</th></tr></thead>
  <tbody>
    <tr><td>Second medical opinion</td><td>Days to weeks</td><td>Low</td></tr>
    <tr><td>Mediation or family dispute resolution</td><td>Usually within weeks</td><td>Low to moderate</td></tr>
    <tr><td>Court application for a specific issues order</td><td>Many months, unless urgent</td><td>High</td></tr>
  </tbody>
</table></figure>
<p>Where the child's health is at real risk and there is no time, a parent can seek an urgent order. See <a href="/emergency-parenting-orders-australia/">emergency parenting orders</a>.</p>
"""
  + inline_cta("Need a decision about your child's treatment soon? Mediation can usually be arranged within weeks.")
  + f"""
<h2 id="safety">Safety, family violence and medical decisions</h2>
<p>Mediation is not appropriate in every case. If there is family violence, or a parent is using medical decisions to control or harm the child or the other parent, exemptions to family dispute resolution apply and you should get legal advice promptly. Our guide to <a href="/domestic-violence-and-family-law/">domestic violence and family law</a> explains the options.</p>
<p>If you or your child are in immediate danger, call <strong>000</strong>. For confidential support, contact <strong>1800RESPECT on 1800 737 732</strong> or visit {cite('respect_1800')}. The {cite('fcfcoa_safety_risk')} page explains how the court screens for risk.</p>
"""
  + inline_cta("When it is safe to do so, a mediated agreement about health decisions protects your child from repeated conflict. Book a free consultation.")
  + f"""
<h2 id="mediation">How mediation resolves medical disagreements</h2>
<p>Court has its place, but it is rarely the best place to start when the question is a child's health. By the time a court hears a non-urgent application, the child may have waited months for treatment, and the dispute itself can become a source of stress for them.</p>
<p>In mediation, an accredited family dispute resolution practitioner helps both parents review the medical advice together, raise concerns safely and agree a decision. Many families also agree a simple protocol for the future, such as:</p>
<ul>
  <li>both parents are listed with the GP and can attend appointments;</li>
  <li>major treatment is proposed in writing with seven days to respond;</li>
  <li>a named independent doctor gives the casting opinion if parents disagree; and</li>
  <li>how out-of-pocket medical costs are shared.</li>
</ul>
<p>That protocol can go into a parenting plan or, if you want it enforceable, into consent orders. Family lawyers and mediators often work together to get the wording right. For a wider view of working together after separation, see <a href="/co-parenting-mediation/">co-parenting mediation</a>, and {cite('frc')} lists free and low-cost services nationally.</p>
"""
)

qa2 = [
  ("Can one parent consent to medical treatment without the other in Australia?",
   "Generally yes, if there are no orders saying otherwise, because each parent has parental responsibility. If orders require joint decision-making on health, the parent must consult the other and genuinely try to agree before major non-urgent treatment."),
  ("Can my ex stop our child from being vaccinated?",
   "Not on their own if you both have parental responsibility, but if orders require joint decisions on health you need to consult. If you can't agree, mediation is the usual first step, and a court can decide as a last resort."),
  ("Does a psychologist need both parents' consent to see a child?",
   "The law does not always require it, but many practitioners ask for both parents' consent after separation, especially where there are parenting orders. Check your orders and talk to the practitioner."),
  ("At what age can a child consent to their own medical treatment?",
   "There is no fixed age. A child who fully understands the proposed treatment can consent to it, and doctors assess this case by case. From 14, a young person can manage their own Medicare account."),
  ("What happens in a medical emergency if parents disagree?",
   "Emergency treatment can go ahead straight away. Whichever parent is present can consent, and hospitals can treat without consent where it is needed to prevent serious harm."),
]

related2 = [
  ("sole-parental-responsibility-australia", "Sole parental responsibility"),
  ("ex-not-following-parenting-orders", "Ex not following parenting orders"),
  ("emergency-parenting-orders-australia", "Emergency parenting orders"),
  ("co-parenting-mediation", "Co-parenting mediation"),
  ("what-age-can-a-child-choose-which-parent-to-live-with", "When a child can choose"),
  ("domestic-violence-and-family-law", "Domestic violence and family law"),
]

post(
  "medical-decisions-for-children-after-separation",
  "Medical Decisions for Children After Separation (2026)",
  "Who decides a child's medical treatment after separation in Australia, when both parents must consult, vaccination and counselling disputes, and what to do.",
  "Parenting",
  "Medical decisions for children <em>after separation</em>",
  "Vaccinations, counselling, surgery or medication: when separated parents disagree about a child's health, here is who can decide, what your orders require, and how to resolve it without court.",
  [("who-decides", "Who decides about treatment"),
   ("types-of-decision", "Which decisions need both parents"),
   ("joint-decision-making", "Joint decision-making in practice"),
   ("common-disputes", "Common medical disputes"),
   ("mature-minors", "When a teenager can consent"),
   ("when-you-disagree", "What to do when you can't agree"),
   ("safety", "Safety and family violence"),
   ("mediation", "How mediation helps")],
  body2, qa2, related2, read_min=9,
)
