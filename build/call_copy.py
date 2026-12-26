#!/usr/bin/env python3
"""
build/call_copy.py - one wording for the free first call, site-wide.

The offer is a FREE 15-MINUTE CALL WITH A MEDIATOR. Older generators and
imported posts still say "free consultation"; this pass rewrites the built
pages. gen_meta.py runs it last. Safe to run repeatedly.
Consultations with lawyers, workplace "consultation" duties and other
providers' free sessions are left alone.
"""
import os, re, glob

OUT = os.environ.get("MED_SITE_OUT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BTN = "Book a Free 15 Min with a Mediator"
CALL = "free 15-minute call"

# Pages where every "book a consultation" is about us but the wording is a duty, not an offer
KEEP = re.compile(r"legal consultation|consultation (?:paper|and process|obligation|clause|protocol)", re.I)
# Other providers' free sessions
OTHERS = re.compile(r"(?:lawyers|firms|solicitors|centres?|clinics?|services)\b[^.<>]{0,40}\b(?:offer|offers|provide|provides)\b[^.<>]{0,40}$", re.I)
OURS = re.compile(r"\b(?:we|our|us|mediations australia)\b", re.I)

FREE = re.compile(
    r"(?P<lead>(?:\b(?:book|schedule)\s+)?)(?P<art>(?:\ba\s+)?)"
    r"\b(?P<free>free|complimentary)\b"
    r"(?P<adj>(?:,?\s+(?:and\s+)?(?:no-obligation|confidential|completely confidential))*)"
    r"(?:,?\s+(?:initial|first|online|family|mediation|parenting|initial online))*"
    r"\s+consultation(?P<pl>s?)\b"
    r"(?P<tail>\s+with?\s+(?:a|an|one of our|our)\s+(?:[\w-]+\s+){0,4}?(?:experts?\s+lawyers|experts?\s+family\s+law\s+\w+|experts?|lawyers?|mediators?)\b)?",
    re.I)
BOOK = re.compile(
    r"\b(?P<verb>book|schedule|booking)\s+(?:a|an)\s+(?P<conf>(?:confidential\s+)?)"
    r"(?:(?:initial|mediation|property settlement mediation)\s+)*consultation\b"
    r"(?!\s+with\s+(?:a|an)\s+(?:[\w-]+\s+){0,4}(?:lawyer|solicitor))"
    r"(?P<tail>\s+with\s+(?:a|an|one of our|our)\s+(?:[\w-]+\s+){0,3}?mediators?\b)?", re.I)

EXACT = [
    ("Free and completely confidential initial consultation.", "Free, completely confidential 15-minute call with a mediator."),
    ("A brief consultation will help us", "A free 15-minute call with a mediator will help us"),
    ("because the initial consultation is free", "because the first 15-minute call is free"),
    ("You know what the initial consultation costs before you commit", "You know what mediation costs before you commit"),
    ("Your initial consultation is free", "Your first 15-minute call with a mediator is free"),
    ("Your first consultation is free", "Your first 15-minute call with a mediator is free"),
    ("the first consultation is free", "the first 15-minute call with a mediator is free"),
    ("honest assessment in the initial consultation", "honest assessment in the free 15-minute call"),
    ("Fixed-fee consultations", "Free 15-minute first call"),
    ("Tell us in your consultation", "Tell us in your free 15-minute call"),
    ("Get clarity in a consultation", "Get clarity in a free 15-minute call"),
    ("Start with a consultation.", "Start with a free 15-minute call."),
    ("honest advice in a consultation", "honest answers in a free 15-minute call"),
    ("guidance in a consultation", "guidance in a free 15-minute call"),
    ("A short consultation will make it clear", "A free 15-minute call will help make it clear"),
    ("a free initial consultation takes 30 minutes", "a free call with a mediator takes 15 minutes"),
    ("Book your consult<", "Book your free call<"),
    ("for a confidential consultation with our family law experts or mediators", "for a free 15-minute call with a mediator"),
    ("with one of our mediators or family lawyers", "with one of our mediators"),
    ("Get expert legal guidance", "Get clear guidance"),
    ("Access expert legal guidance today", "Get clear guidance today"),
    ("wait too long to get legal advice.", "wait too long to get help."),
    ("A pre-mediation consultation can help you clarify", "A free 15-minute call can help you clarify"),
]

def _cap(src, new):
    return new[0].upper() + new[1:] if src[:1].isupper() else new

def _rewrite(txt, short=False, button=False):
    """txt is one text node / attribute value."""
    for a, b in EXACT:
        txt = txt.replace(a, b)
    bare = re.sub(r"\s+", " ", txt).strip(" .!")
    if button and re.fullmatch(r"(?i)(?:book|schedule) (?:a )?(?:free,? )?(?:no-obligation |confidential |initial |parenting |mediation )*consultation(?: (?:now|today))?|free (?:no-obligation |initial )?consultation", bare):
        lead = txt[:len(txt) - len(txt.lstrip())]; end = txt[len(txt.rstrip()):]
        return lead + BTN + end

    def tailed(m, plural=False):
        t = m.group("tail") or ""
        after = m.string[m.end():]
        if re.search(r"mediator", t, re.I):
            return t
        if t:
            return " with a mediator"
        if short or re.match(r"\s+with\b", after):
            return ""
        return " with a mediator"

    def free(m):
        before = m.string[max(0, m.start() - 90):m.start()]
        if KEEP.search(m.group(0)) or (OTHERS.search(before) and not OURS.search(before)):
            return m.group(0)
        adj = m.group("adj") or ""
        titled = re.search(r"Consultation", m.group(0)) is not None
        core = "free" + (adj + " " if adj else " ") + ("15-Minute Call" if titled else "15-minute call") + (m.group("pl") or "")
        if m.group("free")[0].isupper() and not m.group("free").isupper(): core = core[0].upper() + core[1:]
        art = m.group("art")
        t = tailed(m)
        if titled: t = re.sub("mediator", "Mediator", t)
        return m.group("lead") + art + core + t

    def book(m):
        c = "confidential, " if m.group("conf") else ""
        return f"{m.group('verb')} a {c}{CALL}" + tailed(m)

    txt = FREE.sub(free, txt)
    txt = BOOK.sub(book, txt)
    return txt.replace("a confidential, free", "a free, confidential")

TOK = re.compile(r"(<!--.*?-->|<script\b.*?</script>|<style\b.*?</style>|<title>.*?</title>|<[^>]+>)", re.S | re.I)

def rewrite_html(s):
    if "onsultation" not in s and "ONSULTATION" not in s:
        return s
    out, prev = [], ""
    for part in TOK.split(s):
        if part.startswith("<"):
            prev = part
        is_btn = bool(re.match(r"<(?:a|button|span)\b[^>]*(?:\bbtn\b|btn-label|btn-primary|acc-)", prev, re.I)
                      or re.match(r'<a href="/book-a-consultation/">$', prev) and "<li>" in "".join(out[-3:]))
        if "onsultation" not in part and "ONSULTATION" not in part:
            out.append(part); continue
        low = part[:10].lower()
        if low.startswith("<!--") or low.startswith("<style"):
            out.append(part)
        elif low.startswith("<script"):
            part = part.replace('"Free initial consultation"', '"Free 15-minute first call"')
            out.append(_script(part))
        elif low.startswith("<title"):
            out.append(_rewrite(part, short=True))
        elif low.startswith("<meta"):
            out.append(re.sub(r'content="([^"]*)"', lambda m: 'content="' + _rewrite(m.group(1), short=True) + '"', part))
        elif part.startswith("<"):
            out.append(re.sub(r'(aria-label|title|alt)="([^"]*)"', lambda m: f'{m.group(1)}="{_rewrite(m.group(2), button=True)}"', part))
        else:
            out.append(_rewrite(part, button=is_btn))
    s = "".join(out)
    # a linked phrase followed by its own "with ..." would name the mediator twice
    return re.sub(r"( with a mediator)(</a>|</strong>)(\s+with (?:one of our|Mediations Australia|an? ))", r"\2\3", s)

def _script(part):
    """Rewrite inside quoted strings only, so code and URLs are never touched."""
    def q(m):
        body = m.group(2)
        if "/" in body and " " not in body:
            return m.group(0)
        key = part[max(0, m.start() - 22):m.start()]
        return m.group(1) + _rewrite(body, short="description" in key or "headline" in key) + m.group(1)
    return re.sub(r'(["\'])((?:(?!\1)[^\\\n]|\\.)*onsultation(?:(?!\1)[^\\\n]|\\.)*)\1', q, part)

def apply():
    n = 0
    for f in sorted(glob.glob(os.path.join(OUT, "**", "*.html"), recursive=True)):
        if os.sep + "build" + os.sep in f or f.endswith("homepage-concept.html"):
            continue
        raw = open(f, encoding="utf-8", newline="").read()
        new = rewrite_html(raw)
        if new != raw:
            open(f, "w", encoding="utf-8", newline="").write(new); n += 1
    print(f"call_copy: {n} pages updated")

if __name__ == "__main__":
    apply()
