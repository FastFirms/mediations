"""gen_blog_batch49.py: two new cornerstones.
1. long-distance-parenting-plan-australia
2. property-valuation-family-law-australia
Based on the Family Law Act 1975, FCFCOA guidance and accredited mediator
practice. General information, not legal advice."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from gen_blog import post, key_takeaway, inline_cta, callout
from authority_sources import cite

# ─────────────────────────────────────────────────────────────────────────────
# 1. Long-distance parenting plan in Australia
# ─────────────────────────────────────────────────────────────────────────────
body1 = (
  key_takeaway("There is no law against a parent moving interstate, but if parenting "
               "orders are in place or the other parent objects, the move may need court "
               "approval or a new agreement. A well-drafted long-distance parenting plan "
               "covers block-time schedules, travel costs, communication between visits "
               "and how decisions are made — and mediation is usually the fastest way to "
               "agree one.")
  + f"""
<h2 id="what-is-long-distance-parenting">What is a long-distance parenting plan?</h2>
<p>A long-distance parenting plan is a written agreement that sets out how children will spend time with each parent when the parents live too far apart for the usual week-about or alternate-weekend schedule. It might apply when one parent relocates interstate for work, returns to their home state after separation, or simply lives several hours' drive away.</p>
<p>The plan follows the same legal framework as any parenting arrangement under the {cite('family_law_act')}. The paramount consideration is the best interests of the child, including the benefit of a meaningful relationship with both parents and protection from harm. Distance changes the logistics, not the legal principles.</p>
<p>Long-distance plans are more common than people expect. The {cite('aifs')} has found that a significant proportion of separated families live in different cities or states, often because of work, extended family or housing costs. The challenge is not whether it can work — it is designing a schedule that genuinely works for the children.</p>
"""
  + inline_cta("Living far from your children after separation? Talk to a mediator about building a plan that keeps the relationship strong.")
  + f"""
<h2 id="common-scenarios">When long-distance parenting applies</h2>
<p>Long-distance parenting usually arises in one of these situations:</p>
<ul>
  <li><strong>Relocation after separation</strong> — one parent moves back to their home city or state, often to be closer to family support.</li>
  <li><strong>Work transfer</strong> — a job opportunity requires a move interstate or to a regional area.</li>
  <li><strong>Military or FIFO parents</strong> — fly-in-fly-out or Defence Force schedules make regular weekly contact impractical.</li>
  <li><strong>Regional and rural distance</strong> — parents who both stay in the same state but live hours apart.</li>
  <li><strong>International relocation</strong> — one parent moves overseas, which raises additional legal requirements including passport consent and Hague Convention obligations.</li>
</ul>
<p>If the other parent objects to a proposed relocation, you cannot simply move with the children. You need either their written consent or court orders. Our guide to <a href="/relocation-with-children-after-separation/">relocating with children after separation</a> covers the legal requirements in detail.</p>
"""
  + inline_cta("Thinking of relocating? Get legal clarity and a workable plan before you move — book a free consultation.")
  + f"""
<h2 id="building-the-schedule">Building a workable schedule</h2>
<p>The standard alternate-weekend model does not translate to long distances. Instead, long-distance plans typically use <strong>block time</strong>: longer, less frequent stays that justify the travel. The right schedule depends on the child's age, school commitments, and the distance involved.</p>
<figure class="tbl"><table><caption>Common long-distance schedule models</caption>
  <thead><tr><th>Schedule type</th><th>How it works</th><th>Best suited to</th></tr></thead>
  <tbody>
    <tr><td>School holiday blocks</td><td>Children spend most or all school holidays with the distant parent, plus some long weekends</td><td>Interstate or long-haul distances; school-age children</td></tr>
    <tr><td>Extended weekends (monthly)</td><td>One long weekend per month with the distant parent, plus half of school holidays</td><td>2–4 hour drive; older primary and secondary age</td></tr>
    <tr><td>Alternating holiday blocks</td><td>Alternate school holidays with each parent, with the distant parent getting the longer blocks</td><td>Interstate; children who need consistency during the term</td></tr>
    <tr><td>Summer-heavy model</td><td>The distant parent has the majority of the longest holiday period (Christmas/summer), plus one other block</td><td>Very long distances; younger school-age children</td></tr>
    <tr><td>Staged plan (toddlers)</td><td>Shorter, more frequent visits with the distant parent, increasing in length as the child ages</td><td>Under-5s; building attachment gradually</td></tr>
  </tbody>
