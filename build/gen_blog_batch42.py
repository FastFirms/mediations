"""gen_blog_batch42.py: two new cornerstones.
1. parenting-arrangements-for-teenagers-australia
2. joint-mortgage-after-separation-australia
Statutory details are stated from established law (Family Law Act 1975 as amended by the
Family Law Amendment Act 2023, commenced 6 May 2024; National Credit Code hardship
provisions) and should be checked by a lawyer before relying on them."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from gen_blog import post, key_takeaway, inline_cta, callout
from authority_sources import cite

# ─────────────────────────────────────────────────────────────────────────────
# 1. Parenting arrangements for teenagers
# ─────────────────────────────────────────────────────────────────────────────
body1 = (
  key_takeaway("There is no age in Australia at which a teenager legally chooses where they live, but a teenager's "
               "views carry real weight, and more weight as they mature. The arrangements that last for teens are "
               "flexible ones built around school, work, sport and friendships, agreed by the parents with the "
               "teenager's voice heard, usually through child-inclusive mediation rather than court.")
  + f"""
<h2 id="why-different">Why teenagers need a different kind of plan</h2>
<p>A parenting schedule that worked beautifully when your children were seven can fall apart by the time they are fourteen. Teenagers have part-time jobs, weekend sport, exam blocks, parties, boyfriends and girlfriends, and very firm opinions about which house has the better Wi-Fi. A rigid week-about rotation that ignores all of that tends to produce one of two outcomes: the teenager quietly stops going, or the parents spend every weekend arguing about exceptions.</p>
<p>The law has not changed its core test for older children. Under the {cite('family_law_act')}, every decision about a child is made on the basis of their <strong>best interests</strong>. What changes as children get older is how those interests are best served. Stability still matters, but for a teenager it often means stability of school, friends and routine rather than an exact count of nights.</p>
<p>That is why parents of teenagers usually do better with a plan that sets a clear framework and builds in agreed flexibility, rather than a schedule that tries to anticipate every Saturday for the next four years.</p>
"""
  + inline_cta("Your teenager's needs have changed and the old schedule no longer fits? A mediator can help you redesign it together.")
  + f"""
<h2 id="teen-views">How much say does a teenager have?</h2>
<p>This is the question most parents of teens ask first. The honest answer is: a lot, but not the final word. There is no rule that a child of 12, 14 or 16 decides where they live. Since the 2024 reforms, the best-interests factors in the Act expressly include <strong>any views expressed by the child</strong>, and courts and family consultants give those views more weight as the child's maturity and understanding grow.</p>
<p>In practice, a thoughtful 15- or 16-year-old's settled preference is very hard to override, simply because arrangements a teenager rejects tend not to work. Courts are realistic about this. At the same time, a teenager's view is weighed with everything else: why they hold it, whether it has been shaped by pressure from one parent, and whether it reflects a passing argument or a considered wish.</p>
<p>We cover the age question in more depth in <a href="/what-age-can-a-child-choose-which-parent-to-live-with/">what age can a child choose which parent to live with</a>.</p>
<figure class="tbl"><table><caption>How a teenager's views are usually heard</caption>
  <thead><tr><th>Setting</th><th>Who speaks with the teenager</th><th>What happens with their views</th></tr></thead>
  <tbody>
    <tr><td>Parents talking directly</td><td>Each parent</td><td>Useful, but teens often tell each parent what they want to hear</td></tr>
    <tr><td>Child-inclusive mediation</td><td>A trained child consultant, separately from the parents</td><td>Key themes are fed back to both parents to shape the agreement</td></tr>
    <tr><td>Family report (court)</td><td>A court family consultant or private report writer</td><td>Recorded in a report the judge relies on</td></tr>
    <tr><td>Independent Children's Lawyer</td><td>A lawyer appointed for the child in court matters</td><td>Must give the child an opportunity to express views, and puts them before the court</td></tr>
  </tbody>
</table></figure>
<p class="source-note">Child-inclusive practice is described in research by the {cite('aifs')}. Court processes are summarised on the court's website.</p>
"""
  + inline_cta("Want your teenager heard without putting them in the middle? Ask us about child-inclusive mediation.")
  + """
