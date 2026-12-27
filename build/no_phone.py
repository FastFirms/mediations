#!/usr/bin/env python3
"""
build/no_phone.py - the phone number is shown on the contact page only.

Dan's decision, 27 Dec 2026: enquiries come in through the forms, then we call.
Older generators still print "Call (02) 7227 7373"; this pass takes it off the
built pages. gen_meta.py runs it last. Safe to run repeatedly.
Left alone: contact-us/, and the "telephone" field in structured data (not
visible to visitors; it matches the Google Business listings).
"""
import os, re, glob

OUT = os.environ.get("MED_SITE_OUT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NUM = r"\(02\) 7227 7373"
TEL = r'<a\b[^>]*href="tel:(?:tel:)?0272277373"[^>]*>'
MAIL = "contact@mediationsaustralia.com.au"
CONTACT = '<a href="/contact-us/">contact us</a>'

RULES = [(re.compile(a, re.S), b) for a, b in [
    # Footer button: point to the contact page, where the number is
    (r'<a class="btn btn-primary" href="tel:0272277373" style="font-size:\.95rem">Call ' + NUM + '</a>',
     '<a class="btn btn-primary" href="/contact-us/" style="font-size:.95rem">Contact us</a>'),
    # Booking page side panel
    (r'Prefer to talk now\?</h2>(\s*<p[^>]*>)Call us directly and speak with our team about your situation\.</p>\s*' + TEL + 'Call ' + NUM + '</a>',
     r'What happens next</h2>\1Send the form and we&rsquo;ll call you. Your first call is free and takes about 15 minutes.</p>'),
    # Team page, Belbin page
    (r'\s*<div style="margin-top:20px">\s*' + TEL + r'or call ' + NUM + r'</a>\s*</div>', ''),
    (r'\s*' + TEL + r'\s*<span(?:(?!</a>).)*?Or call ' + NUM + r'\s*</a>', ''),
    # "Call" buttons beside a booking button
    (r'\s*<a\b(?=[^>]*href="tel:(?:tel:)?0272277373")(?=[^>]*class="btn)[^>]*>(?:Call )?' + NUM + '</a>', ''),
    # Sentences
    (r'Have a question first\? <a href="tel:0272277373"([^>]*)>' + NUM + '</a>', r'Have a question first? <a href="/contact-us/"\1>Ask us here</a>'),
    (r'Questions\? Call ' + TEL + NUM + '</a>', 'Questions? <a href="/contact-us/">Contact us</a>'),
    (r'(with your payment\?) Call ' + TEL + NUM + '</a>', r'\1 Email <a href="mailto:' + MAIL + '">' + MAIL + '</a>'),
    (r'<br>\s*Phone: ' + TEL + NUM + '</a>', '<br>Phone: see our <a href="/contact-us/">contact page</a>'),
    (r'call us on\s+' + TEL + NUM + '</a>', CONTACT),
    (r'call us on ' + NUM + r' and we will give you an immediate answer', CONTACT + ' and we will let you know'),
    (r'call us on ' + NUM + ' to discuss', 'contact us to discuss'),
    (r'If neither is safe, call us on ' + NUM + r' when you can\.', 'If neither is safe, you can call us when it suits you. The number is on our contact page.'),
    (r'(Please try again,?) or call us on ' + NUM, r'\1 or email ' + MAIL),
    (r'Please call us on ' + NUM, 'Please email ' + MAIL),
    (r', or call ' + NUM + r'\.', '.'),
    (r'Call Mediations Australia on ' + NUM + ' or visit www', 'Visit www'),
    # Search descriptions
    (r'\s*Call ' + NUM + r'\.(?=")', ''),
    # "Call us" without the number
    (r'(Please try again) or call us(?: directly)?\.', r'\1 or email ' + MAIL + '.'),
    (r'Call us to discuss this confidentially\.', '<a href="/book-a-consultation/">Book a free call</a> to discuss this confidentially.'),
    (r'today, or call us to discuss your situation and explore your options', 'today to discuss your situation and explore your options'),
    (r'Unsure if your situation is urgent\? Call us for a quick assessment and we can', 'Unsure if your situation is urgent? Book a free call and we can'),
    (r'all sorted before you call us', 'all sorted before you contact us'),
    (r'(following a separation in Australia): Call us today!', r'\1.'),
    (r', or call us to discuss your situation before committing', ', or <a href="/book-a-consultation/">book a free call</a> to discuss your situation before committing'),
    (r'Call us and we&#x27;ll answer it &#x2014; or send it below', 'Send it to us'),
    (r'</a> or call us to book a free', '</a> to book a free'),
    (r'In this article we cover in all topic\. Call us…', 'This article covers the main points.'),
    (r'international family law matters\. Call us today\.', 'international family law matters.'),
    (r'right for mediation\? Call us — we', 'right for mediation? Ask us — we'),
]]

def rewrite(h):
    for a, b in RULES:
        h = a.sub(b, h)
    return h

def visible(h):
    """Anything still showing the number, ignoring structured data's telephone field."""
    t = re.sub(r'\\?"telephone\\?":\s*\\?"[^"]*"', "", h)
    return re.findall(r".{0,60}(?:7227[\s-]?7373|72277373)", t)

def apply():
    n, left = 0, []
    for f in sorted(glob.glob(os.path.join(OUT, "**", "*.html"), recursive=True)):
        rel = os.path.relpath(f, OUT)
        if rel.startswith(("contact-us" + os.sep, "build" + os.sep)):
            continue
        raw = open(f, encoding="utf-8", newline="").read()
        new = rewrite(raw)
        if new != raw:
            open(f, "w", encoding="utf-8", newline="").write(new); n += 1
        left += [(rel, x) for x in visible(new)]
    print(f"no_phone: {n} pages updated, {len(left)} still showing the number")
    for x in left[:20]:
        print("   ", *x)

if __name__ == "__main__":
    apply()