</table></figure>
<p>The best plan is one the children can rely on. Consistency matters more than perfect symmetry. A child who knows they will see the other parent for the entire April and July holidays has something concrete to look forward to, and a schedule both parents can plan around.</p>
"""
  + inline_cta("Every family's distance is different. We'll help you design a schedule around your children's real lives.")
  + f"""
<h2 id="travel-and-costs">Managing travel and costs</h2>
<p>Travel is the biggest practical issue in long-distance parenting. The plan should address:</p>
<ul>
  <li><strong>Who pays for flights or fuel?</strong> There is no automatic rule. Many plans split costs equally; others allocate them to the relocating parent or proportionally to income. The key is writing it down.</li>
  <li><strong>Who does the travel?</strong> With younger children, one parent usually accompanies them. For older children, unaccompanied minor services on airlines are common. Agree who books, who drops off and who picks up.</li>
  <li><strong>What if flights are cancelled or delayed?</strong> Build in a contingency: if travel is disrupted, how is the missed time made up?</li>
  <li><strong>Handover logistics.</strong> For driving distances, agree on a midpoint or the arrangement for pick-up and drop-off at airports or train stations.</li>
</ul>
<figure class="tbl"><table><caption>Indicative travel cost-sharing approaches</caption>
  <thead><tr><th>Approach</th><th>How it works</th><th>When it's common</th></tr></thead>
  <tbody>
    <tr><td>Equal split (50/50)</td><td>Each parent pays half of all travel costs</td><td>Both parents agreed to the distance; similar incomes</td></tr>
    <tr><td>Relocating parent pays</td><td>The parent who moved covers all or most travel</td><td>Relocation was the choice of one parent</td></tr>
    <tr><td>Proportional to income</td><td>Costs divided in proportion to each parent's income</td><td>Significant income disparity</td></tr>
    <tr><td>Each parent pays their leg</td><td>The sending parent pays the outbound trip; the receiving parent pays the return</td><td>Roughly equal distances and incomes</td></tr>
  </tbody>
</table></figure>
<p>Travel costs are not automatically covered by child support, but they can be factored into a binding child support agreement or dealt with as non-agency payments. Mediation is a practical place to agree on these details alongside the parenting schedule.</p>
"""
  + inline_cta("Can't agree on who pays for flights? A mediator can help you reach a fair cost-sharing arrangement.")
  + f"""
<h2 id="communication-plan">Staying connected between visits</h2>
<p>For children in long-distance arrangements, the time between visits can feel long. A good plan includes a communication schedule that keeps the distant parent present in the child's daily life without disrupting the household routine.</p>
<ul>
  <li><strong>Regular video calls</strong> — agree on frequency (daily, every second day, or a set number per week) and approximate timing. Consistency matters more than frequency.</li>
  <li><strong>Age-appropriate contact</strong> — younger children benefit from short, frequent calls; teenagers may prefer texting or messaging on their own terms.</li>
  <li><strong>No gatekeeping</strong> — both parents should facilitate contact rather than restrict it. A child should never feel they are doing something wrong by talking to the other parent.</li>
  <li><strong>Shared digital tools</strong> — co-parenting apps, shared photo albums and school portal access keep the distant parent informed about day-to-day events.</li>
</ul>
<p>The {cite('fcfcoa')} recognises that communication with the non-residential parent is an important part of maintaining a meaningful relationship. Including it in a written plan makes it harder for either parent to quietly let it slide.</p>
"""
  + inline_cta("Worried about staying connected with your children? Let's build a communication plan into your parenting arrangement.")
  + f"""