<h2 id="schedules">Common arrangements that work for teenagers</h2>
<p>There is no single right schedule. These are the patterns that families most often settle on for teenagers, and the reasons they choose them.</p>
<figure class="tbl"><table><caption>Typical parenting patterns for 13 to 17 year olds</caption>
  <thead><tr><th>Arrangement</th><th>How it works</th><th>Often suits</th><th>Watch out for</th></tr></thead>
  <tbody>
    <tr><td>Week-about</td><td>Alternate full weeks, changeover on Friday or Sunday</td><td>Parents living close to school; teens who like long blocks</td><td>Long gaps from one parent; friction if a teen wants to swap mid-week</td></tr>
    <tr><td>2-2-5-5</td><td>Fixed weekdays with each parent plus alternating weekends</td><td>Teens with fixed weekday sport or work</td><td>More changeovers; can feel busy for older teens</td></tr>
    <tr><td>Primary home plus flexible time</td><td>One main home, regular dinners and weekends by arrangement with the other parent</td><td>Senior students, teens with jobs, parents far apart</td><td>Needs good communication so the other relationship does not fade</td></tr>
    <tr><td>Term and holiday split</td><td>One home during school terms, larger share of holidays with the other</td><td>Parents in different cities or regions</td><td>Travel cost and fatigue; plan exam periods carefully</td></tr>
    <tr><td>Teen-led framework</td><td>A default schedule the teen can vary with notice, within agreed limits</td><td>Mature 16 and 17 year olds</td><td>Must not become a way for a teen to play parents off against each other</td></tr>
  </tbody>
</table></figure>
<p>Whichever pattern you choose, write down the default, how changes are requested, how much notice is needed and who has the final say if parents disagree. The flexibility is what makes the plan workable; the written default is what stops it turning into a weekly negotiation.</p>
"""
  + inline_cta("Not sure which pattern fits your family? We can work through the options with both of you in one session.")
  + """
<h2 id="practical">School, work, sport and phones</h2>
<p>For teenagers, most disputes are not really about which house; they are about the practical details. A good plan deals with them directly:</p>
<ul>
  <li><strong>School and exams.</strong> Agree how Year 11 and 12 assessment periods are handled, who attends parent-teacher interviews, and how school information is shared. Most schools will send reports to both parents on request.</li>
  <li><strong>Part-time work.</strong> Decide how shifts interact with the schedule and who drives. A teenager should not lose a job because one house is 40 minutes from the shop.</li>
  <li><strong>Sport and activities.</strong> Agree who pays, who transports, and whether either parent can commit the child to a new activity that falls on the other parent's time.</li>
  <li><strong>Phones and social media.</strong> Rules do not have to be identical, but broad consistency on curfews, screens and online safety reduces conflict.</li>
  <li><strong>Learner drivers.</strong> Logbook hours, insurance and car use are increasingly common flashpoints for 16 and 17 year olds.</li>
  <li><strong>Communication.</strong> Agree how the teen contacts the other parent during your time. For most families, open contact by phone and message is best.</li>
</ul>
<p>A shared calendar app can take a surprising amount of heat out of these questions. See our round-up of <a href="/best-apps-for-separated-parents/">co-parenting apps</a>.</p>
"""
  + inline_cta("Arguments about the details, not the big picture? Mediation is built for exactly this kind of practical agreement.")
  + f"""
<h2 id="refusing">When a teenager refuses to go</h2>
<p>It is very common for a teenager to resist time with one parent at some point. Sometimes it is about logistics or friends; sometimes it reflects a real breakdown in the relationship; occasionally it reflects pressure from the other parent, or something more serious that needs to be taken seriously.</p>
<p>If there are parenting orders, both parents must still make genuine efforts to comply. Courts do not expect a parent to physically force a 16-year-old into a car, but they do expect a parent to encourage the relationship and not to undermine it. If you are in this position, our guide to <a href="/child-refuses-to-see-other-parent/">when a child refuses to see the other parent</a> sets out the steps.</p>
<p>Where the reluctance has a safety basis, the response is different. If a teenager discloses abuse or family violence, their safety comes first. The court's guidance on {cite('fcfcoa_safety_risk')} explains how risk is assessed, and our <a href="/domestic-violence-and-family-law/">family violence and family law guide</a> explains when mediation is not appropriate.</p>
"""
  + callout("Mediation is not always the right step",
            "If there is family violence, abuse or a risk to anyone's safety, mediation may not be appropriate and exemptions apply. In an emergency call 000. For confidential support call 1800RESPECT on 1800 737 732.")
  + inline_cta("Your teen is pulling away from one home? Talk to us confidentially about a way forward that does not involve court.")
  + f"""
