#!/usr/bin/env python3
"""Invitation to Mediate panels on relevant guides and service pages.

Works like plan_cta.py and runs right after it in gen_meta.py. Safe to re-run. Edit PAGES to add or drop a page.
Price must match gen_invitation.py. Deliberately NOT on family violence, narcissist, alienation,
emergency, breach or child-refusal pages: contacting an ex can be unsafe there.
"""
import os, re
import plan_cta as P
OUT = P.OUT
A, Z = "<!--invite-cta-->", "<!--/invite-cta-->"
U = "/invitation-to-mediate/"

PAGES = {
 "is-family-law-mediation-compulsory": ("Other person won&rsquo;t mediate? We&rsquo;ll ask them for you", "We contact them, explain how it works and follow up. If it&rsquo;s still a no, you get a written record that you tried."),
 "section-60i-certificates": ("Other parent won&rsquo;t take part? Start here", "We invite them to mediation for you. If they refuse or don&rsquo;t reply, our accredited practitioner can consider a certificate, at no extra charge."),
 "section-60i-certificate-guide": ("Other parent won&rsquo;t take part? Start here", "We invite them to mediation for you. If they refuse or don&rsquo;t reply, our accredited practitioner can consider a certificate, at no extra charge."),
 "how-much-does-mediation-cost": ("Not sure your ex will agree to mediation?", "Find out before you spend more. We invite them for you, answer their questions and tell you where you stand."),
 "how-mediation-works": ("Hasn&rsquo;t agreed to mediation yet? We&rsquo;ll ask", "You don&rsquo;t need the other person on board to start. We invite them for you and get you an answer either way."),
 "what-happens-if-mediation-fails": ("Didn&rsquo;t get to mediation because they wouldn&rsquo;t come?", "A calm, neutral invitation from us can go differently from one that comes from you. Either way, you get an answer in writing."),
 "conciliation-vs-mediation": ("Ready to try mediation, but they&rsquo;re not?", "We invite the other person for you, explain what mediation is and isn&rsquo;t, and tell you their answer."),
 "costs-of-going-to-court": ("Before you pay for court, try a $440 invitation", "We ask the other person to mediate, follow up and give you a written record. If they agree, you may not need court at all."),
 "my-partner-wants-me-out-understanding-your-rights-when-youre-not-on-the-title": ("Can&rsquo;t agree about the house? We can help you both talk", "Get legal advice about your rights first. When you&rsquo;re ready to sort it out together, we can invite your partner to mediation for you."),
 "buying-out-your-ex-family-home-australia": ("Want to buy your ex out, but they won&rsquo;t discuss it?", "We invite them to mediation for you, so you can talk about price and timing with someone neutral in the room."),
 "how-to-sell-property-during-a-divorce": ("Ex won&rsquo;t talk about selling? We&rsquo;ll invite them", "A neutral invitation can get a stuck conversation moving. If they still won&rsquo;t engage, you get a written record that you tried."),
 "joint-mortgage-after-separation-australia": ("Can&rsquo;t get your ex to deal with the mortgage?", "We invite them to mediation for you, so you can agree on who pays, who stays and what happens next."),
 "property-settlement-timeline": ("Settlement stuck because they won&rsquo;t engage?", "We invite them to mediation for you and follow up. If they don&rsquo;t reply, your record can help show the court that you tried."),
 "property-settlement-mediation-guide": ("They haven&rsquo;t agreed to mediate yet?", "You don&rsquo;t have to persuade them yourself. We invite them, answer their questions and get you an answer either way."),
 "property-settlement-mediation": ("They haven&rsquo;t agreed to mediate yet?", "You don&rsquo;t have to persuade them yourself. We invite them, answer their questions and get you an answer either way."),
 "ex-delaying-property-settlement": ("Tired of waiting for a reply? Let us ask", "We invite your ex to mediation, follow up and put their answer in writing, so you can plan your next step."),
 "what-is-the-average-split-in-a-divorce-settlement-australia": ("Can&rsquo;t agree on the split? Get them to the table", "We invite your ex to mediation for you, so you can work out a fair division with a neutral person guiding the talk."),
 "can-my-ex-wife-claim-money-after-divorce-in-australia": ("Want it settled for good? Start the conversation", "We invite your ex to mediation for you, so you can agree on the money side and move towards making it final."),
 "separation-guide": ("Ready to sort things out, but they&rsquo;re not?", "You can take the first step alone. We invite the other person to mediation for you and tell you where you stand."),
 "separation-under-one-roof": ("Hard to raise it at home? We can do the asking", "Living together can make these talks harder. When it&rsquo;s safe to do so, we can invite the other person to mediation for you."),
 "my-ex-wont-sign-divorce-papers": ("Still need to settle property or parenting?", "You can apply for divorce without their signature, but the rest still needs sorting out. We can invite them to mediation for you."),
 "is-family-mediation-free-australia": ("Need someone to invite your ex, without the wait?", "Free services can have waiting lists. We can invite the other person for you, follow up and give you a written record."),
 "who-pays-mediation-one-person-earns-more": ("Worried they&rsquo;ll say no because of the cost?", "We invite them for you and explain how fees can be shared, so you find out where you stand before booking."),
 "family-law-mediation": ("Only one of you wants to mediate?", "That&rsquo;s a common starting point. We invite the other person for you, answer their questions and get you an answer either way."),
 "divorce-mediation": ("Only one of you wants to mediate?", "That&rsquo;s a common starting point. We invite the other person for you, answer their questions and get you an answer either way."),
}
FIRST_BOX = {"how-much-does-mediation-cost": 0}   # keep it in the family section, not workplace
EXTRA = """<style>.icta .icta-k{display:flex;gap:8px 24px;flex-wrap:wrap;list-style:none!important;padding:0!important;margin:0 0 20px!important}
.icta .icta-k li{color:#fff!important;font-size:.98rem!important;line-height:1.5!important;margin:0!important;padding:0 0 0 24px!important;position:relative;list-style:none!important}
.icta .icta-k li::before{content:"\\2713"!important;position:absolute;left:2px;top:0;color:#f5c347!important;font-weight:700;background:none!important;width:auto!important;height:auto!important}</style>"""
JS = """<script>document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('.icta a');if(a){try{gtag('event','invite_promo_click',{position:a.closest('.icta').getAttribute('data-pos'),link:a.getAttribute('data-l')||'support'});}catch(x){}}});</script>"""