<h2 id="school-holidays-and-special-days">School holidays and special occasions</h2>
<p>School holidays are the backbone of most long-distance plans. A clear arrangement avoids the conflict that tends to erupt at the start of every term break. Common approaches include:</p>
<ul>
  <li><strong>Alternating holidays</strong> — the distant parent gets the first and third school holiday blocks in odd years, and the second and fourth in even years, rotating annually.</li>
  <li><strong>Fixed allocation</strong> — the distant parent always gets the longest holiday (typically the summer break), while the resident parent keeps Easter or the shorter mid-year block.</li>
  <li><strong>Split holidays</strong> — longer holiday periods are divided so each parent has a meaningful block.</li>
</ul>
<p>Special occasions — birthdays, Christmas, Mother's Day, Father's Day — also need addressing. Many plans alternate Christmas Day or split the Christmas period. Birthdays can be celebrated on the nearest available visit if the actual date falls during the other parent's time.</p>
<p>Whatever the arrangement, write it into the plan in enough detail that both parents and the children know exactly what is happening, well in advance. See our guide on <a href="/christmas-parenting-arrangements-after-separation/">Christmas parenting arrangements</a> for more detail.</p>
"""
  + inline_cta("School holidays shouldn't be a battleground. Let's agree on arrangements that everyone can rely on.")
  + f"""
<h2 id="making-it-binding">Making the plan legally binding</h2>
<p>A parenting plan agreed in mediation is a written agreement, but it is not automatically enforceable in the same way as court orders. To make it binding, you can convert it into <a href="/consent-orders-explained/">consent orders</a>, which are approved by the court and carry the force of a court order.</p>
<p>The advantage of consent orders is certainty. If one parent does not comply — for example, by refusing to make the children available for a holiday block — the other parent has a clear legal remedy. For long-distance plans where the stakes of non-compliance are high (a missed holiday block may be impossible to make up), this enforceability matters.</p>
<p>You will generally need to show the court that you attempted {cite('ag_fdr')} before applying for parenting orders, unless an exemption applies. A <a href="/section-60i-certificate-guide/">section 60I certificate</a> from your mediator is the evidence of this.</p>
"""
  + inline_cta("Want your plan to have the force of a court order? We'll guide you from mediation to consent orders.")
  + f"""
<h2 id="mediation-for-long-distance">How mediation helps with long-distance plans</h2>
<p>Long-distance parenting plans involve a lot of moving parts — schedules, travel, money, communication, decision-making — and they benefit from a structured conversation where both parents can work through the detail together. That is exactly what mediation provides.</p>
<p>A mediator experienced in family law can help you:</p>
<ol>
  <li>Design a schedule around the children's ages, schooling and developmental needs.</li>
  <li>Agree on travel responsibilities and cost-sharing.</li>
  <li>Set up a communication plan that both parents will honour.</li>
  <li>Address decision-making — who decides about schools, medical treatment and activities when parents live in different states.</li>
  <li>Build in a review mechanism so the plan adapts as children grow.</li>
  <li>Draft the agreement so it can be converted to consent orders with legal advice.</li>