<h2 id="mediation">How child-inclusive mediation works for teens</h2>
<p>Child-inclusive mediation is often the best fit for families with teenagers because it gives the young person a genuine voice without asking them to choose between their parents. It generally works like this:</p>
<ol>
  <li><strong>Parent intake.</strong> Each parent meets the mediator separately to screen for safety and confirm the process is suitable.</li>
  <li><strong>Child consultation.</strong> A qualified child consultant meets the teenager on their own, usually for an hour. The teen can talk about what is working, what is not, and what they would like. They are told they do not have to choose.</li>
  <li><strong>Feedback session.</strong> The child consultant shares key themes with both parents, in a way agreed with the teenager.</li>
  <li><strong>Joint mediation.</strong> The parents, with the mediator, build an agreement informed by what they have heard.</li>
</ol>
<p>Parents are routinely surprised by what they learn. Teenagers often want less change than parents fear, and they frequently care more about their parents not fighting than about the precise split of nights. Information about family dispute resolution is available through {cite('frc')}.</p>
"""
  + inline_cta("Book a confidential first conversation about child-inclusive mediation for your teenager.")
  + f"""
<h2 id="formalising">Parenting plan or consent orders?</h2>
<p>Once you agree, you can record it as a <strong>parenting plan</strong> (a signed, dated written agreement, flexible but not enforceable) or as <strong>consent orders</strong> made by the court (enforceable). For teenagers, many families prefer a parenting plan precisely because it can evolve, while families with a history of non-compliance may want the certainty of orders. Our <a href="/parenting-plans-guide/">parenting plans guide</a> and <a href="/consent-orders-explained/">consent orders explained</a> cover both.</p>
<p>Keep the end-point in mind. Parenting orders cannot be made for a child who has turned 18, and in practice courts are reluctant to make detailed orders for 17-year-olds. Child support generally ends at 18, although a parent can apply to have it continue until the end of the school year if the child is still at secondary school. {cite('services_australia_cs')} explains how this works.</p>
"""
  + inline_cta("Ready to put your teen's arrangements in writing? We can help you draft a plan or consent orders.")
  + """
<h2 id="next-steps">What to do next</h2>
<p>If your current arrangements no longer fit your teenager, start with a calm conversation with your co-parent about what has changed. Agree that you will both listen to your child, but not ask them to choose. If that conversation stalls, a mediator can help you find common ground quickly, and a child consultant can bring your teenager's perspective into the room safely.</p>
<p>Court has its place, particularly where safety is at issue, but for most families with teenagers it is rarely the best place to start. Arrangements a young person helped shape are the ones they actually follow.</p>
"""
  + inline_cta("Talk to an accredited family mediator about a plan your teenager can live with.")
)

qa1 = [
  ("At what age can a teenager decide which parent to live with in Australia?",
   "There is no set age. The Family Law Act requires decisions to be made in the child's best interests, and the child's views are one factor. Those views carry more weight as the child matures, so a mature 15 or 16 year old's settled preference is usually very influential."),
  ("Can a 16 year old refuse to follow parenting orders?",
   "Parenting orders bind the parents, not the child. A parent must make genuine efforts to comply and encourage the relationship, but courts do not expect a parent to physically force an older teenager. If a teen consistently refuses, the parents should look at changing the arrangements, ideally through mediation."),
  ("What is the best parenting schedule for a teenager?",
   "There is no single best schedule. Week-about, 2-2-5-5 and a primary home with flexible time are all common. The best arrangement fits around school, work and activities and builds in agreed flexibility."),
  ("Will my teenager have to talk to a judge?",
   "Rarely. Teenagers' views are usually heard through a child consultant in child-inclusive mediation, a family consultant preparing a family report, or an Independent Children's Lawyer. Judges seldom meet children directly."),
  ("Do parenting orders end when my child turns 18?",
   "Yes. Parenting orders do not apply to a child who has turned 18. Child support usually ends at 18 too, but can be extended to the end of the school year if the child is still at secondary school."),
]

post(
  "parenting-arrangements-for-teenagers-australia",
  "Parenting Arrangements for Teenagers in Australia",
  "How much say teenagers have, schedules that suit 13 to 17 year olds, handling refusal, and how child-inclusive mediation helps parents agree.",
  "Parenting",
  "Parenting arrangements for teenagers <em>that last</em>",
  "A schedule that suited a primary schooler often breaks down in the teenage years. Here is how much say teenagers have, the arrangements that tend to work, and how families agree them without court.",
  [("why-different", "Why teenagers need a different plan"),
   ("teen-views", "How much say does a teenager have?"),
   ("schedules", "Arrangements that work for teens"),
   ("practical", "School, work, sport and phones"),
   ("refusing", "When a teenager refuses to go"),
   ("mediation", "Child-inclusive mediation for teens"),
   ("formalising", "Parenting plan or consent orders?"),
   ("next-steps", "What to do next")],
  body1, qa1,
  [("what-age-can-a-child-choose-which-parent-to-live-with", "What Age Can a Child Choose?"),
   ("child-refuses-to-see-other-parent", "Child Refuses to See Other Parent"),
   ("parenting-arrangements-for-babies-australia", "Parenting Arrangements for Babies"),
   ("how-to-change-parenting-orders", "How to Change Parenting Orders"),
   ("parenting-plans-guide", "Parenting Plans Guide"),
   ("co-parenting-mediation", "Co-Parenting Mediation")],
  read_min=9,
)

# ─────────────────────────────────────────────────────────────────────────────
# 2. Joint mortgage after separation
# ─────────────────────────────────────────────────────────────────────────────
body2 = (
  key_takeaway("Separation does not change a joint mortgage: both of you stay fully liable for the whole loan until "
               "it is refinanced, discharged or the bank releases a borrower. Keep repayments up, tell the lender if "
               "you are in hardship, and agree an interim arrangement quickly, because who pays during separation "
               "can be taken into account in the final property settlement.")
  + f"""
