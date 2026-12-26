#!/usr/bin/env python3
"""Fixed-price separation package page (/separation-package/).

BEFORE THIS GOES LIVE: confirm panel lawyers, their fixed fees and who drafts the consent orders.
Prices are set once below. Run: python3 build/gen_package.py, then gen_meta.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from templates import (head, nav, page_end, crumb_html, faq_html, org_schema, faq_schema,
                       breadcrumb_schema, service_schema, BOOK_URL, PHONE, PHONE_HREF)
OUT = os.environ.get("MED_SITE_OUT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = "separation-package"

STAGE1, STAGE2 = 1500, 1450                       # per person, before GST
EACH = STAGE1 + STAGE2
g = lambda n: f"${n * 1.1:,.0f}"                  # with GST
x = lambda n: f"${n:,}"                           # before GST

TITLE = "Fixed Price Separation Package | Mediations Australia"
DESC = f"Mediation, written agreement, consent orders and independent legal advice for you both. One fixed price of {g(EACH)} each, including GST. Start with a free call."
assert len(TITLE) <= 60 and len(DESC) <= 160, (len(TITLE), len(DESC))

BOOK = f'<a class="btn btn-primary" data-pkg="book" href="{BOOK_URL}">Book a free call <span class="arr">&rarr;</span></a>'

QA = [
 ("What if we don't reach an agreement?", f"You don&rsquo;t pay the second stage. Stage one ({g(STAGE1)} each) covers the private calls, the preparation and the mediation session. Stage two only starts once you have both agreed on the terms."),
 ("Do we both need our own lawyer?", "The package includes independent legal advice for each of you, from two separate law firms. Each lawyer works only for the person they are advising. Your mediator stays neutral and doesn&rsquo;t give either of you legal advice."),
 ("What isn't included?", f'The court filing fee for consent orders (currently $215), valuations, accounting or tax advice, and your divorce application. Extra mediation time is $400 + GST an hour, and only if you both agree to it. We&rsquo;ll tell you about any extra cost before you commit to it.'),
 ("Is the agreement legally binding?", 'Once the court approves your consent orders, yes. Until then, a mediated agreement isn&rsquo;t a court order. <a href="/consent-orders-explained/">Read how consent orders work</a>.'),
 ("How long does it take?", 'It depends on how quickly you can both share your financial information and meet. After we file, the court needs time to review the application. See <a href="/how-long-do-consent-orders-take/">how long consent orders take</a>.'),
 ("Can we use this if we have a business or a trust?", "Often, yes, but it usually takes more work. We&rsquo;ll give you a fixed quote for your situation before you decide."),
 ("What if my ex hasn't agreed to take part yet?", 'Start with a free call on your own. We can invite the other person to mediation for you. See <a href="/our-fee-structure/">our fees</a> for what that costs.'),
 ("Do you help people in Western Australia?", "Yes, but Western Australia has its own family court, forms and rules. Tell us on your free call and we&rsquo;ll confirm what the package can cover for you."),
]

CSS = """<style>
.pk-price{background:var(--sage-deep);color:#fff;border-radius:20px;padding:clamp(28px,4vw,44px);display:grid;grid-template-columns:1fr 1fr;gap:clamp(28px,4vw,52px);align-items:center}
.pk-price p{color:#e4eaf6;margin:0 0 10px;line-height:1.6}.pk-price h2{color:#fff;font-size:clamp(1.5rem,3vw,2rem);line-height:1.2;margin:0 0 14px}
.pk-price .pk-num{font-size:clamp(2.6rem,6vw,3.6rem);font-weight:700;color:#fff;line-height:1.05;margin:0}
.pk-price .pk-num small{font-size:1.05rem;font-weight:600;margin-left:8px;color:#fff}
.pk-stage{background:#fff;border-radius:14px;padding:20px 22px;margin-bottom:14px}.pk-stage:last-child{margin:0}
.pk-stage p{color:var(--ink);margin:0;font-size:.97rem}.pk-stage .pk-st{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;font-weight:700;margin-bottom:5px;color:var(--sage-deep)}
.pk-inc{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:28px}
.pk-inc>div{background:var(--cream);border:1px solid var(--line);border-radius:16px;padding:24px}.pk-inc h3{font-size:1.08rem;margin:0 0 6px;color:var(--sage-deep);line-height:1.35}.pk-inc p{margin:0;font-size:.96rem;line-height:1.6;color:var(--ink-soft)}
.pk-sec{padding:clamp(44px,6vw,76px) 0 0}.pk-sec>.wrap>h2,.pk-sec>.wrap-narrow>h2{font-size:clamp(1.7rem,3.6vw,2.5rem);line-height:1.2;color:var(--sage);margin:0 0 12px}
.pk-lede{color:var(--ink-soft);font-size:1.06rem;max-width:62ch;margin:0}
.pk-tbl{width:100%;border-collapse:collapse;margin-top:26px;font-size:.98rem}.pk-tbl th,.pk-tbl td{text-align:left;padding:14px 16px;border-bottom:1px solid var(--line);vertical-align:top;line-height:1.5}
.pk-tbl thead th{background:var(--sage-deep);color:#fff}.pk-tbl td:last-child{background:var(--cream)}.pk-tbl tr:last-child td,.pk-tbl tr:last-child th{font-weight:700}
.pk-quiz{background:var(--cream);border:1px solid var(--line);border-radius:20px;padding:clamp(24px,4vw,40px);margin-top:26px;scroll-margin-top:96px}
.pk-quiz fieldset{border:0;padding:0;margin:0}.pk-quiz legend{font-weight:700;font-size:1.2rem;line-height:1.4;color:var(--ink);margin:0 0 16px;padding:0}
.pk-quiz .pk-step{font-size:.88rem;font-weight:600;color:var(--ink-soft);margin:0 0 8px}
.pk-opt{display:block;width:100%;text-align:left;background:#fff;border:1.5px solid var(--line);border-radius:12px;padding:16px 18px;margin-bottom:10px;font:600 1rem/1.45 var(--sans);color:var(--ink);cursor:pointer}
.pk-opt:hover,.pk-opt:focus-visible{border-color:var(--sage);outline:2px solid var(--sage);outline-offset:1px}
.pk-back{background:none;border:0;color:var(--sage-deep);text-decoration:underline;font:600 .95rem var(--sans);padding:10px 0;cursor:pointer}
.pk-res h3{font-size:1.4rem;line-height:1.3;color:var(--sage-deep);margin:0 0 10px}.pk-res p{margin:0 0 16px;line-height:1.65}
.pk-btns{display:flex;gap:12px;flex-wrap:wrap;align-items:center}
@media(max-width:600px){.pk-price .pk-num small{display:block;margin:8px 0 0;line-height:1.3}}
@media(max-width:860px){.pk-price{grid-template-columns:1fr}.pk-inc{grid-template-columns:1fr}}
@media(max-width:600px){.pk-tbl thead{display:none}.pk-tbl,.pk-tbl tbody,.pk-tbl tr,.pk-tbl td,.pk-tbl th{display:block}.pk-tbl tr{border:1px solid var(--line);border-radius:14px;overflow:hidden;margin-bottom:14px}.pk-tbl th[scope=row]{background:var(--sage-deep);color:#fff}.pk-tbl td::before{content:attr(data-l);display:block;font-size:.82rem;font-weight:600;color:var(--ink-soft)}.pk-btns .btn{width:100%;justify-content:center}}
</style>"""

INC = [
 ("A private call with each of you", "We speak to you separately first, to check that mediation is safe and suitable and to hear what matters to you."),
 ("One mediation session", "Up to 3.5 hours online with an accredited mediator, covering property, parenting or both."),
 ("Your agreement in writing", "What you decide, set out clearly, so you both know exactly what you&rsquo;ve agreed."),
 ("Independent legal advice for each of you", "Two separate lawyers, one each, so you both understand the agreement before you sign."),
 ("Consent orders, prepared for the court", "The documents drafted and ready to file, so your agreement can become legally binding."),
 ("One case manager", "The same person from start to finish, so you always know who to call and what happens next."),
]
ROWS = [
 ("Mediation, 3.5 hours", "$3,000 + GST", "Included"),
 ("Consent orders drafted", "Typically $1,500&ndash;$3,500", "Included"),
 ("Legal advice for each of you", "Two lawyers to find, each with their own fees", "Included"),
 ("Keeping it all moving", "You", "Your case manager"),
 ("Total for both of you", "About $4,500&ndash;$6,500 before GST, <em>plus</em> two lawyers&rsquo; fees", f"{g(EACH*2)} including GST ({x(EACH*2)} + GST)"),
]

QUIZ = """<script>(function(){
var box=document.getElementById('pkQuiz');if(!box)return;
function t(n,p){try{if(typeof gtag!=='undefined')gtag('event',n,p||{});}catch(e){}}
var Q=[
 {k:'safe',q:'Is there any family violence, or do you feel afraid of or pressured by the other person?',o:[['no','No'],['yes','Yes, or I\\u2019m not sure']]},
 {k:'both',q:'Are you both willing to work this out together?',o:[['yes','Yes, we both are'],['maybe','I think so'],['no','Not yet, or I haven\\u2019t asked']]},
 {k:'what',q:'What do you need to sort out?',o:[['property','Property and money'],['parenting','Arrangements for the children'],['both','Both']]},
 {k:'court',q:'Has either of you already started a court case?',o:[['no','No'],['yes','Yes']]},
 {k:'complex',q:'Do you have a business, a trust, or property overseas?',o:[['no','No'],['yes','Yes, at least one']]}],a={},i=0;
var BOOK='<a class="btn btn-primary" data-pkg="quiz_book" href="/book-a-consultation/">Book a free call <span class="arr">\\u2192</span></a>';
function result(){
 var h,p,b=BOOK;
 if(a.safe==='yes'){h='Let\\u2019s put your safety first';p='This package may not be right for you, and that\\u2019s okay. If you\\u2019re in danger, call <strong>000</strong>. For free, confidential support at any time, call <a href="tel:1800737732">1800RESPECT (1800 737 732)</a>. You don\\u2019t have to mediate where there is family violence. <a href="/domestic-violence-and-family-law/">Read about your options</a>.';b='<a class="btn btn-primary" href="tel:1800737732">Call 1800RESPECT</a>';}
 else if(a.both==='no'){h='You can still take the first step on your own';p='The package needs you both on board, but you don\\u2019t have to organise that alone. Book a free call and we\\u2019ll talk through how we can invite the other person.';}
 else if(a.court==='yes'){h='We may still be able to help';p='Many people settle after a court case has started, but the steps are different. If you have a lawyer, speak to them first. Then book a free call and tell us about any court dates.';}
 else if(a.complex==='yes'){h='You\\u2019ll probably need a tailored quote';p='A business, a trust or overseas property usually means more work. Book a free call and we\\u2019ll give you a fixed quote before you decide.';}
 else{h='This package looks like a good fit';p=(a.both==='maybe'?'The next step is making sure the other person is comfortable with it too. ':'')+'Book a free call. We\\u2019ll answer your questions, check that it suits you both, and confirm the price before you pay anything.';}
 t('package_quiz_finished'); /* never send answers or the result */
 box.innerHTML='<div class="pk-res" tabindex="-1"><h3>'+h+'</h3><p>'+p+'</p><div class="pk-btns">'+b+'<button type="button" class="pk-back" data-r>Start again</button></div></div>';box.firstChild.focus({preventScroll:true});
}
function show(f){var q=Q[i];box.innerHTML='<p class="pk-step">Question '+(i+1)+' of '+Q.length+'</p><fieldset><legend tabindex="-1">'+q.q+'</legend>'+q.o.map(function(o){return'<button type="button" class="pk-opt" data-v="'+o[0]+'">'+o[1]+'</button>';}).join('')+'</fieldset>'+(i?'<button type="button" class="pk-back" data-b>Back</button>':'');if(f)box.querySelector('legend').focus({preventScroll:true});}
box.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;
 if(b.hasAttribute('data-r')){a={};i=0;return show(true);}if(b.hasAttribute('data-b')){i--;return show(true);}
 var v=b.getAttribute('data-v');if(!v)return;if(!i)t('package_quiz_start');a[Q[i].k]=v;
 if(Q[i].k==='safe'&&v==='yes')return result();i++;i<Q.length?show(true):result();});
document.addEventListener('click',function(e){var c=e.target.closest('[data-pkg]');if(c)t('package_cta_click',{cta:c.getAttribute('data-pkg')});});
show();})();</script>"""

hero = ("background-image:linear-gradient(to right,rgba(245,249,255,1) 0%,rgba(245,249,255,.95) 38%,rgba(245,249,255,.7) 55%,"
        "rgba(245,249,255,.2) 75%,rgba(245,249,255,0) 82%),url('/assets/images/hero-consent-orders-mediation.jpg');background-size:cover;background-position:center 50%;position:relative")

d = head(TITLE, DESC, SLUG, extra_schema=[org_schema(), service_schema("Fixed price separation package", DESC, SLUG),
         breadcrumb_schema([("Home", ""), ("Separation package", SLUG)]), faq_schema(QA)]) + nav()
d += f"""{CSS}<main id="main">
{crumb_html([("Home",""),("Separation package",None)])}
<section class="phero" style="{hero}"><div class="phero-blob" style="opacity:.2"></div><div class="wrap">
<h1>Your separation, start to finish, <em>one fixed price</em></h1>
<p class="lede">Mediation, a written agreement, consent orders and independent legal advice for each of you. One team, one price, and you know the cost before you begin.</p>
<div class="phero-cta">{BOOK}
<a href="#suit" class="btn btn-ghost" data-pkg="quiz">See if it suits you <span class="arr">&darr;</span></a></div>
</div></section>

<section class="pk-sec"><div class="wrap"><div class="pk-price">
<div><h2>What it costs</h2><p class="pk-num">{g(EACH)}<small>each, including GST</small></p>
<p style="margin-top:12px">That&rsquo;s {g(EACH*2)} for both of you ({x(EACH)} + GST each). There are no hourly bills.</p>
<p>The court filing fee is separate, currently $215.</p></div>
<div><div class="pk-stage"><div class="pk-st"><span>Stage 1: Reach an agreement</span><span>{g(STAGE1)} each</span></div><p>Private calls, preparation and your mediation session.</p></div>
<div class="pk-stage"><div class="pk-st"><span>Stage 2: Make it official</span><span>{g(STAGE2)} each</span></div><p>Written agreement, legal advice for each of you, and consent orders. You only pay this if you reach an agreement.</p></div></div>
</div></div></section>

<section class="pk-sec"><div class="wrap"><h2>Everything you need in one place</h2>
<p class="pk-lede">Reaching an agreement is only half the job. The package takes you all the way to documents ready for the court.</p>
<div class="pk-inc">{"".join(f"<div><h3>{h}</h3><p>{p}</p></div>" for h, p in INC)}</div></div></section>

<section class="pk-sec"><div class="wrap-narrow"><h2>Arranging it yourself, or one package</h2>
<table class="pk-tbl"><thead><tr><th scope="col">What you need</th><th scope="col">Arranged separately</th><th scope="col">With the package</th></tr></thead><tbody>
{"".join(f'<tr><th scope="row">{a}</th><td data-l="Arranged separately">{b}</td><td data-l="With the package">{c}</td></tr>' for a, b, c in ROWS)}
</tbody></table></div></section>

<section class="pk-sec" id="suit"><div class="wrap-narrow"><h2>See if it suits you</h2>
<p class="pk-lede">Five quick questions. Your answers stay on this page and aren&rsquo;t sent to us.</p>
<div class="pk-quiz" id="pkQuiz"><p>To check if the package suits you, call us on <a href="{PHONE_HREF}">{PHONE}</a> or <a href="{BOOK_URL}">book a free call</a>.</p></div></div></section>

<section class="pk-sec"><div class="wrap-narrow"><h2>This may not be right for you if</h2></div></section>
<article class="body" style="padding-top:0"><div class="wrap-narrow"><ul>
<li>there is family violence, or either of you feels unsafe or pressured. If you&rsquo;re in danger, call <strong>000</strong>. For support, call <a href="tel:1800737732">1800RESPECT (1800 737 732)</a>;</li>
<li>you need an urgent court order;</li>
<li>one of you won&rsquo;t share financial information;</li>
<li>you already agree on everything and only need the paperwork. <a href="/consent-orders/">Consent orders on their own</a> will cost less.</li></ul>
<p>For general information, see the <a href="https://www.fcfcoa.gov.au/hdi/apply-consent-orders" target="_blank" rel="noopener">Federal Circuit and Family Court</a> and <a href="https://www.familyrelationships.gov.au/separation/family-mediation-dispute-res" target="_blank" rel="noopener">Family Relationships Online</a>.</p>
</div></article>
{faq_html(QA, heading="Common questions about the package")}
<section class="cta-band"><div class="phero-blob"></div><div class="wrap"><div><h2>Start with a free call</h2>
<p>Tell us where things are up to. We&rsquo;ll tell you honestly if this package is right for you, and if it isn&rsquo;t, what might be.</p>
{BOOK.replace('data-pkg="book"','data-pkg="book_bottom"')}
<p style="margin-top:18px">Prefer to talk now? <a href="{PHONE_HREF}" style="font-weight:700;text-decoration:underline">{PHONE}</a></p></div></div></section>
</main>""" + page_end().replace("</body>", QUIZ + "\n</body>", 1)
p = os.path.join(OUT, SLUG); os.makedirs(p, exist_ok=True)
open(os.path.join(p, "index.html"), "w").write(d)
print("Built /" + SLUG + "/")