</ol>
<p>Online mediation is particularly well suited to long-distance matters, since the parents may already be in different cities. See our guide to <a href="/online-mediation-australia/">online mediation</a>.</p>
"""
  + inline_cta("Living in different states? Online mediation means you can agree a plan without anyone having to travel. Book a free consultation.")
)

qa1 = [
  ("Can I move interstate with my child after separation?",
   "Not automatically. If the other parent objects or parenting orders are in place, you need their written consent or court approval. The court considers the child's best interests, including their relationship with both parents."),
  ("How do long-distance parenting plans handle school holidays?",
   "Most plans give the distant parent the majority of school holidays, either on a fixed or alternating basis. The plan should specify exactly which holidays, travel arrangements and handover logistics."),
  ("Who pays for travel in a long-distance parenting plan?",
   "There is no automatic rule. Plans commonly split costs equally, allocate them to the relocating parent, or divide them proportionally to income. The key is to agree and write it down."),
  ("Can a long-distance parenting plan be enforced?",
   "A parenting plan on its own is not enforceable like a court order. To make it binding, convert the agreement into consent orders, which carry the force of law and have remedies for non-compliance."),
  ("Is online mediation suitable for long-distance parenting disputes?",
   "Yes. Online mediation is specifically well suited because the parents are often already in different cities. The process is the same as face-to-face mediation, conducted by video."),
]

post(
  "long-distance-parenting-plan-australia",
  "Long-Distance Parenting Plan Australia (2026 Guide)",
  "How to create a long-distance parenting plan in Australia — interstate schedules, travel costs, communication, school holidays and making it legally binding.",
  "Parenting",
  "Long-distance parenting plan <em>that actually works</em>",
  "When parents live in different cities or states, the standard week-about schedule does not apply. A long-distance parenting plan uses block time, clear travel arrangements and a communication schedule to keep both parents meaningfully involved — and mediation is the fastest way to agree one.",
  [("what-is-long-distance-parenting", "What is a long-distance plan?"),
   ("common-scenarios", "When it applies"),
   ("building-the-schedule", "Building a workable schedule"),
   ("travel-and-costs", "Managing travel and costs"),
   ("communication-plan", "Staying connected between visits"),
   ("school-holidays-and-special-days", "Holidays and special occasions"),
   ("making-it-binding", "Making the plan legally binding"),
   ("mediation-for-long-distance", "How mediation helps")],
  body1, qa1,
  [("parenting-plans-guide", "Parenting Plans Guide"),
   ("relocation-with-children-after-separation", "Relocating With Children"),
   ("travelling-overseas-with-children-after-separation", "Travelling Overseas With Children"),
   ("co-parenting-mediation", "Co-Parenting Mediation"),
   ("christmas-parenting-arrangements-after-separation", "Christmas Parenting Arrangements"),
   ("how-to-change-parenting-orders", "How to Change Parenting Orders")],
  read_min=9,
)

# ─────────────────────────────────────────────────────────────────────────────
# 2. Property valuation in family law Australia
# ─────────────────────────────────────────────────────────────────────────────
body2 = (
  key_takeaway("Before you can divide property, you need to know what it is worth. "
               "Australian family law requires assets to be valued at or near the date "
               "of settlement, not at separation. A single joint expert valuation is "
               "usually cheaper and faster than duelling reports, and mediation is the "
               "ideal setting to agree on values, appoint a valuer, or negotiate a "
               "figure both parties accept.")
  + f"""
<h2 id="why-valuation-matters">Why property valuation matters in family law</h2>
<p>The first step in any property settlement is identifying and valuing the asset pool. Under the {cite('family_law_act')}, both parties have a {cite('fcfcoa_disclosure')}, which includes disclosing the value of everything they own and owe. Without agreed values, neither party can make an informed decision about what a fair split looks like.</p>
<p>Valuation disputes are one of the most common reasons property settlements stall. One party says the house is worth $1.2 million; the other says $1.4 million. That $200,000 gap can derail negotiations entirely. Getting the valuation process right — early and by agreement — is often the single biggest time-saver in a property matter.</p>
<p>Courts value assets at or near the date the matter is determined, not the date of separation. This matters because property values, superannuation balances and business profits can all change significantly between those dates. See our guide on <a href="/what-is-in-the-property-pool/">what is in the property pool</a> for the full picture of what counts.</p>
"""
  + inline_cta("Not sure what your property pool is worth? Get clarity in a free consultation before negotiations begin.")
  + f"""
<h2 id="what-needs-valuing">What typically needs to be valued</h2>
<p>The property pool in a family law matter can include a wide range of assets and liabilities. Common items that require a formal or agreed valuation include:</p>
<ul>
  <li><strong>The family home</strong> and any investment properties</li>
  <li><strong>Superannuation</strong> — which is treated as property and can be split</li>
  <li><strong>Businesses</strong> — sole traders, partnerships, companies and trusts</li>
  <li><strong>Vehicles, boats and other registered assets</strong></li>
  <li><strong>Shares and investment portfolios</strong></li>
  <li><strong>Jewellery, art and collectibles</strong> of significant value</li>
  <li><strong>Liabilities</strong> — mortgages, personal loans, credit card debts, tax debts</li>
