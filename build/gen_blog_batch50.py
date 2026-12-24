"""gen_blog_batch50.py: one new workplace cornerstone.
1. fair-work-dismissal-changes-2026
Sources: Fair Work Act 2009 (Cth); Workplace Relations Legislation Amendment
(Building Cooperative Workplaces No. 1) Act 2026 (No. 62, 2026), Sch 1 Pts 5-8;
Fair Work Commission fee, threshold and GenAI notices. Law as at 24 Dec 2026.
General information, not legal advice."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from gen_blog import post, key_takeaway, inline_cta
from authority_sources import cite

body1 = (
  key_takeaway("Since 7 July 2026, the Fair Work Commission can bring the parties to a "
               "general protections dismissal claim together without first deciding whether "
               "there was a dismissal. It can also decide unfair dismissal claims on the "
               "papers if both sides consent. The 21-day deadline to lodge has not changed.")
  + f"""
<h2 id="what-changed">What changed in 2026</h2>
<p>Three separate things happened this year, and they are easy to confuse. Parliament amended the Fair Work Act. The Fair Work Commission introduced rules about artificial intelligence. And the Commission proposed further rule changes that were still in draft when this guide was written.</p>
<figure class="tbl"><table><caption>Dismissal dispute changes at a glance (as at 24 December 2026)</caption>
  <thead><tr><th>Change</th><th>Status</th><th>Who it affects most</th></tr></thead>
  <tbody>
    <tr><td>The Commission can deal with a general protections dismissal claim without first deciding whether a dismissal occurred</td><td>In force for applications made on or after 7 July 2026</td><td>Employers who say the person resigned or was never dismissed</td></tr>
    <tr><td>Unfair dismissal claims can be decided on the papers with both parties' consent</td><td>In force for applications made on or after 7 July 2026</td><td>Both sides, where the facts are largely agreed</td></tr>
    <tr><td>A Full Bench can restrict further applications after a claim is dismissed as frivolous, vexatious or without reasonable prospects</td><td>In force for applications made on or after 7 July 2026</td><td>People who lodge repeated weak claims</td></tr>
    <tr><td>Use of generative AI must be disclosed and the document checked</td><td>In force from 20 October 2026</td><td>Anyone lodging a document, including employers</td></tr>
    <tr><td>21 days, instead of 7, to respond to a general protections or unlawful termination application</td><td>Draft only</td><td>Employers</td></tr>
  </tbody>
</table></figure>
<p>The legislative changes are in Schedule 1, Parts 5 to 8 of the {cite('bcw_act_2026')}. For the wider system, see our guide to <a href="/the-role-of-fair-work-australia-and-workplace-mediation/">the Fair Work system and workplace mediation</a>.</p>
"""
  + inline_cta("Not sure which of these changes touches your situation? Talk it through with a workplace mediator.")
  + f"""
<h2 id="general-protections">General protections claims move sooner</h2>
<p>A general protections dismissal claim says a person was dismissed for a reason the law prohibits. Examples include making a complaint about their employment, taking a protected type of leave, or having an attribute such as a disability or family responsibilities.</p>
<p>Before July, an employer could answer by saying there had been no dismissal at all. Perhaps the employee resigned, or a contract simply ended. After a 2020 Full Federal Court decision, <em>Coles Supply Chain Pty Ltd v Milford</em>, the Commission had to settle that question before it could hold a conference. The parties could spend months arguing over the first step and never reach the actual dispute.</p>
<p>That step has gone. The person now needs to <em>allege</em> a dismissal, and the Commission can start helping the parties resolve the matter. The rule applies to applications made on or after 7 July 2026, even if the alleged dismissal happened earlier.</p>
<p><strong>What this means for employers:</strong> attending a conference does not concede that you dismissed anyone. The change concerns the conciliation stage. If the claim does not settle, whether there was a dismissal can still be contested later.</p>
<p><strong>What this means for employees:</strong> you may reach a conference sooner, but an early conference is not a sign that your case is strong. You still need to explain what happened, when, and why you say the reason was unlawful.</p>
"""
  + inline_cta("Facing an early conference? Preparation makes the difference. Speak with a mediator before the day arrives.")
  + f"""
<h2 id="on-the-papers">Unfair dismissal decided on the papers</h2>
<p>An unfair dismissal claim can now be decided without a conference or hearing, but only if two conditions are both met. The matter must appear capable of being properly decided without the parties attending, and both parties must consent.</p>
<p>Consent is the important word. Neither side can be forced down this path. It may suit a narrow dispute where the documents tell the story. It is a poor fit where the outcome depends on whose account is believed, because no one will be questioned in person.</p>
<p>Before you agree, ask yourself:</p>
<ul>
  <li>Is there a real disagreement about what was said or done?</li>
  <li>Can I put my whole case in writing, with documents to support it?</li>
  <li>Do I understand that I may not get another chance to explain myself?</li>
  <li>Have we made a serious attempt to settle first?</li>