<h2 id="still-liable">You are both still liable for the whole loan</h2>
<p>Most home loans held by couples are <strong>joint and several</strong>. That means each borrower is responsible for the entire debt, not half of it. If your former partner stops paying, the lender can pursue you for the full amount, and missed repayments will show on both of your credit files.</p>
<p>Separating, moving out or reaching a private agreement with your ex does not change the contract with the bank. A family law agreement can decide who will pay the mortgage between the two of you, but the lender is not bound by it. Only the lender can release a borrower, and it will usually do that only if the remaining borrower can show they can service the loan alone, or if the loan is refinanced or paid out.</p>
<p>{cite('moneysmart_separation')} has a helpful checklist of the financial accounts and loans to review when you separate.</p>
"""
  + inline_cta("Worried about the mortgage while you sort out the rest? A mediator can help you agree an interim plan within weeks.")
  + f"""
<h2 id="first-steps">First steps in the weeks after separation</h2>
<ol>
  <li><strong>Keep repayments going.</strong> Even if you are not sure who should pay, protecting the loan protects you both. Arrears, default fees and credit damage reduce the pool you will later divide.</li>
  <li><strong>Get a current loan statement.</strong> Note the balance, redraw and offset amounts, interest rate and any fixed-rate break costs.</li>
  <li><strong>Consider asking the lender to require both signatures</strong> for redraw or further borrowing. Many lenders will restrict access once told of a separation, which stops either party drawing down equity.</li>
  <li><strong>Talk to the lender early if money is tight</strong> (see hardship below).</li>
  <li><strong>Keep records</strong> of every payment you make from the date of separation.</li>
</ol>
<p>You and your ex also have a {cite('fcfcoa_disclosure')}: full and frank disclosure of your financial circumstances, including loan statements and offset balances, is required in any property settlement.</p>
"""
  + inline_cta("Need help agreeing who pays what in the meantime? Book a free consultation.")
  + """