</ul>
<p>Not everything needs a formal valuation. Bank account balances are taken at face value. Everyday household contents are often agreed on a lump-sum basis. The focus of formal valuation is usually the high-value or contested items — the home, super and any business interests.</p>
"""
  + inline_cta("Unsure which assets need a formal valuation? A mediator can help you and your ex agree on a practical approach.")
  + f"""
<h2 id="valuation-methods">Valuation methods explained</h2>
<p>Different asset types call for different valuation approaches:</p>
<figure class="tbl"><table><caption>Common valuation methods by asset type</caption>
  <thead><tr><th>Asset</th><th>Valuation method</th><th>Who provides it</th></tr></thead>
  <tbody>
    <tr><td>Residential property</td><td>Sworn valuation or market appraisal</td><td>Licensed property valuer (API/RICS)</td></tr>
    <tr><td>Investment property</td><td>Sworn valuation including rental yield</td><td>Licensed property valuer</td></tr>
    <tr><td>Superannuation</td><td>Member statement balance (accumulation) or actuarial valuation (defined benefit)</td><td>Super fund / actuary</td></tr>
    <tr><td>Small business (sole trader)</td><td>Capitalisation of future maintainable earnings, or asset-based</td><td>Business valuer / forensic accountant</td></tr>
    <tr><td>Company or trust</td><td>Discounted cash flow, net asset, or earnings multiple</td><td>Business valuer / forensic accountant</td></tr>
    <tr><td>Shares (listed)</td><td>Market price on an agreed date</td><td>Agreed between parties</td></tr>
    <tr><td>Shares (unlisted / private)</td><td>Net asset or earnings-based</td><td>Business valuer</td></tr>
    <tr><td>Motor vehicles</td><td>Market value (e.g. RedBook, dealer quote)</td><td>Agreed between parties or dealer</td></tr>
    <tr><td>Jewellery / art</td><td>Independent appraisal</td><td>Certified appraiser</td></tr>
  </tbody>
</table></figure>
<p>For real property, the most common approach is a <strong>single joint expert</strong>: both parties agree on one independent valuer, share the cost, and accept the result. This avoids the expense and delay of competing valuations and is strongly encouraged by the {cite('fcfcoa')}.</p>
"""
  + inline_cta("A single agreed valuation saves time and money. We'll help you and your ex appoint a valuer together.")
  + f"""
<h2 id="business-valuations">Business and company valuations</h2>
<p>Valuing a business is often the most complex and contested part of a property settlement. The value depends not just on what the business owns, but on its earning capacity, the owner's personal contribution to that earning capacity (known as <em>personal goodwill</em>), and the method used.</p>
<p>Key points to understand:</p>
<ul>
  <li><strong>Market value vs going-concern value.</strong> A business sold on the open market may fetch a different price from its value as a going concern. Family law typically uses the value that reflects reality — if the business is continuing, it is usually valued on a going-concern basis.</li>
  <li><strong>Personal goodwill.</strong> Where the business depends heavily on the owner's skills, reputation or relationships, the value attributable to them personally may be excluded or reduced, because it cannot be transferred to a buyer.</li>
  <li><strong>Trusts and corporate structures.</strong> Assets held in family trusts or companies are still considered part of the property pool if one party controls the entity. The value includes the net assets and any income stream.</li>
  <li><strong>Tax implications.</strong> A business valuation should account for the tax that would arise on a hypothetical sale, including capital gains tax. See our guide to <a href="/tax-on-property-settlement-australia/">tax on property settlement</a>.</li>
</ul>
<p>Business valuations typically require a forensic accountant or accredited business valuer. Costs range from a few thousand dollars for a simple sole-trader operation to $10,000 or more for a complex corporate structure. See our detailed guide on <a href="/business-in-divorce/">business in divorce</a>.</p>
"""
  + inline_cta("Business in the property pool? Get the valuation right before you negotiate — book a consultation.")
  + f"""
