#!/usr/bin/env python3
"""Batch 2 cornerstone posts at full depth, built on the blog engine."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gen_blog import post, inline_cta, callout, key_takeaway
from authority_sources import cite

# ---- CONSENT ORDERS EXPLAINED ----
post("consent-orders-explained",
 "Consent Orders in Australia: How They Work (2026 Guide)",
 "How consent orders work in Australia: who can apply, the 2026 forms and $215 fee, time limits, how long approval takes, and why applications get sent back.",
 "Consent orders",
 "Consent orders in Australia <em>explained</em>",
 "Consent orders turn an agreement you have already reached into binding court orders, usually without anyone going to court. Here is what they cover, how to apply in 2026, what they cost, and how to avoid having your application sent back.",
 [("what-are","What are consent orders?"),
  ("parenting-property","What they can cover"),
  ("when-apply","When you can apply"),
  ("how-apply","How to apply, step by step"),
  ("checklist","Document checklist"),
  ("time-limits","Time limits"),
  ("how-long","How long approval takes"),
  ("cost","What they cost"),
  ("just-equitable","Can the court refuse?"),
  ("wont-sign","If your ex won't sign"),
  ("change","Changing or overturning orders"),
  ("breach","If someone breaches"),
  ("states","Your state or territory")],
 key_takeaway("Consent orders are court orders made from an agreement you and your former partner have both signed. They can cover property, superannuation, spousal maintenance and parenting. A registrar normally decides the application on the papers, so you do not attend court. The filing fee is $215, and you can apply any time after you separate.")
 + f"""
<h2 id="what-are">What are consent orders?</h2>
<p>Consent orders are a written agreement between separated people that a court has approved and made into formal orders. They have the same legal force as orders made by a judge after a trial. The difference is that you decide the terms together.</p>
<p><strong>Are consent orders legally binding?</strong> Yes. Once the court makes them, both people must follow them, and the court can enforce them. An informal agreement does not give you that protection, even if it is written down and signed.</p>
<p><strong>Do they protect against future claims?</strong> Property orders are designed to be final, so they generally prevent either of you from making another property claim later. The exceptions are narrow, and we cover them <a href="#change">below</a>.</p>
<figure class="tbl"><table><caption>Consent orders at a glance</caption>
<tbody>
<tr><th>Who decides</th><td>You both agree on the terms, then a court registrar reviews them</td></tr>
<tr><th>Do you go to court?</th><td>Not usually. You attend only if the registrar asks</td></tr>
<tr><th>Court filing fee</th><td>$215 (from 1 July 2026)</td></tr>
<tr><th>Earliest you can apply</th><td>Any time after separation. You do not need to be divorced</td></tr>
<tr><th>Property deadline</th><td>12 months after divorce, or 2 years after a de facto relationship ends</td></tr>
<tr><th>Usual wait after filing</th><td>Often around 6 to 8 weeks, but it varies</td></tr>
</tbody></table></figure>
"""
 + inline_cta("Agree on most things but not everything? Mediations Australia can help you settle the last issues and move towards consent orders.", "Talk to a mediator")
 + """
