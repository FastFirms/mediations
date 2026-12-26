#!/usr/bin/env python3
"""Parenting plan sales panels on relevant guides and service pages.

Runs automatically at the start of gen_meta.py, so panels survive a page rebuild. Safe to re-run:
old panels are removed first. To add or drop a page, edit PAGES. Prices must match PLAN_TIERS in gen_resources.py.

Deliberately NOT on: family violence, alienation, emergency or interim orders, breached or changing
orders, a child refusing contact, sole responsibility. Don't sell to people in crisis.
"""
import os, re
OUT = os.environ.get("MED_SITE_OUT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A, Z = "<!--plan-cta-->", "<!--/plan-cta-->"

# slug: (headline, line that fits the page)
PAGES = {
 "best-apps-for-separated-parents": ("An app works better with a clear plan", "An app can hold your calendar and messages. It can&rsquo;t decide who has the first half of the holidays. Agree on that first, in writing."),
 "who-pays-school-fees-after-separation": ("Put school costs in writing, before the next bill", "Your parenting plan can say who pays for fees, uniforms, devices and camps, and when. A mediator can spot what you&rsquo;ve missed."),
 "parenting-arrangements-for-babies-australia": ("Get your baby&rsquo;s routine down clearly", "Feeds, sleep and short, regular visits need clear wording, and a plan for how things change as your baby grows. A mediator can check yours."),
 "parenting-arrangements-for-teenagers-australia": ("A plan that can keep up with your teenager", "Sport, jobs and friends change the week quickly. A mediator can check that your plan is clear, and flexible where it needs to be."),
 "what-age-can-a-child-choose-which-parent-to-live-with": ("Agreed on what works? Write it down clearly", "If you&rsquo;ve both settled on new arrangements, a clear parenting plan helps avoid mixed messages. A mediator can check the wording before you sign."),
 "mothers-rights": ("Agreeing on the children? Get it in writing", "If you and your co-parent can agree, a clear parenting plan may be all you need. A mediator can check it before you both sign."),
 "fathers-rights-after-separation": ("Agreeing on the children? Get it in writing", "If you and your co-parent can agree, a clear parenting plan sets out your time and your say. A mediator can check it before you both sign."),
 "stepparent-rights": ("Make your blended family&rsquo;s plan clear", "Who picks up, who can speak to the school, and what happens on special days. A mediator can check that your parenting plan covers it."),
 "child-support-guide": ("Child support covers the money. What about the rest?", "A parenting plan covers where your children live, holidays, school and health. A mediator can check yours before you both sign."),
 "child-support-care-percentage-australia": ("Be clear about the nights", "Vague wording about overnight care can lead to arguments. A mediator can check that your parenting plan spells out the schedule."),
 "child-support-mediation": ("Agreed on care as well as money? Write it down", "A parenting plan records where your children live and when they see each of you. A mediator can check yours before you both sign."),
 "christmas-parenting-arrangements-after-separation": ("Don&rsquo;t have the same argument next Christmas", "Set out who has which days, the swap times and what happens when plans change. A mediator can check your plan for gaps."),
 "separating-after-the-holidays": ("Starting the new year with a plan", "When you&rsquo;re both ready, putting the children&rsquo;s arrangements in writing gives everyone some certainty. A mediator can help you get it right."),
 "travelling-overseas-with-children-after-separation": ("Agree on travel before anyone books", "Notice, passports, consent and contact while away all belong in your parenting plan. A mediator can check that yours covers them."),
 "relocation-with-children-after-separation": ("Both agree to the move? Update your plan first", "A move changes travel, school holidays and who pays for flights. A mediator can check that your new plan covers it all."),
 "long-distance-parenting-plan-australia": ("Long-distance plans need more detail", "Flights, handovers, video calls and holiday blocks leave more room for confusion. A mediator can check yours before you both sign."),
 "section-60i-certificate-guide": ("Both willing to agree? You may only need a plan", "If you can reach agreement, a clear parenting plan could save you from going further. A mediator can check it, or help you finish it."),
 "parenting-plans-guide": ("Written your plan? Get it checked before you sign", "An accredited family mediator will tell you what&rsquo;s missing, what&rsquo;s unclear and what often causes arguments. Or we&rsquo;ll rewrite it for you."),
 "parenting-plan-mediation": ("Mostly agreed? You may not need full mediation", "If you&rsquo;ve sorted out most of it, a mediator can check your plan, rewrite it, or help you settle the last few points in one hour."),
 "co-parenting-mediation": ("Already agree on most things?", "You may not need full mediation. A mediator can check your parenting plan, rewrite it, or help you settle the last few points."),
 "child-custody-mediation": ("Already agree on most things?", "You may not need full mediation. A mediator can check your parenting plan, rewrite it, or help you settle the last few points."),
}
for city in ("sydney", "melbourne", "brisbane", "perth", "adelaide", "canberra", "gold-coast"):
    PAGES[f"parenting-mediation-{city}"] = (f"{city.replace('-', ' ').title()} parents: already agree on most things?",
        "You may not need full mediation. Online, a mediator can check your parenting plan, rewrite it, or help you settle the last few points.")

# Pages where one panel goes straight before a fixed piece of the page
FIXED = {
 "our-fee-structure": ('<div class="fee-callout fc-green">', "Already agree on the children? You may not need mediation",
    "If you&rsquo;ve worked out most of it yourselves, a mediator can check your parenting plan, rewrite it, or help you settle the last few points."),
}

CSS = """<style>
.pcta,.pcta *{box-sizing:border-box}
.pcta{background:#1b315e;border-radius:18px;padding:clamp(24px,4vw,38px);margin:38px 0;clear:both;font-family:var(--sans)}
.pcta .pcta-h{color:#fff!important;font-size:clamp(1.35rem,2.6vw,1.75rem)!important;font-weight:700;line-height:1.25!important;margin:0 0 10px!important}
.pcta p{color:#e4eaf6!important;font-size:1.02rem!important;line-height:1.6!important;margin:0 0 18px!important}
.pcta .pcta-t{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:0 0 20px}
.pcta .pcta-t a{background:#fff;border-radius:12px;padding:14px 16px;text-decoration:none!important;color:#1b315e!important;display:block;font-size:.95rem;font-weight:600;line-height:1.35;border:0}
.pcta .pcta-t a:hover{background:#e6eefb}.pcta .pcta-t b{display:block;font-size:1.4rem;line-height:1.3;color:#1b315e}
.pcta .pcta-t a.pcta-best{box-shadow:0 0 0 3px #f5c347}.pcta .pcta-t i{font-style:normal;font-weight:700;font-size:.78rem;display:block;color:#7a4b00}
.pcta .pcta-b{display:flex;gap:12px 20px;flex-wrap:wrap;align-items:center}
.pcta a.pcta-go{background:#c2530f;color:#fff!important;text-decoration:none!important;border:0;border-radius:10px;padding:15px 26px;font-weight:700;font-size:1.02rem;line-height:1.3;text-align:center}
.pcta a.pcta-go:hover{background:#a8470c}.pcta a.pcta-alt{color:#fff!important;text-decoration:underline!important;font-weight:600;padding:10px 0;border:0}
.pcta .pcta-s{font-size:.85rem!important;color:#d3dcee!important;margin:16px 0 0!important}.pcta .pcta-s a{color:#fff!important}
.pcta-mini{display:flex;gap:18px 28px;align-items:center;justify-content:space-between;flex-wrap:wrap}.pcta-mini>div{flex:1 1 300px}.pcta-mini p{margin:0!important}
@media(max-width:640px){.pcta .pcta-t{grid-template-columns:1fr}.pcta .pcta-t a{display:grid;grid-template-columns:1fr auto;align-items:center}.pcta .pcta-t b{order:2}.pcta .pcta-t i{grid-column:1/-1}.pcta a.pcta-go{width:100%}}
</style>"""
JS = """<script>document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('.pcta a');if(a){try{gtag('event','plan_promo_click',{position:a.closest('.pcta').getAttribute('data-pos'),link:a.getAttribute('data-l')||'support'});}catch(x){}}});</script>"""
U = "/parenting-plan-check/"


def big(h, p):
    return f"""{A}{CSS}<aside class="pcta" data-pos="main" aria-label="Parenting plan help"><div class="pcta-h">{h}</div><p>{p}</p>
<div class="pcta-t"><a href="{U}" data-l="check"><b>$295</b>Plan check</a><a href="{U}" data-l="rewrite" class="pcta-best"><i>Recommended</i><b>$495</b>Check and rewrite</a><a href="{U}" data-l="session"><b>$1,250</b>One-hour session together</a></div>
<div class="pcta-b"><a class="pcta-go" href="{U}" data-l="main_button">Get my plan checked &rarr;</a><a class="pcta-alt" href="/parenting-plan-template/#builder" data-l="builder">No plan yet? Build one free</a></div>
<p class="pcta-s">Prices are for both parents and include GST. Not legal advice. If you feel unsafe or pressured, call <a href="tel:1800737732">1800RESPECT (1800 737 732)</a>.</p></aside>{Z}"""


MINI = f"""{A}<aside class="pcta pcta-mini" data-pos="end" aria-label="Parenting plan help"><div><div class="pcta-h">Check your parenting plan before you both sign</div><p>An accredited family mediator can find the gaps, or fix the wording for you. From $295 including GST.</p></div><a class="pcta-go" href="{U}" data-l="end_button">See the options &rarr;</a></aside>{JS}{Z}"""


BOX = re.compile(r'<div class="post-cta reveal">\s*<div class="post-cta-inner">.*?</div>\s*</div>', re.S)


def _strip(d):
    """Remove old panels and put back any box they replaced."""
    def back(m):
        t = re.search(r"<template>(.*?)</template>", m[0], re.S)
        return t[1] if t else ""
    return re.sub(re.escape(A) + ".*?" + re.escape(Z), back, d, flags=re.S)


def _swap(panel, box):
    return panel[:-len(Z)] + f"<template>{box}</template>" + Z


def apply():
    done, problems = 0, []
    for slug, (h, p) in PAGES.items():
        f = os.path.join(OUT, slug, "index.html")
        if not os.path.exists(f): problems.append(slug + ": missing"); continue
        raw = open(f).read()
        d = _strip(raw)
        lo, hi = d.index("<main"), d.index("</main>")
        boxes = [(lo + m.start(), lo + m.end()) for m in BOX.finditer(d[lo:hi])]
        if len(boxes) >= 4:            # guides with a box after most sections: swap two of them
            (a, b), (y, z) = boxes[1], boxes[-1]
            d = d[:a] + _swap(big(h, p), d[a:b]) + d[b:y] + _swap(MINI, d[y:z]) + d[z:]
        else:                          # pages with few or none: add two between sections
            spots = []
            for m in re.finditer(r"<h2[^>]*>(.*?)</h2>", d[lo:hi], re.S):
                i = lo + m.start(); before = d[max(lo, i - 700):i]
                if re.search(r"<(nav|div|aside|section|article|header|figure|details)[^>]*>\s*$", before): continue
                if "post-cta" in before: continue
                spots.append(i)
            if len(spots) < 3: problems.append(f"{slug}: only {len(spots)} places"); continue
            first, last = spots[1], spots[-1]
            d = d[:first] + big(h, p) + d[first:last] + MINI + d[last:]
        if d != raw: open(f, "w").write(d)
        done += 1
    for slug, (anchor, h, p) in FIXED.items():
        f = os.path.join(OUT, slug, "index.html"); raw = open(f).read(); d = _strip(raw)
        if d.count(anchor) < 1: problems.append(slug + ": anchor missing"); continue
        i = d.index(anchor); d = d[:i] + big(h, p)[:-len(Z)] + JS + Z + d[i:]
        if d != raw: open(f, "w").write(d)
        done += 1
    print(f"plan CTAs on {done} pages" + (f"; PROBLEMS: {problems}" if problems else ""))
    assert not problems, problems


if __name__ == "__main__":
    apply()
