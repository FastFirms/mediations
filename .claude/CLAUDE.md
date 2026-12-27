# Mediations Australia: standing rules

## New content must never compete with existing pages (Dan's rule, 28 Dec 2026)

This applies to every new article, Q&A or landing page, including scheduled runs, and comes before any target number of posts.

1. Write down the Google search the page targets. Run `python3 build/check_overlap.py --topic "<search>"`, then again with two other phrasings.
2. **CLASH:** drop the idea, or improve the existing page. **CHECK THESE:** open each page listed and drop the idea if one already answers the search. **CLEAR:** still scan existing titles for the same meaning.
3. A redirect in `vercel.json` means that topic is already covered by the page it points to.
4. The site already has several pages on each of these, so write no more general ones: workplace mediation, workplace disputes, consent orders, property settlement, parenting plans, preparing for mediation, Section 60I certificates, separation under one roof.
5. If fewer topics pass than were asked for, publish fewer, or none.
6. `build/check_authority.py` re-checks new pages and fails on a clash. Remove the clashing page fully. Never edit `check_overlap.py`, its thresholds or a slug to get past it.
7. In the summary, name the closest existing page for each new article and say why they don't compete.

The phone number appears on the contact page only. Calls to action go to `/book-a-consultation/`.
