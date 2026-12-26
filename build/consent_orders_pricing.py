"""Fixed-price consent orders: prices, price panel and after-payment page.

Used by gen_services_v3.py (the /consent-orders/ page). Prices must match Stripe.
"live" is the live Stripe Payment Link: while empty, the button goes to the booking page.
STRIPE_TEST=1 builds with the test links. Never push that build to main.

BEFORE GOING LIVE: the law firm must confirm how fees paid in advance are held (trust money rules),
and send its own costs disclosure to the client.
"""
import os

COURT_FEE = "$215"
SUPER = "$495"
OPTIONS = [
    dict(id="co_property", name="Property and money", price="$2,750", best=False,
         line="You&rsquo;ve agreed how to divide what you own and owe.",
         items=["Proposed orders drafted by a family lawyer", "Your court application prepared", "Home, savings, vehicles and debts covered",
                f"Super split available, {SUPER} for each fund"],
         cta="Start my property orders", live="", test="https://buy.stripe.com/test_5kQaEXeB7ggjbCc5pjfIs03"),
    dict(id="co_both", name="Property and parenting", price="$3,950", best=True,
         line="You&rsquo;ve agreed on both, and want them made official together.",
         items=["Everything in both options", "One application and one court fee", "Saves $1,550 on ordering them separately",
                f"Super split available, {SUPER} for each fund"],
         cta="Start both together", live="", test="https://buy.stripe.com/test_5kQ6oH3Wt9RVbCcg3XfIs05"),
    dict(id="co_parenting", name="Parenting", price="$2,750", best=False,
         line="You&rsquo;ve agreed on the arrangements for your children.",
         items=["Proposed orders drafted by a family lawyer", "Your court application prepared", "Living arrangements, time, holidays and decisions covered",
                "Turns a parenting plan into orders a court can enforce"],
         cta="Start my parenting orders", live="", test="https://buy.stripe.com/test_8x200j0KhaVZ21C4lffIs04"),
]

CSS = """<style>
.co-sec{padding:clamp(40px,5vw,64px) 0 0;scroll-margin-top:80px}
.co-panel{background:var(--sage-deep);border-radius:20px;padding:clamp(26px,4vw,46px)}
.co-panel h2{color:#fff;font-size:clamp(1.6rem,3.2vw,2.3rem);line-height:1.2;margin:0 0 10px}
.co-panel>p{color:#e4eaf6;margin:0 0 24px;line-height:1.6;max-width:68ch}
.co-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;align-items:stretch}
.co-card{background:#fff;border-radius:16px;padding:42px 24px 24px;display:flex;flex-direction:column;position:relative}
.co-best{box-shadow:0 0 0 4px #f5c347}
.co-flag{position:absolute;top:0;left:24px;background:#f5c347;color:#1a1a1a;font-weight:700;font-size:.8rem;line-height:1.4;padding:5px 12px;border-radius:0 0 8px 8px}
.co-card h3{font-size:1.12rem;line-height:1.3;margin:0;color:var(--ink)}
.co-price{font-weight:700;font-size:2.1rem;line-height:1.25;color:var(--sage-deep);margin:0}
.co-price small{display:block;font-size:.86rem;font-weight:500;color:var(--ink-soft)}
.co-card .co-line{margin:10px 0 14px;font-size:.98rem;line-height:1.5}
.co-card ul{list-style:none;padding:0;margin:0 0 20px;flex:1}
.co-card li{position:relative;padding-left:26px;margin-bottom:9px;font-size:.95rem;line-height:1.5}
.co-card li::before{content:"\\2713";position:absolute;left:2px;color:var(--sage);font-weight:700}
.co-card h3,.co-card p{overflow-wrap:anywhere}
.co-btn{display:block;text-align:center;padding:15px 16px;border-radius:12px;font-weight:700;font-size:1rem;line-height:1.4;box-shadow:inset 0 0 0 2px var(--sage-deep);color:var(--sage-deep)}
.co-btn:hover{background:var(--sage-light)}
.co-best .co-btn{background:var(--terra);color:#fff;box-shadow:none}.co-best .co-btn:hover{background:var(--terra-deep)}
.co-panel .co-note{font-size:.92rem;margin:22px 0 0;max-width:none}.co-panel .co-note a{color:#fff;text-decoration:underline}
.co-two{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:18px}
.co-two>div{border:1px solid var(--line);background:var(--cream);border-radius:16px;padding:24px 26px}
.co-two h3{font-size:1.1rem;color:var(--sage-deep);margin:0 0 10px}
.co-two ul{margin:0;padding-left:20px}.co-two li{margin-bottom:7px;font-size:.97rem;line-height:1.55}
@media(max-width:920px){.co-grid,.co-two{grid-template-columns:1fr}.co-card{padding-top:26px}.co-best{padding-top:44px}}
</style>"""


