#!/usr/bin/env python3
"""Invitation to Mediate: sales page and after-payment page.

LIVE is the live Stripe Payment Link: while empty, the button goes to the booking page.
STRIPE_TEST=1 builds with the test link. Never push that build to main.
The price must match Stripe and the fees page ($400 + GST).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from templates import (head, nav, page_end, crumb_html, faq_html, org_schema, faq_schema,
                       breadcrumb_schema, service_schema, BOOK_URL, PHONE, PHONE_HREF)
OUT = os.environ.get("MED_SITE_OUT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG, PRICE = "invitation-to-mediate", "$440"
LIVE = "https://buy.stripe.com/00wbJ1akR6FJ8q0g3XfIs09"
TEST = "https://buy.stripe.com/test_6oU28rfFb6FJgWw4lffIs06"
_t = bool(os.environ.get("STRIPE_TEST"))
LINK = TEST if _t else LIVE
assert not LINK or LINK.startswith("https://buy.stripe.com/")
assert _t or "/test_" not in LINK, "Stripe TEST link in a live build"
HREF = f'href="{LINK}" target="_blank" rel="noopener"' if LINK else f'href="{BOOK_URL}"'

TITLE = "Invitation to Mediate: We Contact Your Ex for You | $440"
DESC = "Your ex won't mediate, or you haven't asked? We invite them for you, follow up and give you a written record of the outcome. $440 including GST."
assert len(TITLE) <= 60 and len(DESC) <= 160, (len(TITLE), len(DESC))

QA = [
 ("What if they say no?", "You get a written record that you tried and how they responded. For a parenting matter, our accredited practitioner can also consider a Section 60I certificate, at no extra charge. Then you can decide what to do next, including getting legal advice."),
 ("Do I get my money back if they say no?", "No. The fee covers our work in inviting them, whatever they decide. If we talk to you first and find that an invitation isn&rsquo;t suitable, we refund you in full before we contact anyone."),
 ("Can you guarantee a Section 60I certificate?", 'No. An accredited family dispute resolution practitioner has to decide whether one can be issued, and which type. Certificates only apply to parenting matters. <a href="/section-60i-certificates/">Read how certificates work</a>.'),
 ("Will you tell them what I&rsquo;ve said about them?".replace("&rsquo;", "'"), "No. We explain who we are, what mediation involves and how they can take part. We agree with you first on what we can mention. As mediators we stay neutral, so the invitation doesn&rsquo;t take sides."),
 ("How long does it take?", "It depends on how quickly they respond. We give them a fair chance to reply and to choose a time that suits them. We&rsquo;ll tell you what to expect when we first speak."),
 ("What does mediation cost if they agree?", 'Mediation is a separate fee, usually shared between you both. A 3.5-hour session is $1,500 + GST each. <a href="/our-fee-structure/">See our fees</a>. If that&rsquo;s out of reach, you may qualify for <a href="/access-mediation/">Access Mediation</a>, which includes the invitation.'),
 ("Can I get this for free somewhere else?", 'Possibly. Government-funded Family Relationship Centres offer free or low-cost help with parenting matters, though you may need to wait. <a href="/family-relationship-centre-vs-private-mediation/">Compare your options</a>.'),
 ("Can you do this for a workplace, business or estate dispute?", f'Yes. The process is similar, but certificates don&rsquo;t apply. <a href="{BOOK_URL}">Book a free call</a> and tell us what it&rsquo;s about.'),
]

CSS = """<style>
.iv{padding:clamp(40px,5.5vw,70px) 0 0}.iv h2{font-size:clamp(1.65rem,3.4vw,2.4rem);line-height:1.2;color:var(--sage);margin:0 0 12px}
.iv .iv-l{color:var(--ink-soft);font-size:1.06rem;max-width:62ch;margin:0 0 26px}
.iv-two{display:grid;grid-template-columns:1fr 1fr;gap:20px}
.iv-c{border-radius:18px;padding:28px;background:var(--cream);border:1px solid var(--line)}
.iv-c h3{font-size:1.25rem;line-height:1.35;margin:0 0 10px;color:var(--sage-deep)}.iv-c p{margin:0 0 12px;line-height:1.6}.iv-c p:last-child{margin:0}
.iv-c ul,.iv-buy ul{list-style:none;margin:0;padding:0}.iv-c li,.iv-buy li{position:relative;padding-left:28px;margin-bottom:10px;line-height:1.55}
.iv-c li::before,.iv-buy li::before{content:"\\2713";position:absolute;left:3px;font-weight:700;color:var(--sage)}
.iv-buy{background:var(--sage-deep);border-radius:20px;padding:clamp(28px,4vw,46px);display:grid;grid-template-columns:1.15fr 1fr;gap:clamp(28px,4vw,54px);align-items:center;scroll-margin-top:96px}
.iv-buy h2{color:#fff}.iv-buy p,.iv-buy li{color:#e4eaf6}.iv-buy li::before{color:#f5c347}.iv-buy>div>p{margin:0 0 18px;line-height:1.6}
.iv-box{background:#fff;border-radius:16px;padding:28px;text-align:center}.iv-box p{color:var(--ink);margin:0 0 14px;line-height:1.55}
.iv-box .iv-p{font-size:3rem;font-weight:700;line-height:1.1;color:var(--sage-deep);margin:0}.iv-box .iv-g{font-size:.95rem;color:var(--ink-soft);margin:2px 0 18px}
.iv-box .btn{width:100%;justify-content:center;font-size:1.05rem}.iv-box .iv-n{font-size:.88rem;color:var(--ink-soft);margin:14px 0 0}
.iv-st{counter-reset:s;list-style:none;margin:0;padding:0;display:grid;gap:14px}
.iv-st li{counter-increment:s;position:relative;padding:20px 22px 20px 74px;border:1px solid var(--line);border-radius:16px;background:#fff;line-height:1.6}
.iv-st li::before{content:counter(s);position:absolute;left:22px;top:20px;width:34px;height:34px;border-radius:50%;background:var(--sage-deep);color:#fff;font-weight:700;display:grid;place-items:center}
.iv-st b{display:block;color:var(--sage-deep);font-size:1.06rem}
.iv-safe{border-left:4px solid var(--terra);background:#fff6ef;border-radius:0 14px 14px 0;padding:22px 26px;line-height:1.65}
@media(max-width:820px){.iv-two,.iv-buy{grid-template-columns:1fr}}
</style>"""
hero = ("background-image:linear-gradient(to right,rgba(245,249,255,1) 0%,rgba(245,249,255,.95) 38%,rgba(245,249,255,.7) 55%,"
        "rgba(245,249,255,.2) 75%,rgba(245,249,255,0) 82%),url('/assets/images/hero-family-law-mediation.jpg');background-size:cover;background-position:center 50%;position:relative")
TRACK = """<script>document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('[data-iv]');if(a){try{gtag('event','invitation_click',{button:a.getAttribute('data-iv')});}catch(x){}}});</script>"""

d = head(TITLE, DESC, SLUG, extra_schema=[org_schema(), service_schema("Invitation to Mediate", DESC, SLUG),
         breadcrumb_schema([("Home", ""), ("Invitation to Mediate", SLUG)]), faq_schema(QA)]) + nav()
d += f"""{CSS}<main id="main">
{crumb_html([("Home",""),("Invitation to Mediate",None)])}
<section class="phero" style="{hero}"><div class="phero-blob" style="opacity:.2"></div><div class="wrap">
<h1>We&rsquo;ll invite your ex to mediation <em>for you</em></h1>
<p class="lede">You don&rsquo;t need their agreement to take the first step, and you don&rsquo;t have to have that conversation yourself. We contact them, explain how it works, and get you an answer either way.</p>
<div class="phero-cta"><a href="#buy" class="btn btn-primary" data-iv="hero">Send an invitation, {PRICE} <span class="arr">&darr;</span></a>
<a href="{BOOK_URL}" class="btn btn-ghost" data-iv="hero_call">Book a free call first</a></div></div></section>

<section class="iv"><div class="wrap"><h2>You find out where you stand</h2>
<p class="iv-l">Waiting and wondering can be the hardest part. Whatever they decide, you&rsquo;ll be able to move forward.</p>
<div class="iv-two"><div class="iv-c"><h3>If they say yes</h3><p>We talk to them, check that mediation suits you both, and help you book a time. Mediation is a separate fee, usually shared.</p></div>
<div class="iv-c"><h3>If they say no, or don&rsquo;t reply</h3><ul><li>You get a written record of the invitation and their response.</li><li>For parenting, our accredited practitioner can consider a Section 60I certificate, at no extra charge. You usually need one before applying to court about children.</li><li>For property, your record can help show the court that you tried.</li></ul></div></div></div></section>

<section class="iv"><div class="wrap"><div class="iv-buy" id="buy"><div><h2>Invitation to Mediate</h2><p>Everything we do to give mediation a fair chance.</p>
<ul><li>A private call with you before we contact anyone</li><li>A clear, neutral invitation in writing</li><li>Follow-up, so they&rsquo;re contacted at least twice</li><li>Someone to answer their questions about mediation</li><li>A written record of what happened</li><li>For parenting, a certificate if our practitioner can issue one</li></ul></div>
<div class="iv-box"><p class="iv-p">{PRICE}</p><p class="iv-g">including GST</p><a class="btn btn-primary" data-iv="pay" {HREF}>Invite them for me <span class="arr">&rarr;</span></a>
<p class="iv-n">Paid securely through Stripe. The fee covers our work in inviting them, so it isn&rsquo;t refunded if they say no. If it isn&rsquo;t suitable for you, we refund you in full before we contact anyone.</p></div></div></div></section>

<section class="iv"><div class="wrap-narrow"><h2>How it works</h2><ol class="iv-st">
<li><b>You pay and send us your details</b>Just your name, a safe way to contact you and what it&rsquo;s about. We don&rsquo;t need their details yet.</li>
<li><b>We call you first</b>We ask about safety, check that an invitation is a good idea, and agree on how to contact them.</li>
<li><b>We invite them</b>In writing, in a calm and neutral way. If we don&rsquo;t hear back, we follow up.</li>
<li><b>We tell you the outcome</b>If it&rsquo;s a yes, we help you both book. If it&rsquo;s a no, you get your record and we explain your next steps.</li></ol></div></section>

<section class="iv"><div class="wrap-narrow"><div class="iv-safe"><strong>Your safety comes first.</strong> If there has been family violence, or you&rsquo;re worried about how they might react, please <a href="{BOOK_URL}">talk to us</a> before you pay. You may not have to mediate at all. For free, confidential support, call <a href="tel:1800737732">1800RESPECT (1800 737 732)</a>. In an emergency, call <strong>000</strong>.</div>
<p style="margin-top:22px;color:var(--ink-soft)">For official information, see the <a href="https://www.ag.gov.au/families-and-marriage/families/family-dispute-resolution/navigating-family-dispute-resolution" target="_blank" rel="noopener">Attorney-General&rsquo;s Department on family dispute resolution</a> and the <a href="https://www.fcfcoa.gov.au/fl/pubs/pre-action-financial" target="_blank" rel="noopener">court&rsquo;s steps before starting a property case</a>.</p></div></section><div style="height:clamp(36px,5vw,64px)"></div>
{faq_html(QA, heading="Common questions about invitations")}
<section class="cta-band"><div class="phero-blob"></div><div class="wrap"><div><h2>Ready to get an answer?</h2><p>We&rsquo;ll speak to you first, and we won&rsquo;t contact them until you&rsquo;re comfortable.</p>
<a class="btn btn-primary" data-iv="pay_bottom" {HREF}>Invite them for me, {PRICE} <span class="arr">&rarr;</span></a>
<p style="margin-top:18px">Have a question first? <a href="{PHONE_HREF}" style="font-weight:700;text-decoration:underline">{PHONE}</a></p></div></div></section>
</main>""" + page_end().replace("</body>", TRACK + "\n</body>", 1)
p = os.path.join(OUT, SLUG); os.makedirs(p, exist_ok=True)
open(os.path.join(p, "index.html"), "w").write(d)

MAIL = "mailto:contact@mediationsaustralia.com.au?subject=Invitation%20to%20Mediate"
t = head("What Happens Next | Invitation to Mediate", "What happens after you order an Invitation to Mediate.", SLUG + "/thank-you", extra_schema=[org_schema()])
t = t.replace('<meta name="robots" content="index, follow, max-image-preview:large">', '<meta name="robots" content="noindex, follow">') + nav()
t += f"""<main id="main">
{crumb_html([("Home",""),("Invitation to Mediate",SLUG),("What happens next",None)])}
<section class="phero"><div class="phero-blob"></div><div class="wrap"><h1>Thank you. <em>One step left</em></h1>
<p class="lede">If your payment went through, Stripe has shown or emailed you a confirmation.</p></div></section>
<article class="body"><div class="wrap-narrow"><h2>Email us so we can call you</h2>
<p>Write to <a href="{MAIL}">contact@mediationsaustralia.com.au</a> from the address you paid with. Please include:</p>
<ul><li>your name, and a phone number that&rsquo;s safe for us to use</li><li>good times to call, and whether we can leave a message</li><li>whether it&rsquo;s about children, property or both</li><li>any court dates coming up</li></ul>
<p><a class="btn btn-primary" href="{MAIL}">Email my details</a></p>
<p><strong>Please don&rsquo;t send the other person&rsquo;s details yet.</strong> We&rsquo;ll ask for them when we speak.</p>
<h2>What happens then</h2>
<ol><li><strong>We call you.</strong> We ask about safety and check that an invitation suits your situation. If it doesn&rsquo;t, we refund you in full.</li>
<li><strong>We agree on the approach.</strong> You tell us the best way to reach them and what we can mention.</li>
<li><strong>We contact them.</strong> At least twice, including once in writing.</li>
<li><strong>We tell you the outcome,</strong> and give you a written record.</li></ol>
<p>Changed your mind, or something not right with your payment? Call <a href="{PHONE_HREF}">{PHONE}</a> before we contact them.</p>
<p>If you&rsquo;re not safe, call <strong>000</strong>. For confidential support, call <a href="tel:1800737732">1800RESPECT (1800 737 732)</a>.</p>
</div></article></main>""" + page_end()
p = os.path.join(OUT, SLUG, "thank-you"); os.makedirs(p, exist_ok=True)
open(os.path.join(p, "index.html"), "w").write(t)
print("Built /" + SLUG + "/")