def big(h, p):
    return f"""{A}{P.CSS}{EXTRA}<aside class="pcta icta" data-pos="main" aria-label="Invitation to Mediate"><div class="pcta-h">{h}</div><p>{p}</p>
<ul class="icta-k"><li>We call you first</li><li>We contact them at least twice</li><li>You get an answer in writing</li></ul>
<div class="pcta-b"><a class="pcta-go" href="{U}" data-l="main_button">Invite them for me, $440 &rarr;</a><a class="pcta-alt" href="/book-a-consultation/" data-l="call">Book a free call first</a></div>
<p class="pcta-s">Includes GST. The fee covers the invitation, whatever they decide. If there is family violence, please talk to us first, or call <a href="tel:1800737732">1800RESPECT (1800 737 732)</a>.</p></aside>{Z}"""


MINI = f"""{A}<aside class="pcta icta pcta-mini" data-pos="end" aria-label="Invitation to Mediate"><div><div class="pcta-h">Waiting on the other person?</div><p>We&rsquo;ll invite them to mediation for you and get you an answer either way. $440 including GST.</p></div><a class="pcta-go" href="{U}" data-l="end_button">See how it works &rarr;</a></aside>{JS}{Z}"""


def _strip(d):
    def back(m):
        t = re.search(r"<template>(.*?)</template>", m[0], re.S)
        return t[1] if t else ""
    return P._strip(re.sub(re.escape(A) + ".*?" + re.escape(Z), back, d, flags=re.S))


def _swap(panel, box):
    return panel[:-len(Z)] + f"<template>{box}</template>" + Z


def apply():
    done, problems = 0, []
    for slug, (h, p) in PAGES.items():
        assert slug not in P.PAGES, slug + " already sells parenting plans"
        f = os.path.join(OUT, slug, "index.html")
        if not os.path.exists(f): problems.append(slug + ": missing"); continue
        raw = open(f).read(); d = _strip(raw)
        lo, hi = d.index("<main"), d.index("</main>")
        boxes = [(lo + m.start(), lo + m.end()) for m in P.BOX.finditer(d[lo:hi])]
        if len(boxes) >= 4:
            (a, b), (y, z) = boxes[FIRST_BOX.get(slug, 1)], boxes[-1]
            d = d[:a] + _swap(big(h, p), d[a:b]) + d[b:y] + _swap(MINI, d[y:z]) + d[z:]
        else:
            spots = []
            for m in re.finditer(r"<h2[^>]*>(.*?)</h2>", d[lo:hi], re.S):
                i = lo + m.start(); before = d[max(lo, i - 700):i]
                if re.search(r"<(nav|div|aside|section|article|header|figure|details)[^>]*>\s*$", before) or re.search(r"post-cta|btn btn-primary", before): continue
                spots.append(i)
            if len(spots) < 3: problems.append(f"{slug}: only {len(spots)} places"); continue
            first, last = spots[1], spots[-1]
            d = d[:first] + big(h, p) + d[first:last] + MINI + d[last:]
        if d != raw: open(f, "w").write(d)
        done += 1
    print(f"invitation CTAs on {done} pages" + (f"; PROBLEMS: {problems}" if problems else ""))
    assert not problems, problems


if __name__ == "__main__":
    apply()