def panel(book_url):
    test = bool(os.environ.get("STRIPE_TEST"))
    cards = ""
    for o in OPTIONS:
        link = o["test"] if test else o["live"]
        assert not link or link.startswith("https://buy.stripe.com/")
        assert test or "/test_" not in link, "Stripe TEST link in a live build"
        href = f'href="{link}" target="_blank" rel="noopener"' if link else f'href="{book_url}"'
        cards += (f'<div class="co-card{" co-best" if o["best"] else ""}">' + ('<span class="co-flag">Best value</span>' if o["best"] else "")
                  + f'<h3>{o["name"]}</h3><p class="co-price">{o["price"]}<small>for the couple, including GST</small></p>'
                  f'<p class="co-line">{o["line"]}</p><ul>' + "".join(f"<li>{i}</li>" for i in o["items"])
                  + f'</ul><a class="co-btn" data-co="{o["id"]}" {href}>{o["cta"]} &rarr;</a></div>')
    return f"""{CSS}
<section class="co-sec" id="prices"><div class="wrap">
<div class="co-panel"><h2>Already agreed? Make it legally binding.</h2>
<p>A family lawyer turns your agreement into court documents, files them, and answers the court&rsquo;s questions about the drafting. One fixed price for the two of you.</p>
<div class="co-grid">{cards}</div>
<p class="co-note">The court filing fee ({COURT_FEE}) is extra. Card payments are handled securely by Stripe. Not sure which you need, or haven&rsquo;t agreed on everything yet? <a data-co="book" href="{book_url}">Book a free call</a>.</p></div>
<div class="co-two">
<div><h3>This is right for you if</h3><ul>
<li>you both agree on all the terms</li>
<li>you&rsquo;re both willing to sign, and to share your financial information for property orders</li>
<li>neither of you feels unsafe or pressured to agree</li>
<li>you live in Australia, outside Western Australia</li></ul></div>
<div><h3>Talk to us first if</h3><ul>
<li>there&rsquo;s a business, a trust, a self-managed super fund or overseas property</li>
<li>there&rsquo;s a court case under way, or orders already in place</li>
<li>it&rsquo;s been more than 12 months since your divorce, or 2 years since your de facto relationship ended</li>
<li>there is family violence. For support, call <a href="tel:1800737732">1800RESPECT (1800 737 732)</a>, or 000 in an emergency</li></ul></div>
</div></div></section>"""


TRACK = """<script>document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('[data-co]');if(a){try{gtag('event','consent_orders_offer_click',{offer:a.getAttribute('data-co')});}catch(x){}}});</script>"""


def thank_you(out):
    from templates import head, nav, page_end, crumb_html, org_schema, PHONE, PHONE_HREF
    slug = "consent-orders/thank-you"
    d = head("What Happens Next | Consent Orders", "What happens after you order fixed-price consent orders.", slug, extra_schema=[org_schema()])
    d = d.replace('<meta name="robots" content="index, follow, max-image-preview:large">', '<meta name="robots" content="noindex, follow">')
    d += nav() + f"""<main id="main">
{crumb_html([("Home",""),("Consent orders","consent-orders"),("What happens next",None)])}
<section class="phero"><div class="phero-blob"></div><div class="wrap"><h1>Thank you. <em>Here&rsquo;s what&rsquo;s next</em></h1>
<p class="lede">If your payment went through, Stripe has shown or emailed you a confirmation.</p></div></section>
<article class="body"><div class="wrap-narrow">
<h2>Your next steps</h2>
<ol>
<li><strong>Email us to get started.</strong> Write to <a href="mailto:contact@mediationsaustralia.com.au?subject=Consent%20orders">contact@mediationsaustralia.com.au</a> from the address you paid with. Tell us both your names and the best number to call. Please don&rsquo;t send bank statements or ID yet.</li>
<li><strong>We check it&rsquo;s right for you.</strong> If your situation isn&rsquo;t suitable for the fixed price, we&rsquo;ll tell you before any work starts and offer you a refund.</li>
<li><strong>You hear from the lawyer.</strong> They&rsquo;ll send their terms for you to read and sign, and a list of what they need.</li>
<li><strong>You both check the documents.</strong> You can ask for one round of changes before you sign.</li>
<li><strong>We file with the court.</strong> The {COURT_FEE} filing fee is paid at this point. The court then reviews your application.</li>
</ol>
<h2>What to gather now</h2>
<ul>
<li>A note of what you&rsquo;ve agreed, or your mediated agreement or parenting plan</li>
<li>For property: a list of what you each own and owe, with rough values, and the name of each super fund</li>
<li>For parenting: your children&rsquo;s full names and dates of birth</li>
<li>The dates you started living together, married and separated</li>
</ul>
<h2>Before you sign</h2>
<p>The price covers preparing the documents. It doesn&rsquo;t include separate legal advice for each of you, and one lawyer can&rsquo;t advise you both. We recommend you each get your own advice before signing, because property orders are usually final.</p>
<p>Questions? Call <a href="{PHONE_HREF}">{PHONE}</a>. If you or your children aren&rsquo;t safe, call <strong>000</strong>. For support, call <a href="tel:1800737732">1800RESPECT (1800 737 732)</a>.</p>
</div></article></main>""" + page_end()
    p = os.path.join(out, slug); os.makedirs(p, exist_ok=True)
    open(os.path.join(p, "index.html"), "w").write(d)
