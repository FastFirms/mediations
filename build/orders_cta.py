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
 # --- added 27 Dec 2026
 "how-to-get-a-divorce-in-australia-a-step-by-step-guide": ("Divorce ends the marriage. It doesn&rsquo;t divide what you own", "If you&rsquo;ve agreed on property or the children, start writing it up with our free consent orders template."),
 "how-long-does-a-divorce-take": ("Waiting on the divorce? Use the time", "You don&rsquo;t have to be divorced to sort out property and parenting. Start with our free consent orders template."),
 "divorce-fees-in-australia": ("The divorce fee doesn&rsquo;t cover your property", "Property and parenting are separate from the divorce. If you&rsquo;ve agreed, start with a free consent orders template."),
 "cost-of-divorce-in-australia": ("Agreeing is what keeps the cost down", "Already agreed on most of it? Build a free consent orders template before you pay anyone."),
 "how-much-does-a-family-lawyer-cost-in-australia": ("Spend less time paying a lawyer to ask questions", "Work out what you&rsquo;ve agreed first with our free template. If you want a lawyer to draft it, our fixed prices start at $2,900 including GST."),
 "how-to-separate-from-your-spouse-or-partner-in-australia": ("When you&rsquo;ve agreed, write it down properly", "Our free consent orders template builder covers property, children or both, and shows you what&rsquo;s still to settle."),
 "spousal-maintenance-guide": ("Agreed on support? Record the details", "How much, how often and until when. Our free consent orders template builder covers maintenance along with property and super."),
 "de-facto-relationships-guide": ("De facto couples can use consent orders too", "If you&rsquo;ve agreed on property or the children, build a free template. Check the date you separated, because time limits apply."),
 "de-facto-mediation": ("Already agreed? You may not need mediation", "Build a free consent orders template to record it, then have a lawyer prepare the documents."),
 "how-are-assets-divided-in-a-divorce": ("Agreed on who gets what?", "Enter what you own and owe, and our free consent orders template builder adds up what each of you keeps."),
 "60-40-split-divorce-australia": ("See what your split looks like in dollars", "Our free consent orders template builder adds up what each of you would keep. It won&rsquo;t tell you if it&rsquo;s fair, so get legal advice too."),
 "in-a-divorce-who-gets-what": ("Agreed on who gets what?", "Enter what you own and owe, and our free consent orders template builder adds up what each of you keeps."),
 "understanding-property-settlement-in-divorce-a-guide-to-private-agreements": ("A private agreement may not be enough", "Consent orders make an agreement enforceable. Our free template builder helps you write down what you&rsquo;ve agreed first."),
 "what-is-in-the-property-pool": ("List your property pool in one place", "Homes, savings, super and debts: our free consent orders template builder takes you through each one."),
 "who-is-responsible-for-debts-after-separation": ("Agreed on who pays what? Write it down", "Our free consent orders template builder records each debt and who takes it on. Lenders can still hold you to the loan, so get advice."),
 "tax-on-property-settlement-australia": ("Agreed in principle? Get it into a draft", "A clear draft makes it easier for your lawyer and accountant to spot tax problems early. Build one free."),
 "inheritance-in-property-settlement-australia": ("Agreed on how to treat the inheritance?", "Record it with everything else in our free consent orders template, then get legal advice before you sign."),
 "are-gifts-included-in-property-settlements-in-australia": ("Agreed on the gifts and everything else?", "Put it all in one clear draft with our free consent orders template builder."),
 "what-happens-when-property-values-change-before-your-divorce-settlement-in-australia": ("Agreed on values? Don&rsquo;t leave it too long", "Record the figures and the dates you&rsquo;re working from with our free consent orders template builder."),
 "investment-property-division-in-family-law-disputes": ("Agreed on what happens to each property?", "Our free consent orders template builder covers who keeps it or how it&rsquo;s sold, by when, and what happens if that falls through."),
 "what-do-i-need-to-disclose-in-my-property-settlement-dispute": ("Shared your finances and agreed?", "Put it in writing with our free consent orders template builder. It lists anything you&rsquo;ve missed."),
 "financial-agreements-mediation": ("Not sure you need a financial agreement?", "Many separating couples use consent orders instead. Build a free template, then ask a lawyer which one suits you."),
 "grey-divorce-australia": ("Later-life separation often comes down to super and the home", "Our free consent orders template builder records both, along with savings, debts and any ongoing support."),
 "family-court-process-2026": ("Agreed already? You can skip most of this", "Consent orders are usually made without a hearing. Start with our free template."),
 "online-divorce": ("Agreed on property or the children too?", "An online divorce doesn&rsquo;t cover either. Build a free consent orders template and get it in writing."),
}
for c, n in {"canberra": "Canberra", "adelaide": "Adelaide", "hobart": "Hobart", "penrith": "Penrith", "darwin": "Darwin", "bendigo": "Bendigo", "launceston": "Launceston",
             "ballarat": "Ballarat", "melbourne": "Melbourne"}.items():
    PAGES[f"{c}-family-lawyers"] = (f"Already agreed, and looking for a {n} family lawyer?", "Build your free consent orders template first. Then a family lawyer can prepare the court documents, from $2,900 including GST.")

def panel(h, p):
    return (f'{A}{P.CSS}<aside class="pcta" data-pos="main" aria-label="Consent orders template"><div class="pcta-h">{h}</div><p>{p}</p>'
            f'<div class="pcta-b"><a class="pcta-go" href="{U}" onclick="try{{gtag(\'event\',\'orders_template_click\',{{page:location.pathname}})}}catch(e){{}}">Build my free template &rarr;</a></div>'
            f'<p class="pcta-s">It isn&rsquo;t legally binding until the court makes the orders. Get legal advice before you sign anything.</p></aside>{Z}')

def apply():
    n, bad = 0, []
    for slug, (h, p) in PAGES.items():
        f = os.path.join(OUT, slug, "index.html"); raw = open(f).read()
        d = re.sub(re.escape(A) + ".*?" + re.escape(Z), lambda m: (re.search(r"<template>(.*?)</template>", m[0], re.S) or [0, ""])[1], raw, flags=re.S)
        lo, hi = d.index("<main"), d.index("</main>"); spots = []
        for m in re.finditer(r"<h2[^>]*>.*?</h2>", d[lo:hi], re.S):
            if re.search(r"question|FAQ|related|ready to", re.sub("<[^>]*>", "", m[0]), re.I): continue
            i = lo + m.start(); before = d[max(lo, i - 700):i]
            if re.search(r"<(nav|div|aside|section|article|header|figure|details)[^>]*>\s*$", before) or re.search(r"post-cta|btn btn-primary|</h[1-4]>\s*$", before): continue
            spots.append(i)
        boxes = [(lo + m.start(), lo + m.end()) for m in P.BOX.finditer(d[lo:hi])]
        if len(spots) < 2 and len(boxes) > 2:  # button after every section: take the place of the second one
            y, z = boxes[1]; d = d[:y] + panel(h, p)[:-len(Z)] + f"<template>{d[y:z]}</template>" + Z + d[z:]
        elif spots:
            i = spots[min(1, len(spots) - 1)]; d = d[:i] + panel(h, p) + d[i:]
        else: bad.append(slug); continue
        if d != raw: open(f, "w").write(d)
        n += 1
    print(f"consent orders template CTAs on {n} pages" + (f"; PROBLEMS {bad}" if bad else "")); assert not bad, bad

if __name__ == "__main__": apply()