<h2 id="who-pays">Who pays the mortgage during separation?</h2>
<p>There is no automatic rule. In practice, couples land on one of a handful of interim arrangements, and the right one depends on who is living in the home, what each person earns and whether there are children.</p>
<figure class="tbl"><table><caption>Common interim mortgage arrangements</caption>
  <thead><tr><th>Arrangement</th><th>How it works</th><th>How it may be treated in settlement</th></tr></thead>
  <tbody>
    <tr><td>Keep paying as before</td><td>Repayments continue from the same joint or individual accounts</td><td>Often treated as neutral if the pattern is unchanged</td></tr>
    <tr><td>Occupant pays</td><td>The person living in the home pays the full mortgage</td><td>Payments that reduce the principal may be credited to them; the benefit of occupation may be weighed against that</td></tr>
    <tr><td>Split 50/50</td><td>Each contributes half regardless of who lives there</td><td>Usually straightforward; the non-occupant may argue for an adjustment</td></tr>
    <tr><td>Higher earner pays more</td><td>Payments reflect income, sometimes as a form of interim support</td><td>May be treated as support or as a contribution, so record what you intend</td></tr>
    <tr><td>Interest-only or reduced repayments</td><td>Lender agrees a temporary variation</td><td>Reduces pressure but the balance falls more slowly</td></tr>
  </tbody>
</table></figure>
<p>The key point is to <strong>write the interim arrangement down</strong>, including whether payments are meant to be adjusted later. Unclear interim arrangements are one of the most common sources of later argument. Our guide to <a href="/who-is-responsible-for-debts-after-separation/">who is responsible for debts after separation</a> covers the wider picture.</p>
"""
  + inline_cta("Want an interim agreement that is clear about who pays and whether it gets adjusted? We can help you write it.")
  + f"""
<h2 id="hardship">If you cannot keep up the repayments</h2>
<p>Separation often means one income now has to cover two households. If you are struggling, contact the lender before you miss a payment. Under the National Credit Code you can ask for a <strong>hardship variation</strong>, such as a temporary pause, reduced repayments or an extension of the loan term. Lenders must consider the request and respond, and many have dedicated hardship teams.</p>
<p>The free, confidential {cite('ndh')} (1800 007 007) can help you prepare a hardship request and work out a budget. If the lender does not deal with you fairly, you can lodge a free complaint with the {cite('afca')}.</p>
"""
  + callout("Do not just stop paying",
            "Stopping repayments to pressure your ex, or because you have moved out, harms you both. Arrears and default notices can lead to the lender taking action against the property, and courts take a dim view of a party who lets a shared asset deteriorate.")
  + inline_cta("Money is tight and the conversation with your ex keeps stalling? Talk to us about a quick, low-cost way to agree a plan.")
  + """
<h2 id="options">Your options for the home and the loan</h2>
<p>When it comes to the final property settlement, there are four main paths for a mortgaged home.</p>
<figure class="tbl"><table><caption>What can happen to a jointly mortgaged home</caption>
  <thead><tr><th>Option</th><th>What it involves</th><th>Key considerations</th></tr></thead>
  <tbody>
    <tr><td>Sell and divide</td><td>Sell the home, discharge the loan, divide the net proceeds as agreed</td><td>Cleanest break; agent fees and timing; market conditions</td></tr>
    <tr><td>One party buys out the other</td><td>The staying party refinances into their sole name and pays out the other's share</td><td>Must pass the lender's serviceability test alone; valuation; stamp duty relief usually available</td></tr>
    <tr><td>Deferred sale</td><td>Keep the home jointly for a set period (for example until the youngest child finishes school), then sell</td><td>Both stay on the loan; needs clear rules about payments, repairs and the sale date</td></tr>
    <tr><td>Transfer with release</td><td>One party takes the home and the lender releases the other from the loan</td><td>Lender approval is essential; without it the departing party stays liable</td></tr>
  </tbody>
</table></figure>
<p>If you are thinking of keeping the home, read <a href="/buying-out-your-ex-family-home-australia/">buying out your ex's share of the home</a> before you agree a figure. Speak with a mortgage broker early so you know what you can borrow on your own.</p>
"""
  + inline_cta("Weighing up whether to sell or keep the home? A property settlement mediation lets you test the options side by side.")
  + f"""