<h2 id="superannuation-valuation">Superannuation valuation</h2>
<p><a href="/superannuation-and-divorce/">Superannuation</a> is treated as property under family law and can be split between parties. How it is valued depends on the type of fund:</p>
<ul>
  <li><strong>Accumulation funds</strong> (the most common type) — the value is the account balance shown on the member statement. It is straightforward to establish.</li>
  <li><strong>Defined benefit funds</strong> — the benefit is a promise to pay a future income stream, not a lump sum you can point to today. These require an <strong>actuarial valuation</strong> that converts the future benefit to a present-day value, using prescribed government regulations.</li>
  <li><strong>Self-managed super funds (SMSFs)</strong> — valued on a net-asset basis, including property, shares and cash held in the fund, less liabilities. If the SMSF holds property, that property may need its own valuation.</li>
</ul>
<p>Super splitting is formalised through a superannuation splitting order (part of consent orders) or a superannuation agreement (part of a binding financial agreement). The fund itself must receive a copy and implement the split.</p>
"""
  + inline_cta("Super is often the second-largest asset after the home. Make sure it's valued correctly — talk to us.")
  + f"""
<h2 id="costs-of-valuation">What valuations cost</h2>
<p>Valuation fees vary with complexity. Here are indicative ranges:</p>
<figure class="tbl"><table><caption>Indicative valuation costs (AUD)</caption>
  <thead><tr><th>Asset type</th><th>Estimated cost</th><th>Notes</th></tr></thead>
  <tbody>
    <tr><td>Residential property (sworn valuation)</td><td>$400 – $800</td><td>Standard home; more for rural or unusual properties</td></tr>
    <tr><td>Investment property</td><td>$500 – $1,200</td><td>Includes rental and yield analysis</td></tr>
    <tr><td>Business (simple sole trader)</td><td>$3,000 – $5,000</td><td>Based on financials and tax returns</td></tr>
    <tr><td>Business (company / trust)</td><td>$5,000 – $15,000+</td><td>Depends on complexity and number of entities</td></tr>
    <tr><td>Defined benefit super (actuarial)</td><td>$1,500 – $3,000</td><td>Prescribed methodology</td></tr>
    <tr><td>SMSF</td><td>$1,000 – $3,000</td><td>Plus cost of valuing underlying assets</td></tr>
    <tr><td>Motor vehicle</td><td>Nil – $200</td><td>Often agreed from published market data</td></tr>
    <tr><td>Jewellery / art / collectibles</td><td>$200 – $1,000+</td><td>Per item or collection</td></tr>
  </tbody>
</table></figure>
<p>The total valuation bill is usually a fraction of the dispute it prevents. A single joint expert for the home and a forensic accountant for a business might cost $5,000–$8,000 combined, shared between the parties — far less than the legal fees generated by arguing about values in court.</p>
"""
  + inline_cta("Worried about valuation costs? In mediation, you share the expense and avoid paying for competing reports.")
  + f"""
<h2 id="disagreeing-on-value">What if you disagree on value?</h2>
<p>Disagreements about value are common and do not have to be deal-breakers. The usual approaches, in order of cost and escalation, are:</p>
<ol>
  <li><strong>Agree on a figure.</strong> Sometimes both parties can simply agree — using an online estimate, a recent sale of a similar property, or a market appraisal from a local agent. If both sides accept it, no formal valuation is needed.</li>
  <li><strong>Single joint expert.</strong> Both parties agree on one independent valuer, share the cost, and accept the result. This is the most efficient approach and is strongly encouraged.</li>
  <li><strong>Shadow valuation.</strong> One party commissions a valuation; the other reviews and either accepts or commissions their own. The gap between the two is then negotiated in mediation.</li>
  <li><strong>Competing valuations with a mediator.</strong> Where two valuations exist, a mediator can help the parties find the middle ground, often by examining the assumptions each valuer used.</li>
  <li><strong>Court determination.</strong> As a last resort, a court can receive expert evidence and make a finding on value. This is expensive and slow.</li>
</ol>
<p>In practice, most valuation disputes are resolved through negotiation once both parties see credible numbers. Mediation provides the structure for that conversation.</p>
"""
  + inline_cta("Can't agree on what the house is worth? A single joint valuation through mediation settles it quickly.")
  + f"""