</ul>
<p>A paper decision is quicker and less stressful than a hearing. It is still a decision made by someone else, with a result neither side controls.</p>
"""
  + inline_cta("Rather shape the outcome than wait for a decision? Mediation keeps the result in your hands.")
  + f"""
<h2 id="repeat-claims">Limits on repeated weak claims</h2>
<p>Where the Commission dismisses an application because it is frivolous, vexatious or has no reasonable prospects of success, it can now go a step further. A Full Bench may order that the person cannot make further applications of a specified kind without permission.</p>
<p>There are safeguards. The person must have a reasonable chance to make submissions before any order is made, and permission to lodge again can be sought from the President, a Vice President or a Deputy President.</p>
<p>This is not aimed at someone who brings one honest claim and loses. For most people the practical lesson is simpler: choose the right claim the first time. The Fair Work Act generally does not let you run an unfair dismissal claim and a general protections claim about the same dismissal at the same time.</p>
<figure class="tbl"><table><caption>Unfair dismissal and general protections compared</caption>
  <thead><tr><th></th><th>Unfair dismissal</th><th>General protections (dismissal)</th></tr></thead>
  <tbody>
    <tr><td>Core question</td><td>Was the dismissal harsh, unjust or unreasonable?</td><td>Was the dismissal for a prohibited reason?</td></tr>
    <tr><td>Time to lodge</td><td>21 days after the dismissal takes effect</td><td>21 days after the dismissal takes effect</td></tr>
    <tr><td>Minimum service</td><td>6 months, or 12 months with a small business employer</td><td>None</td></tr>
    <tr><td>Income limit</td><td>$190,100 a year if no award or enterprise agreement applies</td><td>None</td></tr>
    <tr><td>Compensation limit</td><td>The lower of 26 weeks' pay or $95,050</td><td>No fixed cap if the claim proceeds to court</td></tr>
    <tr><td>If it does not settle</td><td>The Commission decides</td><td>The Commission issues a certificate, then court, or arbitration if both sides agree</td></tr>
    <tr><td>Application fee</td><td>$92.70</td><td>$92.70</td></tr>
  </tbody>
</table></figure>
<p class="source-note">Income limit, compensation cap and fee: {cite('fwc_fee_2026')}. The dollar limits apply to dismissals on or after 1 July 2026 and are indexed each year. You can ask the Commission to waive the fee for serious hardship.</p>
"""
  + inline_cta("Unsure which claim fits, or whether to claim at all? Get clear on your options early.")
  + f"""
<h2 id="ai-rules">Using AI in a Fair Work matter</h2>
<p>From 20 October 2026, anyone who uses a generative AI tool to prepare a document for a Commission case has to say so and explain how it was used. They must also check that the content is accurate and relevant. The Commission's {cite('fwc_genai')} applies to employers and representatives as well as employees.</p>
<p>AI is not banned. The concern is reliability. These tools can invent cases, misstate the law and overstate what a claim is worth. That last problem matters in settlement talks, because someone who arrives expecting an unrealistic figure can turn down a sensible offer.</p>
<p>Three habits will keep you on safe ground:</p>
<ul>
  <li><strong>Check every case, section and quote</strong> against the original source.</li>
  <li><strong>Keep witness statements in the witness's own words</strong> and based on what they personally know.</li>
  <li><strong>Do not paste in confidential information</strong>, including medical records or settlement offers.</li>
</ul>
"""
  + inline_cta("A realistic view of your matter is worth more than a long document. Talk to a person who does this every week.")
  + f"""
<h2 id="why-more-claims">Why the system is changing</h2>
<p>The Commission is dealing with more disputes than ever. It received 53,666 applications of all kinds in 2025&ndash;26, up 22 per cent in a year. Unfair dismissal applications reached 18,653, and general protections dismissal applications reached 9,024, more than double the number five years earlier.</p>
<p class="source-note">Source: {cite('fair_work')}, Annual Report 2025&ndash;26.</p>
<p>Most of the 2026 changes push in one direction: get people talking sooner and spend less time on preliminary arguments. For both sides, that makes early preparation more valuable. Our article on <a href="/workplace-disputes-are-surging-why-early-mediation-is-the-smarter-path-forward/">why workplace disputes are surging</a> looks at the causes in more detail.</p>
"""
  + inline_cta("Would you rather resolve this without joining the queue? Ask us about private workplace mediation.")
  + f"""
<h2 id="what-to-do-now">What to do in the first 21 days</h2>
<p>The changes do not extend the deadline. The 21 days are calendar days, so weekends and public holidays count, including the Christmas and New Year break. More time is only given in exceptional circumstances. Our guide to <a href="/unfair-dismissal-21-day-rule/">the 21-day rule</a> explains how the clock works.</p>
<h3>If you have lost your job</h3>
<ol>
  <li>Write down the date your dismissal took effect and count 21 days from it.</li>
  <li>Gather your contract, payslips, warnings, messages and termination letter.</li>
  <li>Get advice on which claim fits before you lodge. The {cite('fwo_unfair_dismissal')} page is a useful starting point.</li>
  <li>Decide what you want most: money, a reference, a changed record or a clean ending.</li>
