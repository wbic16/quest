# Mention-band identification sweep, ranks 48–50 — MOAT reference-network walk (EE 688, 2026-11-25)

Bookkeeping and identification only: no paper filed, no queue record
marked, research.phext untouched (sha256
a914a26fe92b01038df5471fefcb8fdf5cc3f60e18c94ca1bd9cd2d2b5a7e647
before and after). Queue: 624 lines before and after, byte-identical
— this sweep found no duplicates, so nothing was marked. Method
precedent: p079/identification.md and p079/name-node-sweep.md
(ranks 43–46). Identification rested on held records only — zero
external fetches.

Ranks 48–50 are Chapter 55's mention band (Paper 037, SciNet —
Alamos & Althoff). Chapter 55's coverage is Partial (NETWORK.md):
chapter text + the held SciNet repo docs mined for citations; the
work is a dataset, not a paper, and bib_edges.jsonl carries NO
chapter-55 entries at all (searched entire). The extraction
mechanics are stage34_graph.py's: PAT1/PAT2 author–year patterns
over the chapter texts, a supplementary pass over the six held
SciNet docs for chapter 55 (entries tagged via "scinet-docs" in
mentions.json), and the tier-3 name-mention pass (stage3b_tier3.py)
over chapter texts.

## Rank 48 — m:althoff||2026 — RESOLVES UNFILED (left queued, not marked)

Sources read: queue record (bare name + year only); graph.json node
(sources ["mention"], count 1); mentions.json (chapter 55,
surnames ["Althoff"], year 2026, NO via — i.e. the chapter-text
route, not the SciNet-docs route); stage34_graph.py (the pattern
and exclusion rules); Chapter 55's filed scrolls (p037/texts/,
esp. ch55_11 = scroll 55.1.1); p037/README.md citation block;
p037/distillation.md; queue.jsonl and research.phext searched
entire.

Evidence: the chapter text carries exactly two "Althoff (2026)"
pattern instances (research.phext count: 2), both in scroll
55.1.1's one sentence: "Althoff (2026), 'Artificial Intelligence
and Knowledge Production', working paper; Alamos & Althoff
(2026), 'SciNet: The Anatomy of Science' [dataset]." The second
instance is pair-form and was excluded by the extractor's own
own-work rule (chapter_records.json gives Chapter 55's
first_surname as Alamos, year 2026 — a mention keyed on Alamos
2026 is skipped as the chapter citing itself). The surviving
single-surname mention therefore denotes the first work uniquely:
**Lukas Althoff (2026), "Artificial Intelligence and Knowledge
Production," Working Paper** — named entire in the held record
(README.md line 170 and its BibTeX block, key althoff_ai_knowledge;
ch55_11.txt lines 15–17). The literal string "Althoff et al."
occurs in no held text; it is the graph builder's rendering of the
mention node.

Not in the book: Paper 037 took in the SciNet dataset work only —
its sources read were the repository's six documentation files,
the site's text, and the released data (p037/distillation.md);
the working paper stands in the chapter solely as a suggested
citation in the repository. The title occurs exactly once in all
of research.phext (the 55.1.1 citation sentence) and in no queue
record. Per the sweep's terms it is not marked and not filed; its
filing stands for its own briefed pass.

## Rank 49 — m:stokes||1997 — RESOLVES UNFILED (left queued, not marked; title not in the held record)

Sources read: queue record (bare name + year only); graph.json
node (sources ["mention"], count 1); mentions.json (chapter 55,
surnames ["Stokes"], year 1997, via "scinet-docs"); p037/
TASK_DIMENSIONS.md; Chapter 55's filed scrolls (c518.txt =
concept 1.2.518); bib_edges.jsonl (no chapter-55 entries);
research.phext and queue.jsonl searched entire.

Evidence: the mention was mined from the held SciNet docs:
TASK_DIMENSIONS.md line 35 — "After Stokes (1997).
`pasteur_applies` says whether the task is part of doing
research…" — the authority for the Pasteur dimension set
(pasteur_understanding, pasteur_use, pasteur_quadrant: Bohr /
Edison / Pasteur / neither). The filed concept scroll carries
the same citation: "Pasteur's quadrant (Stokes 1997)"
(c518.txt line 14). "Stokes" occurs exactly once in all of
research.phext. The node resolves to a specific work NOT in the
book: **Stokes (1997), the Pasteur's-quadrant source** — no
Stokes work is filed under any chapter or queue rank.

Recorded plainly, not smoothed over: the held record nowhere
prints the work's title — only author, year, and the framework
it is cited for. Unlike Parcae (rank 45), whose bibliography
entry named the work entire, this identification reaches
author + year + the cited framework and no further; the filing
pass must take the title from the work itself. The literal
string "Stokes et al." occurs in no held text (graph builder's
rendering).

## Rank 50 — n:elo — UNRESOLVABLE as a work-node (left queued)

Sources read: queue record (bare name only, year null);
graph.json node (sources ["name-mention"], count 1); tier3.json
(chapter 55, surnames ["elo"], via "chapter-text"); mentions.json
(NO Elo entry — no author–year mention exists); bib_edges.jsonl
(no chapter-55 entries); the six held SciNet docs and Chapter
55's filed scrolls searched entire (TASK_DIMENSIONS.md §"Elo
ratings for Claude Opus 5", README.md, f362.txt = foundation
1.3.362, c520.txt = concept 1.2.520).

Evidence: "Elo" is not an author in this chapter's record — it
is the rating system's eponym. Chapter 55's texts use it
throughout as the name of a method (SciNet's AI-completion Elo,
concept 1.2.520, built on foundation 1.3.362, "an Elo rating"),
and the SciNet docs describe the ratings' construction (a
Bradley–Terry model over pairwise comparisons) without citing
any Elo-authored work; no "Elo (YYYY)" citation and no "Arpad"
occurs in any held source. The name-node — by NETWORK.md's
tier-3 definition, an oeuvre pointer, not one work — denotes no
work the chapter cites. It is not a duplicate: the duplicate
class requires a filed work the name denotes (as "Ouro" denoted
rank 19's bibliography entry), and here there is no denoted work
at all; the substance the name carries already stands inside
Paper 037's own filing as foundation 1.3.362 and concept
1.2.520. Left queued, unmarked.

## Tally

- Ranks swept: 48, 49, 50 (Chapter 55's whole mention band).
- Duplicates closed: none — queue byte-identical, 624 lines.
- Resolves unfiled: 48 (Althoff 2026, "Artificial Intelligence
  and Knowledge Production," working paper — identified entire)
  and 49 (Stokes 1997, the Pasteur's-quadrant source — title not
  in the held record). Both left queued for their own briefed
  passes.
- Unresolvable: 50 (Elo — an eponym, no denoted work).
- Fetches: 0. research.phext untouched.
- The walk's next full record after this band is rank 51
  (arXiv:2606.06243, Chan, Wu, Yu & Zhang, "Stability of the
  smooth Casselman–Jacquet functor", cited by Chapter 54) —
  outside this sweep's scope, noted for the coordinator.