<h2 id="parenting-property">What can consent orders cover?</h2>
<p>You can apply for parenting orders, property orders or both in one application, for one fee.</p>
<figure class="tbl"><table><caption>What you can include, and the test the court applies</caption>
<thead><tr><th></th><th>Property and financial orders</th><th>Parenting orders</th></tr></thead>
<tbody>
<tr><td>Common terms</td><td>Sale or transfer of the home, savings, debts, vehicles, business interests, superannuation splits and spousal maintenance</td><td>Where children live, time with each parent, holidays, decision-making, handovers, travel and communication</td></tr>
<tr><td>The court asks</td><td>Is this just and equitable?</td><td>Is this in the child's best interests?</td></tr>
<tr><td>How final is it?</td><td>Intended to be final</td><td>Can be revisited as circumstances change</td></tr>
</tbody></table></figure>
<h3>Can you include child support?</h3>
<p>Child support is normally handled separately, through a Services Australia assessment or a child support agreement. Do not rely on parenting orders to deal with it. Our <a href="/child-support-guide/">child support guide</a> explains the options.</p>
<h3>How specific should parenting orders be?</h3>
<p>Specific enough that both parents, and a stranger, would read them the same way. "Reasonable time" invites argument. "From after school Friday to 5 pm Sunday each alternate weekend, starting 5 February" does not. For a baby or toddler, consider orders that step up in stages as the child grows, so you do not have to start again each year. See our <a href="/consent-orders-example/">annotated consent orders example</a> for sample wording.</p>
<h3>Consent orders, a financial agreement or a parenting plan?</h3>
<figure class="tbl"><table><caption>Ways to record an agreement</caption>
<thead><tr><th></th><th>Consent orders</th><th>Binding financial agreement</th><th>Parenting plan</th></tr></thead>
<tbody>
<tr><td>Covers property</td><td>Yes</td><td>Yes</td><td>No</td></tr>
<tr><td>Covers parenting</td><td>Yes</td><td>No</td><td>Yes</td></tr>
<tr><td>Checked by a court</td><td>Yes</td><td>No</td><td>No</td></tr>
<tr><td>Independent legal advice required</td><td>No, but strongly recommended</td><td>Yes, for each person</td><td>No</td></tr>
<tr><td>Legally enforceable</td><td>Yes</td><td>Yes, if validly made</td><td>No</td></tr>
</tbody></table></figure>
<p>Still deciding? Compare <a href="/bfa-or-consent-orders/">financial agreements and consent orders</a> in more detail, or start with a <a href="/parenting-plan-template/">parenting plan template</a>.</p>
"""
 + inline_cta("Not sure which option suits your family? Get a clear answer before you spend money on documents.", "Book a free consultation")
 + f"""
<h2 id="when-apply">When can you apply for consent orders?</h2>
<p>You can apply as soon as you have separated and reached an agreement. The {cite("fcfcoa_apply_consent")} guide confirms there is no waiting period.</p>
<ul>
  <li><strong>Before your divorce is final?</strong> Yes. You do not need to be divorced, or to have applied. Many couples finalise property first.</li>
  <li><strong>Without a property valuation?</strong> Sometimes. You must give the court a realistic value for everything you own and owe. You may be able to agree on a value using recent appraisals and statements. A formal valuation is safer for a business, an unusual property or any figure you disagree about. Superannuation figures must be current, and a super split needs written proof of value.</li>
  <li><strong>Without mediation first?</strong> Yes. You do not need a Section 60I certificate if you both agree on the parenting orders. Mediation is simply a good way to reach that agreement.</li>
  <li><strong>Do both of you have to sign?</strong> Yes. If one person will not sign, you cannot use this process. See <a href="#wont-sign">what to do if your ex refuses</a>.</li>
</ul>

<h2 id="how-apply">How to apply for consent orders, step by step</h2>
<ol>
  <li><strong>Reach a complete agreement.</strong> Settle the detail as well as the big picture: dates, amounts, who pays, and what happens if a sale or refinance falls through. <a href="/family-law-mediation/">Family law mediation</a> can help you get there.</li>
  <li><strong>Exchange financial documents.</strong> If the orders cover property, you must each make {cite("fcfcoa_disclosure", "full financial disclosure")}. Orders based on hidden information can be set aside later.</li>
  <li><strong>Notify the super fund, if you are splitting super.</strong> Send the trustee the proposed orders at least 28 days before you file. Many people miss this step and lose a month.</li>
  <li><strong>Complete the current form.</strong> Download the latest Application for Consent Orders kit from the {cite("fcfcoa_forms")} page. The court updated the form in late 2025 and no longer accepts the older version. Answer every question that applies.</li>
  <li><strong>Write the proposed orders.</strong> These are also called the minute of consent orders. Use the court's template and number each paragraph.</li>
  <li><strong>Sign everything.</strong> You both sign and date every page of the proposed orders, and each sign a Statement of Truth in the application.</li>
  <li><strong>File within 90 days.</strong> The clock starts when the first person signs their Statement of Truth. File online through the {cite("comcourts_portal")} and pay the fee.</li>
  <li><strong>Wait for the registrar.</strong> If the orders are made, you download the sealed copy from the portal.</li>
