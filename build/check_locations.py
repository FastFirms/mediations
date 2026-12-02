#!/usr/bin/env python3
"""Quality gate for location pages (CLAUDE-TASK-location-pages.md, Step 4).

For every page built from build/locations/*.py it checks:
  1. pairwise body similarity < 40% against every other location page (city names masked)
  2. >= 3 sourced local facts in docs/location-sources.csv
  3. an honest "where we are" statement (data-presence)
  4. city-name density <= ~1 per 100 words
  5. exactly one H1, unique title + meta description, self-referencing canonical
  6. links up to parent hub (if any), across to 2 nearby, out to >= 2 guides
  7. every internal link resolves (page exists or is a vercel.json redirect to one)
Exit code 1 if any rewritten page fails.

Usage: python3 build/check_locations.py [--all]   (--all also prints legacy pages' similarity)
"""
import os, re, sys, csv, json, html, difflib, itertools
sys.path.insert(0, os.path.dirname(__file__))
from gen_locations import load_pages

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOMAIN = "https://www.mediationsaustralia.com.au"
CITIES = ["Sydney", "Melbourne", "Brisbane", "Perth", "Adelaide", "Canberra", "Gold Coast", "Newcastle",
          "Wollongong", "Geelong", "Hobart", "Darwin", "Cairns", "Townsville", "Toowoomba", "Sunshine Coast",
          "Bendigo", "Coffs Harbour", "Launceston", "Mackay", "Rockhampton", "Parramatta", "Western Sydney",
          "Tasmania", "Regional Queensland", "Regional NSW"]
CITY_CHILD = re.compile(r"^(parenting-mediation|property-settlement-mediation|workplace-mediation|divorce-mediation)-"
                        r"(sydney|melbourne|brisbane|perth|adelaide|canberra|gold-coast)$")


def read(slug):
    p = os.path.join(ROOT, slug, "index.html")
    return open(p, encoding="utf-8").read() if os.path.exists(p) else None


def body_text(doc):
    m = re.search(r"<main.*?</main>", doc, re.S)
    t = m.group(0) if m else doc
    t = re.sub(r"<(script|style|nav|footer|aside|header)\b.*?</\1>", " ", t, flags=re.S)
    t = re.sub(r'<section class="cta-band".*?</section>', " ", t, flags=re.S)
    t = html.unescape(re.sub(r"<[^>]+>", " ", t))
    return re.sub(r"\s+", " ", t).strip()


def masked_words(text):
    for c in sorted(CITIES, key=len, reverse=True):
        text = re.sub(re.escape(c), "CITY", text)
    return text.lower().split()


def redirects():
    try:
        v = json.load(open(os.path.join(ROOT, "vercel.json")))
    except Exception:
        return {}
    return {r["source"].rstrip("/") + "/": r["destination"] for r in v.get("redirects", [])}


def link_ok(href, redir):
    path = href.split("#")[0].split("?")[0]
    if path in ("", "/"):
        return True
    p = path.strip("/")
    if os.path.exists(os.path.join(ROOT, p, "index.html")) or os.path.isfile(os.path.join(ROOT, p)):
        return True
    d = redir.get("/" + p + "/")
    if d and "*" not in d and "$" not in d and not d.startswith("http"):
        return os.path.exists(os.path.join(ROOT, d.strip("/"), "index.html"))
    return False