<h2 id="tax-duty">Refinancing, stamp duty and tax</h2>
<p>Refinancing to remove a borrower is a new loan application. Expect the lender to assess your income, expenses and dependants, and to ask for evidence of child support or spousal maintenance you will receive or pay. Breaking a fixed-rate loan can attract a break fee, so check before you commit.</p>
<p>Transfers of the family home between separating spouses or de facto partners under a court order or binding financial agreement are generally exempt from stamp duty in each state and territory, although the conditions differ. There is also a capital gains tax rollover for transfers made under a family law order or agreement, and the main residence exemption may apply. The {cite('ato')} explains the tax rules, and our guide to <a href="/tax-on-property-settlement-australia/">tax on property settlement</a> sets them out in plain English.</p>
<p>To get the stamp duty and CGT benefits, the transfer usually needs to be formalised by <a href="/consent-orders-explained/">consent orders</a> or a <a href="/binding-financial-agreements-guide/">binding financial agreement</a>. An informal handshake deal is not enough.</p>
"""
  + inline_cta("Ready to formalise the deal so the refinance and duty exemption go through? We can help you reach terms for consent orders.")
  + f"""
<h2 id="mediation">How mediation helps resolve the mortgage</h2>
<p>The mortgage is usually the most urgent money question after separation, and court is a slow way to answer it. Mediation lets you deal with the interim arrangement first and then work through the long-term options, with valuations and broker advice on the table. Many couples resolve both in one or two sessions.</p>
<p>Keep the time limits in mind. Under the {cite('family_law_act')}, property proceedings must generally be started within 12 months of a divorce becoming final, or within two years of the end of a de facto relationship. See our <a href="/property-settlement-timeline/">property settlement timeline</a> and <a href="/property-settlement-mediation-guide/">property settlement mediation guide</a>.</p>
<p>Family lawyers and mediators work well together here: lawyers can advise on what is fair and draft the orders, while mediation gives you a structured, private place to agree. Court has its place, but for a shared mortgage it is rarely the best place to start.</p>
"""
  + inline_cta("Talk to an accredited mediator about the home, the mortgage and the rest of your property settlement.")
)

qa2 = [
  ("Can I take my name off a joint mortgage after separation?",
   "Only with the lender's approval. The lender will usually require the remaining borrower to refinance into their sole name and pass a serviceability test. A family law agreement alone does not release you from the loan."),
  ("Do I have to keep paying the mortgage if I moved out?",
   "You remain liable to the lender for the whole loan whether or not you live there. Many couples agree that the person in the home pays, but write that down. Payments made after separation can be taken into account in the final settlement."),
  ("What happens if my ex stops paying the mortgage?",
   "The lender can pursue either borrower for the full amount. Keep paying if you can, keep records, and contact the lender about hardship options if needed. Raise the issue promptly in mediation or with a family lawyer."),
  ("Can my ex redraw money from our mortgage?",
   "If the loan allows redraw by either borrower, possibly. Ask the lender to require both signatures for redraw or further borrowing once you separate. Any money withdrawn can be taken into account in the property settlement."),
  ("Is there stamp duty when the house is transferred to one of us?",
   "Transfers of the family home between separating couples under consent orders or a binding financial agreement are generally exempt from stamp duty, though each state has its own conditions."),
  ("Can we keep the house jointly after separating?",
   "Yes. Some couples agree a deferred sale, for example until the children finish school. It works best with clear written terms about repayments, repairs, who lives there and when it will be sold."),
]

post(
  "joint-mortgage-after-separation-australia",
  "Joint Mortgage After Separation: Your Options",
  "Who pays a joint mortgage after separation, staying liable, hardship help, refinancing your ex off the loan, and how mediation helps you agree.",
  "Property",
  "Joint mortgage after separation <em>made clear</em>",
  "Separation does not end a joint home loan. Here is who is liable, who pays in the meantime, what to do if repayments are a struggle, and how couples agree what happens to the home.",
  [("still-liable", "You are both still liable"),
   ("first-steps", "First steps after separation"),
   ("who-pays", "Who pays during separation?"),
   ("hardship", "If you cannot keep up repayments"),
   ("options", "Your options for the home"),
   ("tax-duty", "Refinancing, stamp duty and tax"),
   ("mediation", "How mediation helps")],
  body2, qa2,
  [("buying-out-your-ex-family-home-australia", "Buying Out Your Ex's Share"),
   ("should-i-move-out-of-the-family-home", "Should I Move Out?"),
   ("who-is-responsible-for-debts-after-separation", "Debts After Separation"),
   ("tax-on-property-settlement-australia", "Tax on Property Settlement"),
   ("property-settlement-mediation-guide", "Property Settlement Mediation"),
   ("property-settlement-timeline", "Property Settlement Timeline")],
  read_min=9,
)
print("batch42 built")