</ol>
<h3>Uploading signed orders to the Commonwealth Courts Portal</h3>
<p>Since 31 October 2025 you must upload the proposed orders <strong>twice</strong>: once as a PDF with every page signed by both people, and once as an unsigned Word document (.docx). The {cite("fcfcoa_consent_word")} requires the wording to be identical, and you tick a box to confirm it. The Word file must not be locked or contain tracked changes, images or macros.</p>
<h3>Do signatures need to be witnessed?</h3>
<p>The application uses a Statement of Truth, not an affidavit. Follow the signing instructions in the current kit, because they changed in late 2025. Western Australia uses its own forms with its own signing rules.</p>
"""
 + inline_cta("Mediations Australia can take you from \u201cwe mostly agree\u201d to clear, workable terms that are ready to be drafted.", "Get help with consent orders")
 + f"""
<h2 id="checklist">Consent orders document checklist</h2>
<figure class="tbl"><table><caption>What to file with your application</caption>
<thead><tr><th>Document</th><th>When you need it</th></tr></thead>
<tbody>
<tr><td>Application for Consent Orders (current version)</td><td>Always</td></tr>
<tr><td>Proposed orders: signed PDF and matching Word file</td><td>Always</td></tr>
<tr><td>Notice of Child Abuse, Family Violence or Risk</td><td>If you want parenting orders, even when there are no concerns to report</td></tr>
<tr><td>Proof of super value, no more than 3 months old</td><td>If your property orders involve superannuation</td></tr>
<tr><td>Proof the super trustee was notified and did not object</td><td>If you are splitting super</td></tr>
<tr><td>Copy of existing orders</td><td>If you are changing or ending earlier family law orders</td></tr>
<tr><td>Relationship registration certificate</td><td>If you were de facto and registered the relationship</td></tr>
<tr><td>Evidence for a fee exemption</td><td>If you hold an eligible concession card or are in financial hardship</td></tr>
</tbody></table></figure>

<h2 id="time-limits">Time limits: how long after separation can you apply?</h2>
<p>There is no minimum wait, but property matters have a deadline.</p>
<figure class="tbl"><table><caption>Deadlines for consent orders</caption>
<thead><tr><th>Your situation</th><th>Apply within</th></tr></thead>
<tbody>
<tr><td>Married: property or spousal maintenance</td><td>12 months of the divorce taking effect</td></tr>
<tr><td>De facto: property or maintenance</td><td>2 years of the relationship ending</td></tr>
<tr><td>Parenting orders</td><td>No deadline while the child is under 18</td></tr>
</tbody></table></figure>
<p>Missed the date? An application may still be possible if you both agree or the court gives permission, called leave. Get legal advice before you file, because the first order you ask for may need to be for that permission. Our guide to <a href="/family-law-time-limits-australia/">family law time limits</a> has more detail.</p>
"""
 + inline_cta("Deadline getting close? An early conversation gives you the best chance of reaching agreement in time.", "Book a free consultation")
 + f"""
<h2 id="how-long">How long do consent orders take to be approved?</h2>
<p>Many applications are finished about <strong>6 to 8 weeks</strong> after filing. A simple, complete application can be quicker, and a complex one can take around 12 weeks. The court does not promise a timeframe, so avoid locking in a settlement date that depends on an exact approval day.</p>
<figure class="tbl"><table><caption>A realistic timeline from agreement to sealed orders</caption>
<thead><tr><th>Stage</th><th>Typical time</th></tr></thead>
<tbody>
<tr><td>Reaching agreement</td><td>Days to months, depending on how far apart you are</td></tr>
<tr><td>Exchanging documents and drafting</td><td>2 to 6 weeks</td></tr>
<tr><td>Super trustee notice, if needed</td><td>At least 28 days before filing</td></tr>
<tr><td>Registrar's review</td><td>Often 6 to 8 weeks</td></tr>
<tr><td>Answering questions from the court</td><td>Can add several weeks</td></tr>
</tbody></table></figure>
<h3>What happens at a consent orders hearing?</h3>
<p>Usually there isn't one. A registrar reads your documents in private and makes a decision. You only attend if the registrar specifically asks you to. If you already have a case before the court, you can hand up agreed orders there instead, and the judge or registrar will consider them.</p>