<h2 id="mediation-and-valuation">How mediation handles property valuations</h2>
<p>Mediation does not replace the valuation process — it provides the setting in which the valuation is agreed, obtained and used. Here is how it typically works:</p>
<ol>
  <li><strong>Before the session:</strong> both parties exchange financial disclosure, including their own estimates of asset values and any valuations they have obtained.</li>
  <li><strong>At the session:</strong> the mediator works through the asset pool, identifies where values are agreed and where they are disputed, and helps the parties decide on a path forward — usually a single joint expert for the contested items.</li>
  <li><strong>After the session (if needed):</strong> the valuation is obtained, and the parties reconvene to negotiate the split based on the agreed values.</li>
  <li><strong>Formalisation:</strong> the agreement, including the values used, is recorded in a Heads of Agreement and converted to <a href="/consent-orders-explained/">consent orders</a> or a <a href="/binding-financial-agreements-guide/">binding financial agreement</a>.</li>
</ol>
<p>The advantage of doing this in mediation rather than through lawyers' correspondence is speed and cost. A mediator can often resolve a valuation dispute in a single session, whereas solicitor-to-solicitor negotiation can take months. See our <a href="/property-settlement-mediation-guide/">property settlement mediation guide</a> for the full process.</p>
"""
  + inline_cta("Ready to agree on values and move forward? Book a free consultation and we'll map out the process.")
)

qa2 = [
  ("When are assets valued in a property settlement?",
   "Assets are valued at or near the date the matter is settled or determined, not at the date of separation. This means property prices, super balances and business profits at the time of settlement are what matter."),
  ("Do I need a formal valuation for every asset?",
   "No. Bank balances, listed shares and vehicles can often be agreed from statements or published data. Formal valuations are usually needed for the family home, investment property, businesses, and defined benefit superannuation."),
  ("What is a single joint expert?",
   "A single joint expert is one independent valuer appointed by both parties. They share the cost and accept the result. It is the most efficient approach and is strongly encouraged by the court."),
  ("How much does a property valuation cost?",
   "A sworn residential valuation typically costs $400–$800. Business valuations range from $3,000 for a simple operation to $15,000 or more for complex structures. Costs are usually shared between the parties."),
  ("What if we disagree about the value of an asset?",
   "Start by trying to agree on a single joint expert. If you have competing valuations, a mediator can help you find the middle ground by examining the assumptions each valuer used. Court determination is a last resort."),
  ("Is superannuation valued differently from other assets?",
   "Accumulation funds use the account balance. Defined benefit funds need an actuarial valuation to convert a future income promise into a present-day value. SMSFs are valued on net assets, including any property held in the fund."),
]

post(
  "property-valuation-family-law-australia",
  "Property Valuation in Family Law Australia (2026)",
  "How property, businesses and superannuation are valued for Australian family law settlements — methods, costs, disputes and how mediation handles disagreements.",
  "Property &amp; finances",
  "Property valuation in family law <em>explained</em>",
  "Before you can divide property, you need to know what it is worth. This guide covers how the family home, businesses, super and other assets are valued, what it costs, and how mediation resolves valuation disputes.",
  [("why-valuation-matters", "Why valuation matters"),
   ("what-needs-valuing", "What needs to be valued"),
   ("valuation-methods", "Valuation methods"),
   ("business-valuations", "Business valuations"),
   ("superannuation-valuation", "Super valuation"),
   ("costs-of-valuation", "What valuations cost"),
   ("disagreeing-on-value", "Disagreeing on value"),
   ("mediation-and-valuation", "Mediation and valuations")],
  body2, qa2,
  [("property-settlement-after-separation", "Property Settlement After Separation"),
   ("what-is-in-the-property-pool", "What's in the Property Pool?"),
   ("business-in-divorce", "Business in Divorce"),
   ("superannuation-and-divorce", "Superannuation and Divorce"),
   ("hiding-assets-in-divorce", "Hiding Assets in Divorce"),
   ("property-settlement-mediation-guide", "Property Settlement Mediation Guide")],
  read_min=10,
)
