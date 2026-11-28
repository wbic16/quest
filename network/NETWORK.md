# NETWORK.md — the MOAT corpus citation graph and ranked frontier queue

Built EE 547 (2026-11-24), under Will's direction of 2026-11-24 15:31 CST:
"from the current corpus, begin searching by references" — "ingest the entire
network from here" — "be a good netizen." Task 26.7.9/9.12.20/17.6.9, leg 1.

## Method

The seed is the tracker corpus itself: research.phext, 55 works in chapters
2–56 (Papers 001–038, Studies S001–S016, Fringe F001), 1,352 registry entries,
536 canonical concepts. Edges were extracted from local holdings only — **zero
external fetches** were needed to build the graph (the one fetch of this leg is
the Paper 039 full text, counted in the p039 distillation).

Three edge tiers, in descending strength:

1. **Bibliography** — the held full texts' reference lists, parsed entry by
   entry (authors, title, year, arXiv ID where printed): 453 entries parsed
   from 7 chapters' texts, forming 403 nodes.
2. **Author–year mentions** — "(Surname, YYYY)" / "Surname (YYYY)" citations
   named in chapter texts and in the source index's per-paper entries: 54
   mentions, plus 15 bare arXiv-ID mentions.
3. **Name mentions** — surname and surname-pair citations without years
   ("the Casselman–Jacquet functor", "Quastel and Remenik", "Sasamoto
   (2005)"-style lists), extracted under citation-context patterns and
   stoplists: 177 chapter–name pairs. A name mention attaches to a
   bibliography node only when its surname set matches that node's author
   set **uniquely** across the whole graph; otherwise it forms a *name-node*
   (an oeuvre pointer, not one work).

Nodes dedupe on arXiv ID where known, else on (first-author surname, year,
normalized title). A node's citation count is its number of **distinct citing
chapters**. The queue ranks by count descending, then by newest citing
chapter descending, then year descending (final tie-break: node key, for
determinism). Works that are themselves corpus chapters would be nodes but
not queue items; **none were found** — the corpus's works are November-2026
preprints, nothing held cites one by name, and the tracker cites its own
works by coordinate rather than by name. In-corpus nodes: 0.

## Coverage

| Chapters | Coverage |
|---|---|
| 42, 45, 51, 54 | **Full** — bibliography extracted and parsed (35/35, 23/23, 316/304, 20/20 entries) |
| 43, 44, 56 | **Partial** — bibliography extracted, most entries parsed (24/18, 17/16, 44/38) |
| 55 | **Partial** — chapter text + the held SciNet repo docs mined for citations (the work is a dataset, not a paper) |
| 50 | **Mentions only** — the Alpöge remark has no conventional bibliography; its references are its own 14-part Lean formalization |
| all other 47 chapters | **Mentions only** — full texts not held locally; edges from chapter texts + source-index entries (tiers 2–3) |

The bibliography chapters are 42 (Paper 025, Chabauty–Kim), 43 (Paper 026,
hard coverage), 44 (Paper 027, cones), 45 (Paper 028, quadratic convexity),
51 (Paper 033, the Masullo draft), 54 (Paper 036, Casselman), 56 (Paper 038,
LoopCD).

## The graph's shape

623 frontier nodes, 627 chapter-edges. The distribution is a spike and a
fan: **4 nodes are cited by 2 chapters; 619 by exactly 1.** This corpus does
not stand on a shared literature — it is 55 works in some twenty fields
whose bibliographies barely touch. What structure there is:

- **The head is a bridge in representation theory.** The only two-chapter
  works are Jacquet & Langlands' *Automorphic forms on GL(2)* (1970) and
  Barry Simon's *Distributions and their Hermite expansions* (1971), both
  resting under the Masullo draft (ch51) and one modern chapter each
  (Casselman, ch54; Airy₁, ch53) — plus two name-nodes, Harish-Chandra
  (ch42, ch54) and Sutherland (ch50, ch51). The corpus's deepest chapters
  rest on mid-20th-century books and papers, not preprints.
- **Chapter 51 dominates the frontier by mass**: the Masullo draft's
  bibliography alone contributes 267 nodes — a classical analysis and
  number-theory apparatus (Bombieri, Bohr, Bourbaki, Jacquet–Langlands)
  that no other chapter touches.
- **The newest chapters fan out, they do not converge.** Chapter 56's
  bibliography (42 nodes) is a 2023–2026 latent-reasoning literature —
  looped Transformers, contrastive decoding — cited by nothing else yet.
  Chapter 42's Iwasawa-theory bibliography (47 nodes) is similarly sealed.
- **Adjacent bibliographies that share no work**: the two mean-curvature
  chapters (44, 45) cite disjoint reference lists despite sharing a field;
  their only bridges are name-level (Huisken, Andrews–Baker within ch45's
  own list). The graph's clusters are the chapters themselves.
- Chapter 48 (the SQL study) contributes a self-contained fan of six
  arXiv-ID-only nodes (text-to-SQL benchmark works named by ID in the
  chapter text).

Where the frontier points: **backwards** — into the classical literature
the mathematics chapters rest on (books of 1965–2004, journal papers of
1915–1995) — and **sideways** into the 2026 latent-reasoning preprint
stream. It barely points at the corpus itself.

## The queue — top 25

| # | Count | Cited by | Work |
|---|---|---|---|
| 1 | 2 | 51, 54 | H. Jacquet & R. Langlands (1970), *Automorphic forms on GL(2)* — **deferred-no-source** (1970 Springer book; no arXiv, no politely fetchable full text) |
| 2 | 2 | 42, 54 | Harish-Chandra (name-node, no single work) — **deferred-no-source** |
| 3 | 2 | 51, 53 | B. Simon (1971), *Distributions and their Hermite expansions* — **deferred-no-source** (1971 journal paper, paywalled, no arXiv) |
| 4 | 2 | 50, 51 | Sutherland (name-node) — **deferred-no-source** |
| 5 | 1 | 56 | Tang, Gao, Zhao, Ma, Jin, Yang & Zou (2026), *Thinking by subtraction: confidence-driven contrastive decoding for LLM reasoning*, arXiv:2602.18232 — **taken as Paper 039** |
| 6 | 1 | 56 | Chen, Li, Liang, Lao & Liu (2026), *Training-free looped transformers*, arXiv:2605.23872 |
| 7 | 1 | 56 | Yang et al. (2026), *LoopCoder-v2: only loop once for efficient test-time computation scaling*, arXiv:2606.18023 |
| 8 | 1 | 56 | Fan, Svete & Lee (2026), *Bridging the gap between latent and explicit reasoning with looped transformers*, arXiv:2606.31779 |
| 9 | 1 | 56 | Du, Dong & Ning (2026), *Latent thinking optimization* (ICLR 2026 proceedings) |
| 10 | 1 | 56 | Kang et al. (2026), *Ladir: latent diffusion enhances LLMs for text reasoning* |
| 11 | 1 | 56 | W. Liu, Min & Cheng (2026), *Latent thoughts tuning* |
| 12 | 1 | 56 | Williams, Russakovsky & Tureci (2026), *Prioritize the process, not just the outcome* |
| 13 | 1 | 56 | (Geiping et al.) (2025), arXiv:2502.05171 — *Scaling test-time compute with latent reasoning* (Huginn) |
| 14 | 1 | 56 | Chen et al. (2025), *Reasoning beyond language: a survey on latent chain-of-thought reasoning*, arXiv:2505.16782 |
| 15 | 1 | 56 | Fan, Du, Ramchandran & Lee (2025), *Looped Transformers for length generalization* |
| 16 | 1 | 56 | OpenCompass (2025), *AIME 2025* (benchmark artifact) |
| 17 | 1 | 56 | Qwen Team (2025), *Qwen3 technical report* |
| 18 | 1 | 56 | Zhou et al. (2025), *ALW: adaptive layer-wise contrastive decoding* |
| 19 | 1 | 56 | Zhu et al. (2025), *Scaling latent reasoning via looped language models* (Ouro) |
| 20 | 1 | 56 | Chuang et al. (2024), *DoLa: decoding by contrasting layers improves factuality* |
| 21 | 1 | 56 | He et al. (2024), *OlympiadBench* (benchmark artifact) |
| 22 | 1 | 56 | HuggingFaceH4 (2024), *AIME 2024* (benchmark artifact) |
| 23 | 1 | 56 | Karras et al. (2024), *Guiding a diffusion model with a bad version of itself* |
| 24 | 1 | 56 | Yang, Lee, Nowak & Papailiopoulos (2024), *Looped Transformers are better at learning learning algorithms* |
| 25 | 1 | 56 | Shi et al. (2023), *Trusting your evidence: hallucinate less with context-aware decoding*, arXiv:2305.14739 |

Full queue: `queue.jsonl` (623 lines, ranked). Full graph: `graph.json`.
Extraction code: `stage1_chapters.py`, `stage2_bib.py`, `stage34_graph.py`,
`stage3b_tier3.py` in this directory; raw parses in `bib_edges.jsonl`,
`mentions.json`, `tier3.json`, `chapter_records.json`.

## Honesty notes

- Counts are *extraction* counts: a work cited by a chapter whose text is
  not held and whose prose names it without a year or a citation-context
  pattern is missed. The frontier is a lower bound on the corpus's true
  reference network, strongest at the bibliography chapters.
- Name-nodes (164 nodes carry at least one name-mention edge) are oeuvre
  pointers; they rank by the same count rule but are not ingestible until
  resolved to a specific work.
- Two bibliography entries in ch44 (Bernstein 2024/2025) carry a
  title-in-authors parse defect, recorded in `bib_edges.jsonl` raw text;
  they key as distinct nodes and do not affect the head.