<h2 id="cost">How much do consent orders cost?</h2>
<figure class="tbl"><table><caption>Typical costs in 2026</caption>
<thead><tr><th>Item</th><th>Cost</th></tr></thead>
<tbody>
<tr><td>Court filing fee</td><td>$215, for parenting, property or both</td></tr>
<tr><td>Lawyer-prepared documents</td><td><a href="/consent-orders/#prices">$2,750 with us</a> for property or parenting, or $3,950 for both. Prices are for the couple and include GST</td></tr>
<tr><td>Extra costs in some matters</td><td>Valuations, super information, conveyancing and lender fees</td></tr>
</tbody></table></figure>
<p>The filing fee is set by the {cite("fcfcoa_fees")} and usually rises each July. You may be able to get an exemption if you hold an eligible government concession card or can show financial hardship.</p>
<p><strong>Do you need a lawyer?</strong> No. The court publishes a free do-it-yourself kit. It strongly recommends legal advice, though, and so do we. Property orders are very hard to undo, so a short review by a lawyer before you sign is money well spent.</p>
<p>Property transfers made under court orders may also qualify for stamp duty and capital gains tax relief. The rules depend on your state and circumstances, so check with a lawyer or accountant first.</p>
"""
 + inline_cta("Already agreed? A family lawyer can prepare and file your consent orders for a fixed price.", "See fixed prices").replace("/book-a-consultation/", "/consent-orders/#prices")
 + f"""
<h2 id="just-equitable">Can the court refuse consent orders?</h2>
<p>Yes. The registrar is not a rubber stamp, even when you both agree. There are three possible results: the orders are made, the court emails you for more information or corrected documents, or the application is dismissed.</p>
<p>A request for more information is called a <strong>requisition</strong>. It is common and it is not a refusal. Answer every point, fix the documents and reply by the date given.</p>
<figure class="tbl"><table><caption>Why applications are sent back, and how to avoid it</caption>
<thead><tr><th>Problem</th><th>How to avoid it</th></tr></thead>
<tbody>
<tr><td>The property split looks unfair and nobody has explained why</td><td>Use the form to explain contributions, care of children, health, income and any other reason</td></tr>
<tr><td>Vague orders</td><td>Say who does what, by what date, and what happens if they don't</td></tr>
<tr><td>Figures don't match</td><td>Check the form, the orders and the statements against each other</td></tr>
<tr><td>Old form or unanswered questions</td><td>Download a fresh form and mark every box that applies</td></tr>
<tr><td>Super trustee was not notified, or the value is out of date</td><td>Give 28 days' notice and use a value less than 3 months old</td></tr>
<tr><td>Safety concerns are not addressed</td><td>Disclose them, and explain how the orders keep the child safe</td></tr>
<tr><td>More than 90 days since the first Statement of Truth</td><td>Sign close together, then file promptly</td></tr>
</tbody></table></figure>
<h3>How does the registrar decide what is fair?</h3>
<p>For property, the {cite("family_law_act")} directs the court to identify what you each own and owe, look at your contributions, consider your current and future circumstances, and check that the result is just and equitable. The effect of family violence can be relevant. An uneven split can be approved if there is a good reason for it.</p>
<p>For parenting, the court looks at the child's best interests, starting with safety. There is no longer a legal presumption of equal shared parental responsibility. See <a href="/changes-to-family-law-act-2025/">what changed in family law</a>.</p>

<h2 id="wont-sign">What if your ex refuses to sign?</h2>
<p>Consent orders need genuine agreement, so nobody can be made to sign. You still have options:</p>
<ol>
  <li><strong>Find out what the real objection is.</strong> It is often one term, one number or a fear about cash flow, rather than the whole deal.</li>
  <li><strong>Suggest mediation.</strong> A neutral person can test the sticking points and explore alternatives. Read <a href="/family-law-mediation/">how family law mediation works</a>.</li>
  <li><strong>Get legal advice about court.</strong> If agreement is not possible, a court can decide. That usually takes longer and costs more, but sometimes it is necessary.</li>
</ol>
<p><strong>Never sign because you feel pressured or afraid.</strong> If there is family violence, mediation may not be suitable and other pathways are available. In an emergency call <strong>000</strong>. For confidential support, call <strong>1800RESPECT</strong> on 1800 737 732. See <a href="/domestic-violence-and-family-law/">family violence and family law</a>.</p>
"""
 + inline_cta("Stuck on one or two issues? That is exactly where a skilled mediator can help. Your first consultation is free.", "Get unstuck")
 + f"""
