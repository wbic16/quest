# Paper 081 — location trail and STOP (leg 43 of the network walk)

Lukas Althoff (2026), "Artificial Intelligence and Knowledge
Production," Working Paper. Queue rank 48 (key m:althoff||2026),
cited by Chapter 55; resolved entire by the ranks 48–50 sweep
(p080/mention-sweep-48-50.md). NETWORK stratum, NON-SAMPLE.

**Outcome: STOP — no public text of the work can be located.
Nothing filed.** The brief's stop condition fired on first-party
evidence: the work stands as work in progress, its text not yet
posted anywhere the searches reached. Rank 48 stays queued,
unmarked. The rank-50 closure (below) stands regardless.

## The location trail (EE 689, 2026-11-25; single-threaded, ≥3 s
between fetches; every fetch held and reused)

1. Web search, exact title + author + "working paper" — no hit
   for the work. Nearest: Althoff & Reichardt, "Task-Specific
   Technical Change and Comparative Advantage" (NBER WP 35353,
   June 2026) — a different work.
2. Web search, exact title + arXiv — no arXiv record for the
   work. (An arXiv paper of a similar theme, Sun,
   arXiv:2604.00468, is another author's.)
3. Web search, author + field — establishes the author: Lukas
   Althoff, Assistant Professor of Economics, Stanford
   (lalthoff@stanford.edu); SciNet lab page names
   anatomyofscience.com as the project site.
4. Author's personal site (lukasalthoff.com), fetched entire —
   home (10,228 B), research, and data pages:
   - research.html, "Work in progress" section, lists the work
     verbatim: "Artificial Intelligence and Knowledge
     Production" — with NO abstract, NO PDF link, NO coverage,
     where every posted working paper on the same page carries
     an abstract and links.
   - The page's separate "Working papers" entry, "AI for
     Scientific Discovery: How Researchers Use Claude" (with
     Hermle, Jones, Heller, Lyttelton, Stein, Wilmers,
     Massenkoff & McCrory, 2026; the Anthropic study), is a
     DIFFERENT work — nine authors, different title — listed
     apart from the work in progress.
   - data.html carries SciNet and the labor-markets data; no
     text of the work.
5. Web search, exact title + SSRN — no SSRN record for the work.
6. Web search, anatomyofscience / SciNet + the title — the
   Anthropic appendix (which uses the SciNet taxonomy) and
   unrelated works; no text.
7. Held record checked (p037/README.md lines 168–180): the
   citation is @unpublished, note "Working Paper", NO URL —
   the SciNet dataset entry beside it carries its URL; the
   working paper's entry carries none.
8. The SciNet repository (github.com/lukasalthoff/scinet, read
   entire): its Documentation section states, of this work:
   "For the research paper WHEN AVAILABLE, and for project
   updates, see the project page." The paper is expressly not
   yet available; the repository holds data, docs, and one
   slides PDF (time_use), no paper text.
9. anatomyofscience.com — a JS app shell ("Loading…"); no paper
   text served to the fetch.
10. Web search, exact title + Zenodo / OSF / Semantic Scholar /
    ResearchGate — no deposit or record for the work.
11. OpenAlex and Semantic Scholar API title searches — both
    rate-limited from this network (budget exhausted / 429);
    inconclusive as indexes, and not needed: the first-party
    evidence at (4) and (8) is decisive without them.
12. Google Scholar profile (linked from the author's site) —
    403 to the fetch; not retried.

Searches: 7 web searches. Fetches: author's home, research,
and data pages; the UC Davis workshop page (the road to his
GitHub-pages PDF links); the SciNet repository page (two
reads); anatomyofscience.com; Scholar (403). No text of the
work was obtained because, on the author's own showing, none
is posted.

## Preliminary bookkeeping — rank 50 closed (stands)

Queue rank 50 (n:elo) closed in place in queue.jsonl, EE 689:
status "non-work" (neither "filed" nor "duplicate"), with the
sweep's evidence in the note field — the rating system's
eponym; no Elo-authored work cited in any held source; its
substance already stands inside Paper 037's filing as
foundation 1.3.362 and concept 1.2.520. Field shape mirrors
the duplicate markings (identified_ee / identified_date /
note). Queue preserved at 624 lines; rank 48 untouched
(queued); research.phext and the builder untouched (hashes
verified at the close).

## What would unblock this leg

The author posting the working paper (his research page's
work-in-progress entry gaining a PDF link, an arXiv/SSRN/NBER
posting, or the SciNet repository's "when available" lifting).
Until then rank 48 cannot be filed: a filing cannot rest on a
citation alone.
