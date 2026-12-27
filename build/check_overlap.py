#!/usr/bin/env python3
"""
build/check_overlap.py - stop new posts competing with pages we already have.

Every new post must target a question no existing page answers. This compares a
proposed post with EVERY page on the site (guides, imported posts, services,
city and Q&A pages) and with retired addresses that already redirect.

  Before writing:  python3 build/check_overlap.py --topic "separation under one roof australia"
  Before pushing:  python3 build/check_overlap.py slug-one slug-two
  New, uncommitted: python3 build/check_overlap.py --new   (check_authority.py runs this too)
  Whole site:      python3 build/check_overlap.py --all

Exit code 1 means a clash: pick another topic, or improve the existing page.
Never raise the threshold or edit this file to get a post through.
"""
import sys, os, re, glob, json, html, math

SITE = os.environ.get("MED_SITE_OUT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLASH, CLOSE = 0.66, 0.50

STOP = set("""a an and are as at be before by can could do does doing done for from get getting give go going has have how i if in into is it its
me my no not of on one or our out over should so than that the their them then there these they this to under up us was we what when where which who
whose why will with without would you your vs australia australian australias mediations guide guides complete explained explainer step steps tips
need know everything about rules rule law laws legal 2024 2025 2026 2027 update updated work works way ways best really actually make made
free call living live new full example process your cost-effective first help just mean means happen happens after between during""".split())
# Words that mean the same thing in a search
SAME = {}
for group in ["separation separate separated separating separately split breakup", "divorce divorced divorcing", "ex spouse partner husband wife",
              "child children kid kids childs", "house home property properties", "asset assets", "parent parents parental parenting mum dad mother father mothers fathers mums dads",
              "mediation mediator mediators mediate mediating fdr", "lawyer lawyers solicitor solicitors", "court courts", "pay pays paying paid payment payments",
              "cost costs price prices fee fees", "agreement agreements", "order orders", "super superannuation", "will wills", "estate estates inheritance inherit",
              "roof roofs", "teenager teenagers teen teens", "baby babies infant infants toddler", "surname name names", "employer employers employee employees workplace workplaces",
              "enforce enforcing enforcement breach breaching", "valuation valuations value valuing valued", "travel travelling travels overseas international",
              "debt debts", "change changing changes changed", "settle settlement settlements settling", "defacto", "relocate relocation relocating", "refuse refuses refusing refused"]:
    w = group.split()
    for x in w: SAME[x] = w[0]

def words(text):
    t = html.unescape(re.sub(r"<[^>]+>", " ", text)).lower().replace("’", "'").replace("de facto", "defacto")
    t = re.sub(r"'s\b|'", "", t)
    t = t.replace("under one roof", "roof").replace("under the same roof", "roof")
    t = re.sub(r"(?:in |under )?the same (?:house|home)|(?:still |while )living together", "roof", t)
    return {SAME.get(w, w[:-1] if w.endswith("s") and len(w) > 4 and not w.endswith("ss") else w)
            for w in re.findall(r"[a-z0-9]+", t) if w not in STOP and len(w) > 1}

def load():
    pages = {}
    red = {r["source"].strip("/"): r["destination"] for r in json.load(open(os.path.join(SITE, "vercel.json"), encoding="utf-8"))["redirects"]}
    for f in glob.glob(os.path.join(SITE, "**", "index.html"), recursive=True):
        slug = os.path.relpath(os.path.dirname(f), SITE).replace(os.sep, "/")
        if slug == "." or slug.startswith(("build", "admin", "guides")) or slug in red: continue
        s = open(f, encoding="utf-8").read(); head = s[:s.find("</head>")]
        if re.search(r'name="robots" content="[^"]*noindex', head): continue
        t = re.search(r"<title>(.*?)</title>", head, re.S); h = re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S)
        title = re.sub(r"\|.*", "", t.group(1)) if t else ""; h1 = h.group(1) if h else ""
        pages[slug] = {"label": re.sub(r"\s+", " ", html.unescape(title)).strip(), "keys": [words(slug.split("/")[-1].replace("-", " ")), words(title), words(h1)]}
    for src, dst in red.items():
        if re.fullmatch(r"[a-z0-9/-]+", src or "") and src not in pages:
            pages[src] = {"label": f"retired, now {dst}", "keys": [words(src.split("/")[-1].replace("-", " "))]}
    return pages

def weigher(pages):
    n, df = len(pages), {}
    for p in pages.values():
        for w in set().union(*p["keys"]): df[w] = df.get(w, 0) + 1
    return lambda w: math.log((n + 1) / (df.get(w, 0) + 1)) + 0.3

def score(a, b, wt):
    if not a or not b: return 0
    hit = sum(wt(w) ** 2 for w in a & b)
    return hit / math.sqrt(sum(wt(w) ** 2 for w in a) * sum(wt(w) ** 2 for w in b))

def matches(keys, pages, wt, skip=()):
    out = [(max(score(a, b, wt) for a in keys for b in p["keys"]), s, p["label"]) for s, p in pages.items() if s not in skip]
    return sorted(out, reverse=True)

def new_slugs():
    """Pages built now that are not in the last commit."""
    import subprocess
    r = subprocess.run(["git", "-C", SITE, "ls-tree", "-r", "--name-only", "HEAD"], capture_output=True, text=True)
    if r.returncode: return []
    have = set(r.stdout.split("\n"))
    return sorted(s for s in load() if s + "/index.html" not in have and os.path.exists(os.path.join(SITE, s, "index.html")))

def main(argv):
    pages = load(); wt = weigher(pages)
    if argv[:1] == ["--all"]:
        seen = set()
        for s, p in pages.items():
            if p["label"].startswith("retired"): continue
            for sc, o, l in matches(p["keys"], pages, wt, {s}):
                if sc < CLASH: break
                if l.startswith("retired") or (o, s) in seen: continue
                seen.add((s, o)); print(f"{sc:.2f}  /{s}/  <->  /{o}/")
        return 0
    if argv[:1] == ["--new"]:
        argv = new_slugs()
        if not argv: print("No new pages to check."); return 0
    jobs = [(argv[1], [words(argv[1])], ())] if argv[:1] == ["--topic"] and len(argv) > 1 else []
    if not jobs:
        if not argv: print(__doc__); return 2
        for slug in argv:
            slug = slug.strip("/")
            if slug not in pages: print(f"NOT BUILT OR NOT INDEXABLE: {slug}"); return 2
            jobs.append((slug, pages[slug]["keys"], {slug}))
    bad = 0
    for name, keys, skip in jobs:
        top = [m for m in matches(keys, pages, wt, skip)[:6] if m[0] >= CLOSE]
        clash = bool(top) and top[0][0] >= CLASH
        bad |= clash
        print(f"[{'CLASH' if clash else 'CHECK THESE' if top else 'CLEAR'}] {name}")
        for sc, s, l in top: print(f"    {sc:.2f}  /{s}/  {l}")
    print("\nCLASH: choose another topic, or improve the existing page instead." if bad else "\nNo clash found. Read any pages listed above before writing.")
    return bad

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