<h2 id="change">Can consent orders be changed or overturned?</h2>
<h3>Property orders</h3>
<p>Only in limited situations. A court may change or set aside property orders where, for example, there was fraud, pressure or hidden assets, where the orders have become impracticable to carry out, or where someone has not done what the orders require. You can also both agree to ask the court to change them. Regretting the deal is not enough.</p>
<h3>Parenting orders</h3>
<p>If you both agree, you can apply for new consent orders. You can also record the change in a signed and dated parenting plan, which can alter how the earlier orders work unless those orders say otherwise. A plan is not enforceable by itself, so new orders are safer for major changes.</p>
<p>If you do not agree, the court must first consider whether there has been a {cite("fcfcoa_changing", "significant change in circumstances")} and whether reopening the orders is in the child's best interests. Read more on <a href="/how-to-change-parenting-orders/">changing parenting orders</a>.</p>
<h3>Do consent orders expire?</h3>
<p>Property orders do not have an expiry date, but they contain deadlines you must meet. Parenting orders generally stop applying to a child who turns 18, marries or enters a de facto relationship.</p>

<h2 id="breach">What happens if someone breaches consent orders?</h2>
<p>Consent orders are court orders, so breaking them can have serious consequences.</p>
<ul>
  <li><strong>Property orders:</strong> the court can enforce them. Depending on the orders, that can include having documents signed on a person's behalf, ordering a sale or recovering money owed.</li>
  <li><strong>Parenting orders:</strong> you can file a contravention application. If there was no reasonable excuse, results can include make-up time, a parenting program, a bond, a fine or, in the most serious cases, imprisonment.</li>
</ul>
<p>Keep records, put your concerns in writing and get advice early. If the breach comes from confusion or changed circumstances, mediation may fix it faster. Our guide to <a href="/enforcing-consent-orders-australia/">enforcing consent orders</a> covers each step.</p>

