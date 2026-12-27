#!/usr/bin/env python3
"""Consent orders template builder panels on related pages. Runs last in gen_meta.py. Safe to re-run.
NOT on breach, enforcement, family violence or urgent pages, or on pages that carry the invitation panel."""
import os, re
import plan_cta as P
OUT, U = P.OUT, "/consent-orders-template/"
A, Z = "<!--orders-cta-->", "<!--/orders-cta-->"
PAGES = {
 "consent-orders-explained": ("Agreed already? Build your consent orders template", "Answer guided questions about property, children or both, and download a clear draft of what you&rsquo;ve agreed."),
 "consent-orders": ("Start with a free consent orders template", "Put what you&rsquo;ve agreed into a clear draft before you pay anyone to prepare documents."),
 "consent-orders-2026-update": ("Ready to put your agreement in writing?", "Our free consent orders template builder asks the right questions and lists anything you still need to settle."),
 "how-long-do-consent-orders-take": ("Save time: get your agreement clear first", "Missing details slow things down. Our free consent orders template builder shows you what still needs an answer."),
 "bfa-or-consent-orders": ("Leaning towards consent orders?", "Build a free consent orders template and see whether you&rsquo;ve agreed on everything the orders would need to cover."),
 "binding-financial-agreements-guide": ("Would consent orders suit you better?", "Build a free consent orders template to record what you&rsquo;ve agreed, then ask a lawyer which option fits."),
 "property-settlement-after-separation": ("Agreed on the property? Write it down clearly", "List the home, savings, super and debts, say who gets what, and download your free consent orders template."),
 "superannuation-and-divorce": ("Splitting super? Put the details in one place", "Our free consent orders template builder records each fund, the balance and the amount to be split."),
 "what-am-i-entitled-to-in-a-separation-in-australia": ("Once you&rsquo;ve agreed, put it in writing", "Our free consent orders template builder adds up who gets what and lists anything still to settle."),
 "divorce-property-settlement-examples-in-australia": ("Turn your own settlement into a clear draft", "Enter what you own and owe, say who gets what, and download a free consent orders template."),
 "divorce-without-a-lawyer": ("A divorce doesn&rsquo;t settle your property", "Property and parenting need their own agreement. Start with our free consent orders template builder."),
}

def panel(h, p):
    return (f'{A}{P.CSS}<aside class="pcta" data-pos="main" aria-label="Consent orders template"><div class="pcta-h">{h}</div><p>{p}</p>'
            f'<div class="pcta-b"><a class="pcta-go" href="{U}" onclick="try{{gtag(\'event\',\'orders_template_click\',{{page:location.pathname}})}}catch(e){{}}">Build my free template &rarr;</a></div>'
            f'<p class="pcta-s">It isn&rsquo;t legally binding until the court makes the orders. Get legal advice before you sign anything.</p></aside>{Z}')

def apply():
    n, bad = 0, []
    for slug, (h, p) in PAGES.items():
        f = os.path.join(OUT, slug, "index.html"); raw = open(f).read()
        d = re.sub(re.escape(A) + ".*?" + re.escape(Z), "", raw, flags=re.S)
        lo, hi = d.index("<main"), d.index("</main>"); spots = []
        for m in re.finditer(r"<h2[^>]*>.*?</h2>", d[lo:hi], re.S):
            i = lo + m.start(); before = d[max(lo, i - 700):i]
            if re.search(r"<(nav|div|aside|section|article|header|figure|details)[^>]*>\s*$", before) or re.search(r"post-cta|btn btn-primary", before): continue
            spots.append(i)
        if len(spots) < 2: bad.append(slug); continue
        i = spots[1]; d = d[:i] + panel(h, p) + d[i:]
        if d != raw: open(f, "w").write(d)
        n += 1
    print(f"consent orders template CTAs on {n} pages" + (f"; PROBLEMS {bad}" if bad else "")); assert not bad, bad

if __name__ == "__main__": apply()