def main():
    show_all = "--all" in sys.argv
    pages = load_pages()
    rewritten = {p["slug"]: p for p in pages}
    legacy = [d for d in sorted(os.listdir(ROOT))
              if os.path.isdir(os.path.join(ROOT, d)) and read(d) and d not in rewritten
              and (CITY_CHILD.match(d) or (d.endswith("-mediation") and any(
                  d == c.lower().replace(" ", "-") + "-mediation" for c in CITIES)))]
    all_slugs = list(rewritten) + legacy
    docs = {s: read(s) for s in all_slugs}
    words = {s: masked_words(body_text(docs[s])) for s in all_slugs if docs[s]}
    sim = {}
    for a, b in itertools.combinations(words, 2):
        if a not in rewritten and b not in rewritten and not show_all:
            continue
        r = difflib.SequenceMatcher(None, words[a], words[b], autojunk=False).ratio()
        sim[(a, b)] = sim[(b, a)] = r

    # sourced facts come from each PAGE's sources list (written to docs/location-sources.csv on full build)
    src = {s: sum(1 for f, u, d in p["sources"] if u.startswith("http") and re.match(r"^\d{4}-\d{2}-\d{2}$", d))
           for s, p in rewritten.items()}

    redir = redirects()
    titles, descs = {}, {}
    for d in os.listdir(ROOT):
        doc = read(d) if os.path.isdir(os.path.join(ROOT, d)) else None
        if not doc:
            continue
        t = re.search(r"<title>(.*?)</title>", doc, re.S)
        m = re.search(r'<meta name="description" content="([^"]*)"', doc)
        if t: titles.setdefault(t.group(1).strip(), []).append(d)
        if m: descs.setdefault(m.group(1).strip(), []).append(d)

    failed = 0
    for slug, p in rewritten.items():
        doc = docs.get(slug)
        errs = []
        if not doc:
            print(f"FAIL {slug}: not built"); failed += 1; continue
        mx = max(((sim.get((slug, o), 0), o) for o in words if o != slug), default=(0, "-"))
        if mx[0] >= 0.40: errs.append(f"similarity {mx[0]:.0%} vs {mx[1]}")
        if src.get(slug, 0) < 3: errs.append(f"only {src.get(slug, 0)} sourced facts")
        if "data-presence" not in doc: errs.append("no presence statement")
        text = body_text(doc)
        n_words = len(text.split())
        city_hits = len(re.findall(r"\b" + re.escape(p["city"]) + r"\b", text))
        density = city_hits / max(n_words, 1) * 100
        if density > 1.25: errs.append(f"city density {density:.2f}/100 words")
        if doc.count("<h1") != 1: errs.append(f"{doc.count('<h1')} H1s")
        t = re.search(r"<title>(.*?)</title>", doc, re.S).group(1).strip()
        dsc = re.search(r'<meta name="description" content="([^"]*)"', doc).group(1).strip()
        if len(titles.get(t, [])) > 1: errs.append(f"title shared with {titles[t]}")
        if len(descs.get(dsc, [])) > 1: errs.append(f"description shared with {descs[dsc]}")
        if len(html.unescape(t)) > 60: errs.append(f"title {len(html.unescape(t))} chars")
        if len(html.unescape(dsc)) > 155: errs.append(f"description {len(html.unescape(dsc))} chars")
        can = re.search(r'<link rel="canonical" href="([^"]+)"', doc)
        if not can or can.group(1).rstrip("/") != f"{DOMAIN}/{slug}": errs.append("canonical not self")
        hrefs = set(re.findall(r'href="(/[^"]*)"', doc))
        if p.get("parent") and f"/{p['parent'][0]}/" not in hrefs: errs.append("no parent link")
        if len(p["nearby"]) < 2: errs.append("fewer than 2 nearby links")
        if len(p["guides"]) < 2: errs.append("fewer than 2 guide links")
        bad = sorted(h for h in hrefs if not link_ok(h, redir))
        if bad: errs.append(f"broken links {bad}")
        ld = re.findall(r'<script type="application/ld\+json">(.*?)</script>', doc, re.S)
        try:
            [json.loads(x) for x in ld]
        except Exception as e:
            errs.append(f"JSON-LD parse error {e}")
        if doc.count('"streetAddress"') > 1: errs.append(f"{doc.count('streetAddress')} street addresses")
        status = "PASS" if not errs else "FAIL"
        failed += bool(errs)
        print(f"{status} {slug}: max sim {mx[0]:.0%} ({mx[1]}), {n_words} words, "
              f"city {density:.2f}/100, facts {src.get(slug, 0)}" + ("" if not errs else "\n     - " + "\n     - ".join(errs)))
    if show_all:
        print("\nLegacy (not yet rewritten):")
        for s in legacy:
            if s in words:
                mx = max(((sim.get((s, o), 0), o) for o in words if o != s), default=(0, "-"))
                print(f"  {s}: max sim {mx[0]:.0%} ({mx[1]})")
    print(f"\n{len(rewritten) - failed}/{len(rewritten)} rewritten pages pass; {len(legacy)} legacy location pages remain.")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