<h2 id="states">Consent orders in your state or territory</h2>
<p>Family law is national. The process, form and $215 fee are the same in <strong>New South Wales, Victoria, Queensland, South Australia, Tasmania, the ACT and the Northern Territory</strong>. Whether you live in Sydney, Melbourne, Brisbane or Adelaide, you file online with the Federal Circuit and Family Court of Australia.</p>
<p><strong>Western Australia is different.</strong> It has its own court, forms and filing process, and separate laws apply to some de facto matters. Use the {cite("fcwa_consent")} page if you live in Perth or elsewhere in WA.</p>
<p>Mediations Australia works with separated couples in every state and territory, in person or online.</p>
<p><em>This guide was last reviewed on 26 December 2026. It is general information, not legal advice.</em></p>
"""
 + inline_cta("Ready to make your agreement official? Tell us where things are up to and we will help you plan the next step.", "Book a free consultation")
 ,
 [("What are consent orders in Australia?",
   "Consent orders are court orders made from an agreement that both people have signed. They can cover property, superannuation, spousal maintenance and parenting, and they are legally binding once the court makes them."),
  ("Can you get consent orders before your divorce is final?",
   "Yes. You can apply for consent orders any time after you separate. You do not need to be divorced or to have applied for a divorce. For property, do not leave it later than 12 months after a divorce takes effect."),
  ("How long do consent orders take to be approved?",
   "Many applications are finished about 6 to 8 weeks after filing. Simple applications can be quicker, while complex ones or those with errors can take around 12 weeks or longer."),
  ("How much do consent orders cost in 2026?",
   "The court filing fee is $215 from 1 July 2026, whether you apply for parenting orders, property orders or both. Professional drafting often costs between $1,500 and $3,500, depending on complexity. Fee exemptions may be available for concession card holders or people in financial hardship."),
  ("Do both parties need to sign consent orders?",
   "Yes. Both people must sign and date every page of the proposed orders and sign a Statement of Truth in the application. The application must be filed within 90 days of the first Statement of Truth being signed."),
  ("Why would a court reject consent orders?",
   "Common reasons are an unexplained and apparently unfair property split, vague wording, figures that do not match, missing superannuation documents, or parenting orders that do not address safety or the child's best interests. The court will often ask for corrections first."),
  ("Do I need a lawyer for consent orders?",
   "No. The court provides a free do-it-yourself kit. Legal advice is strongly recommended because property orders are intended to be final and are very difficult to change."),
  ("Do consent orders require full financial disclosure?",
   "Yes, if they deal with property or money. Each person must give full and honest information about their income, assets, debts and superannuation. Orders made without it can later be set aside."),
  ("Can consent orders be overturned?",
   "Property orders can be set aside only in limited situations, such as fraud, duress, hidden assets or orders that have become impracticable. Parenting orders can be changed by agreement, or by the court after considering whether circumstances have changed significantly and what is best for the child."),
  ("Can consent orders include superannuation?",
   "Yes. A superannuation splitting order moves part of one person's super to the other. You need current proof of value, and must give the fund's trustee written notice at least 28 days before you file.")],
 [("consent-orders","Consent Orders Service"),
  ("consent-orders-example","Consent Orders Example"),
  ("enforcing-consent-orders-australia","Enforcing Consent Orders"),
  ("bfa-or-consent-orders","BFA or Consent Orders?"),
  ("property-settlement-after-separation","Property Settlement After Separation"),
  ("how-to-change-parenting-orders","How to Change Parenting Orders")],
 read_min=14, published="2026-06-02",
 closing=("Agreed, or nearly there? <em>Make it official.</em>",
          "Book a free, confidential consultation with Mediations Australia, or call (02) 7227 7373. We will help you work out the simplest path to a binding agreement."))

print("consent-orders-explained built")

# ---- PROPERTY SETTLEMENT AFTER SEPARATION (biggest cluster) ----
post("property-settlement-after-separation",
 "Property Settlement After Separation in Australia (2026)",
 "A complete guide to property settlement after separation: four-step process, asset pool, time limits, disclosure, super, and how to settle without court.",
 "Property &amp; finances",
 "Property Settlement <em>After Separation</em>",
 "A property settlement divides your assets, debts and superannuation after a relationship ends. There's no automatic 50/50 \u2014 the outcome turns on contributions, future needs and what's fair. This guide covers the full process, the time limits, and how to settle without a court battle.",
 [("what-is","What is a property settlement?"),
  ("four-step","The four-step process"),
  ("asset-pool","What's in the asset pool?"),
  ("disclosure","The duty of disclosure"),
  ("super","Superannuation splitting"),
  ("time-limits","Time limits that apply"),
  ("how-to-settle","How to settle without court"),
  ("formalise","Making it legally binding")],
 key_takeaway("Property settlement follows a four-step process under the Family Law Act: identify the asset pool, assess contributions, weigh future needs, and check the result is just and equitable. Both parties must fully disclose their finances. Married couples generally have 12 months after divorce to apply; de facto couples have two years from separation. Mediation is the fastest route to a fair, binding outcome.")
 + f"""
<h2 id="what-is">What is a property settlement?</h2>
<p>A property settlement is the formal division of everything you and your former partner own and owe after separating. It's separate from the divorce itself \u2014 you don't have to be divorced (or even married) to do one. It applies to married and {('de facto')} couples alike, and covers the whole financial picture, not just the family home.</p>
<p>The governing law is the {cite("family_law_act")}, which sets out how property is to be divided. Crucially, it does not prescribe a fixed split.</p>
"""
 + inline_cta("Facing a property settlement? Get a clear, honest view of where you stand in a free initial consultation.")
 + f"""
<h2 id="four-step">The four-step process</h2>
<p>Courts and mediators apply the same four-step framework:</p>
<figure class="tbl"><table><caption>The four-step property settlement process</caption>
<thead><tr><th>Step</th><th>What it involves</th></tr></thead>
<tbody>
<tr><td>1. Identify &amp; value the asset pool</td><td>List all assets, debts and superannuation, jointly and individually held.</td></tr>
<tr><td>2. Assess contributions</td><td>Financial and non-financial contributions across the whole relationship.</td></tr>
<tr><td>3. Consider future needs</td><td>Earning capacity, age, health, and care of children.</td></tr>
<tr><td>4. Just and equitable</td><td>Step back and confirm the overall division is genuinely fair.</td></tr>
</tbody></table></figure>
<p>This is the same framework explained in our guide to <a href="/what-am-i-entitled-to-in-a-separation-in-australia/">what you're entitled to in a separation</a>.</p>