</ol>
<h3>If you are the employer</h3>
<ol>
  <li>Note the response date on the Commission's paperwork. The draft 21-day response period is not something to rely on until the final rules are made.</li>
  <li>Preserve emails, notes and policies that explain the decision.</li>
  <li>If you say there was no dismissal, set that out clearly and prepare for a conference anyway.</li>
  <li>Send someone to the conference who has authority to settle.</li>
</ol>
"""
  + inline_cta("The clock is short for both sides. Book a free, confidential consultation this week.")
  + f"""
<h2 id="mediation">Where private mediation fits</h2>
<p>Commission conciliation is a good service and it resolves many disputes. It is also brief, scheduled by someone else, and only available once a claim has been lodged. Private <a href="/workplace-mediation/">workplace mediation</a> can happen earlier and allow more time.</p>
<p>It can help in three situations:</p>
<ul>
  <li><strong>Before employment ends.</strong> A performance, conduct or restructure dispute may still be repairable, or both sides may prefer to agree on a dignified exit.</li>
  <li><strong>After a dismissal.</strong> The parties can settle on terms the Commission may not order, such as an agreed statement of service, a mutual announcement or confidentiality.</li>
  <li><strong>After a conference that did not settle.</strong> A longer session can pick up where a short one ran out of time.</li>
</ul>
<p><strong>One caution:</strong> private mediation does not stop the 21-day clock. If the deadline is close, lodge first and mediate alongside the claim.</p>
<p>Mediation is not right for every dispute. If there has been violence, sexual harassment or serious bullying, or someone does not feel safe negotiating, a formal process or independent advice may need to come first. Court and tribunal decisions have their place. They are rarely the best place to start.</p>
<p>Losing a job, or being accused of treating someone unfairly, can weigh heavily. If you are struggling, Lifeline is available on 13 11 14 and Beyond Blue on 1300 22 4636. In an emergency, call 000.</p>
<p><em>This guide reflects the law as at 24 December 2026. It is general information, not legal advice.</em></p>
"""
  + inline_cta("Whether you are the employer or the employee, an early conversation costs you nothing. Book a free consultation.")
)

qa1 = [
  ("Has the 21-day deadline for unfair dismissal changed in 2026?",
   "No. Unfair dismissal and general protections dismissal applications must still be lodged within 21 calendar days after the dismissal takes effect. The Fair Work Commission only allows more time in exceptional circumstances."),
  ("Can the Commission hold a conference if the employer says there was no dismissal?",
   "Yes, for general protections dismissal applications made on or after 7 July 2026. The Commission no longer has to decide whether a dismissal occurred before it starts dealing with the dispute. The employer can still contest the point later if the matter does not settle."),
  ("Can the Commission decide my unfair dismissal claim without a hearing?",
   "Only if it appears the matter can be properly decided without the parties attending, and both parties consent. This applies to unfair dismissal applications made on or after 7 July 2026."),
  ("Do I have to tell the Fair Work Commission if I used ChatGPT or another AI tool?",
   "Yes. From 20 October 2026 you must disclose that generative AI was used to prepare a document for a Commission case, explain how it was used, and check that the content is accurate and relevant."),
  ("How long does an employer have to respond to a general protections claim?",
   "The period has been 7 days. The Commission published draft rules in November 2026 that would extend it to 21 days. As at 24 December 2026, employers should follow the date in the Commission's paperwork and check whether the final rules have been made."),
  ("Does starting private mediation pause the 21-day time limit?",
   "No. Private mediation does not stop the clock. If the deadline is close, lodge the application first. You can still mediate while the claim is on foot."),
]

post(
  "fair-work-dismissal-changes-2026",
  "Fair Work Dismissal Changes 2026: What to Know",
  "How 2026 Fair Work changes affect unfair dismissal and general protections claims: early conferences, paper decisions, AI disclosure and the 21-day limit.",
  "Workplace",
  "Fair Work dismissal changes <em>made clear</em>",
  "Dismissal disputes now run differently at the Fair Work Commission. Here is what changed in 2026, what stayed the same, and how employers and employees can resolve matters early.",
  [("what-changed", "What changed in 2026"),
   ("general-protections", "General protections claims"),
   ("on-the-papers", "Decisions on the papers"),
   ("repeat-claims", "Repeated weak claims"),
   ("ai-rules", "Using AI in a matter"),
   ("why-more-claims", "Why the system is changing"),
   ("what-to-do-now", "The first 21 days"),
   ("mediation", "Where mediation fits")],
  body1, qa1,
  [("unfair-dismissal-21-day-rule", "Unfair Dismissal and the 21-Day Rule"),
   ("unfair-dismissal-termination-mediation", "Unfair Dismissal Mediation"),
   ("general-protections-discrimination-mediation", "General Protections Mediation"),
   ("redundancy-was-it-genuine", "Was Your Redundancy Genuine?"),
   ("workplace-mediation-guide", "Workplace Mediation in Australia"),
   ("workplace-mediation-cost", "What Workplace Mediation Costs")],
  read_min=9,
)