<h2 id="asset-pool">What's in the asset pool?</h2>
<ul>
  <li>The family home and any other real estate</li>
  <li>Superannuation (treated as property and able to be split)</li>
  <li>Savings, shares, and investments</li>
  <li>Vehicles, furniture and valuables</li>
  <li>Business interests, companies and trusts</li>
  <li>Debts and liabilities, which reduce the net pool</li>
</ul>
<p>Even assets held in one name alone, or acquired after separation, can form part of the pool depending on the circumstances.</p>
"""
 + callout("Beware of overlooked assets",
   "Superannuation, cryptocurrency, business goodwill and even inheritances can all be relevant. Full disclosure protects you \u2014 if assets surface later, a settlement can be reopened.")
 + f"""
<h2 id="disclosure">The duty of disclosure</h2>
<p>Both parties have a strict duty of full and frank financial disclosure, set out by the {cite("fcfcoa_disclosure")}. That means providing complete, honest information about income, assets, debts and financial resources. Hiding assets is taken seriously and can lead to penalties or a settlement being set aside. Mediation works best when disclosure is done thoroughly up front.</p>

<h2 id="super">Superannuation splitting</h2>
<p>Superannuation is treated as property under family law and can be split between partners. This is especially important where one partner has a much smaller balance because they reduced paid work to raise children. A super split is formalised through consent orders or a binding financial agreement. <a href="/financial-agreements-mediation/">See how financial agreements work \u2192</a></p>
"""
 + inline_cta("Worried something's being hidden, or unsure how super is split? We'll help you get full clarity.")
 + f"""
<h2 id="time-limits">Time limits that apply</h2>
<ul>
  <li><strong>Married couples:</strong> generally 12 months from the date a divorce becomes final.</li>
  <li><strong>De facto couples:</strong> generally two years from the date of separation.</li>
</ul>
<p>Miss the limit and you may need the court's permission to proceed, which isn't guaranteed. Acting promptly \u2014 and using mediation to move quickly \u2014 protects your position. <a href="/de-facto-mediation/">See de facto time limits \u2192</a></p>

<h2 id="how-to-settle">How to settle without court</h2>
<p>Most property settlements never need a judge. <a href="/property-settlement-mediation/">Property settlement mediation</a> lets you and your former partner work through the four-step framework with a neutral mediator and reach a fair agreement \u2014 in weeks, privately, and at a fraction of litigation's cost. It keeps the decision in your hands rather than handing it to a court. <a href="/mediate-or-litigate/">Compare mediation and litigation \u2192</a></p>

<h2 id="formalise">Making it legally binding</h2>
<p>Once you agree, formalise it \u2014 don't leave it informal. You can do this through <a href="/consent-orders-explained/">consent orders</a> (court-approved) or a <a href="/financial-agreements-mediation/">binding financial agreement</a> (a private contract). Either way, formalising closes off future claims and gives both parties certainty. <a href="/bfa-or-consent-orders/">Not sure which to choose? \u2192</a></p>
"""
 ,
 [("Is property split 50/50 after separation?",
   "Not automatically. The division follows a four-step process considering the asset pool, contributions, future needs and overall fairness. It may be 50/50 or weighted either way."),
  ("What's included in a property settlement?",
   "The family home, other real estate, superannuation, savings, shares, vehicles, business interests, trusts, and debts \u2014 jointly and individually held, sometimes including assets acquired after separation."),
  ("How long do I have to claim a property settlement?",
   "Married couples generally have 12 months from when the divorce is final; de facto couples generally have two years from separation. Late applications need the court's permission."),
  ("Can I do a property settlement without going to court?",
   "Yes. Most are resolved through mediation and then made binding via consent orders or a financial agreement, without a court hearing."),
  ("Is superannuation included in a property settlement?",
   "Yes. Superannuation is treated as property and can be split between partners, formalised through consent orders or a binding financial agreement.")],
 [("property-settlement-mediation","Property Settlement Mediation"),
  ("what-am-i-entitled-to-in-a-separation-in-australia","What Am I Entitled To?"),
  ("consent-orders-explained","Consent Orders Explained"),
  ("financial-agreements-mediation","Binding Financial Agreements"),
  ("de-facto-mediation","De Facto Mediation"),
  ("cost-of-divorce-in-australia","Cost of Divorce")],
 read_min=11)

print("property-settlement-after-separation built")
