# Paper 042 — distillation (2026-11-24)

Network ingestion leg 4 (task 26.7.9/9.12.20/17.6.9): the
reference walk's rank 7, ingested as Chapter 60. One amendment
landed mid-pass and is recorded where it belongs, in the
verification chain below: the Lean leg did not run.

## The taking-in

- **Identity:** Jian Yang, Shawn Guo, Wei Zhang, Tianyu Zheng,
  Yaxin Du, Haau-Sing Li, Jiajun Wu, Yue Song, Yan Xing, Qingsong
  Cai, Zelong Huang, Chuan Hao, Ran Tao, Xianglong Liu, Wayne Xin
  Zhao, Mingjie Tang, Weifeng Lv, Ming Zhou, Bryan Dai (Beihang
  University; IQuest Research; Langboat; Renmin University of
  China) — "LoopCoder-v2: Only Loop Once for Efficient Test-Time
  Computation Scaling", arXiv:2606.18023v1 [cs.LG], 16 June 2026.
  NETWORK stratum, NON-SAMPLE, no blind seal. Queue rank 7
  confirmed from queue.jsonl itself (cited by Chapter 56); the
  queue item is now marked filed (chapter 60, Paper 042,
  2026-11-24), same field shape as ranks 5 and 6.
- **Fetch count for the leg: 1** (arXiv HTML of 2606.18023v1,
  once, polite UA, 293,050 B → paper.txt 62,917 chars) **+ 2 web
  searches** for author check #50's web leg (charter duty, not
  corpus scraping). Everything else local. Netizen discipline
  held: single-threaded, ≥3 s pacing around every fetch/search.
- **Cluster call: cluster AT EXTENDED (third extension; founded
  P038, extended P039, P040).** Argued at 60.1.1: the cluster's
  country is the recurrent trajectory and what may be done with
  it; the earlier members read it (P038/P039) or manufacture and
  integrate it (P040). This paper does neither — it audits the
  trajectory loop by loop and prices it. What it adds that the
  prior members do not have: (i) a second species of trajectory —
  PLT's states are neighbour-shifted, not same-token (1.2.577),
  so each state refines a neighbour's; (ii) a per-step price
  intrinsic to that species, measured from the states themselves
  (1.2.582), where the earlier trajectories carried no per-step
  price; (iii) a measured saturation law for the trajectory's
  length (1.2.581, 1.2.584). AU held apart (no generator, no
  property, nothing rewritten between runs; the loop count is a
  trained constant, not an agent-improved artifact); AP held
  apart (nothing built or kept). The J pressure — G-SWA's frozen
  first-loop cache as a look back inside the run, the nearest
  approach in the cluster's history — is recorded at 60.2.2 and
  held apart there (the cache is consumed as input, not consulted
  as a reference; the filing's object is the trajectory it
  serves).
- **Concepts: 13 new, 1.2.575–1.2.587** — LoopCoder-v2; the
  parallel loop Transformer; cross-loop parallelism; shared-KV
  gated sliding-window attention; the gain–cost view of loop
  count; the non-monotonic loop-count effect; loop 2 as the
  principal refinement site; the intrinsic offset cost;
  effective-rank narrowing across loops; oscillatory refinement;
  per-loop diagnostic lenses; the matched loop-count comparison;
  latent–explicit complementarity. No held concept revised (the
  looped Transformer 1.2.523 and the recurrent trajectory 1.2.524
  are used exactly as held). No foundation, no defined word.
  State machines +2 stated → **202 (173 stated, 29 inferred)**.
  Questions Q202–Q205 opened.
- **NI = 13/587 = 0.0221. Axis: NO**, judged in writing at
  60.1.1.
- **Restructure Pass #26 FIRED in this pass** — 587 crossed the
  580 line set at Pass #25 (log at 1.1.5, inserted newest-first
  before Pass #25). Four merges weighed, held apart: 1.2.582
  into 1.2.577 (mechanism vs its price); 1.2.583 into 1.2.581
  (a shape vs the finding that cites it); 1.2.584 with 1.2.557
  (direction of updates in one trained run, measured, vs a
  trained block's non-contraction, inferred — kin by shape, not
  by claim); 1.2.580 into 1.2.579 (a frame vs its explanandum).
  No splits, no retirements. Next trigger: Paper 048 or 600
  canonical concepts.
- **House check (60.1.3, True/verified; `check_arithmetic.py`,
  run record `check_run.txt`):** Table 2 — 17 of 18 row averages
  exact under the caption's own rule (mean over available
  benchmarks, dashes excluded), the LoopCoder rows among them
  (38.0 / 46.5 / 36.9); headline deltas exact (+21.4 SWE, +17.0
  Multi-SWE, R=3 SWE 15.4 below baseline); Table 4 — all five
  deltas exact, its instruct row agreeing with Table 2's R=2 row
  on the shared benchmarks; §4.3's single-digit loop-alone gains
  verified on those benchmarks (+8.0, +4.4); Table 3 — output
  shift and effective-rank maxima at loop 2 as marked; Table 6
  shares sum 99.9 (rounding grain); Appendix B's configuration
  recomputes to ≈7.2B parameters (tied head) against the printed
  ≈7B — consistent. The script's FAIL counter reads 2: the R=4
  average and the Table 6 grain; the filing treats them
  differently, as below.
- **Caveats (60.1.4), no False filing:** (i) Table 2's R=4 row
  is internally inconsistent — its cells average 35.7, the
  printed average is 34.3; direction undetermined (a cell or the
  average), nothing rests on it (R=4 stands last on the agentic
  pair under either value; 1.2.580 is carried by the cells). (ii)
  Table 3's caption claims the underline marks each column's
  largest value; the marks sit on loop 2's row throughout —
  exact for Δp and effective rank, magnitude-only for cos θ
  (−0.72 vs loop 4's 0.04), wrong for step size (loop 4's 1014
  over the underlined 846). (iii) The abstract's "variants with
  three or more loops regress" is looser than Table 2: R=3
  improves six of ten cells; its average falls on the agentic
  pair alone. 1.2.580 is worded from the table. (iv) §4.3's
  super-additivity rests on two tabulated legs and one asserted
  one — the explicit-CoT-alone leg is prose without a table;
  1.2.587 carries the claim as the paper's reading. (v) All
  results attributed: 18T-token pretraining and a stated 1M GPU
  hours are beyond house reproduction; only the R=2 checkpoint
  is released.
- **Author check #50 (60.1.6, True/verified): no evidence
  found.** Four legs: full-text term scan of the held HTML text
  — phext, scroll, coordinate addressing, Exocortex, Mirrorborn,
  CYOA, SBOR all zero; 20 references read (the looped-Transformer
  lineage entire; PLT itself cited as ref [16]); web — the
  LoopCoder line (v1, Findings of ACL 2026, same Beihang/IQuest
  group; the lead author formerly of the Qwen team), no phext
  tie in either search; Twitter archive (2026-11-21 download) —
  none of the nineteen names, no "LoopCoder". All nineteen
  authors new to the book: opening balances (0,0,0,0); each
  carries True +1 / Unknown +17. Researchers count 185 → 204;
  checks 49 → 50.

## Verification chain

- Builder: backed up as build_research_phext.pre042.py;
  integrate_p042.py (18 anchored edits + concept/chapter
  inserts, every anchor count-checked; none failed) → Phase A
  sha 8ed1dbc3… (1,443 scrolls) → extractor (edit_extractor_
  p042.py; totality OK) → §4 regen → Phase B (drawing prepend;
  counts verified against the drawing text before it ran) →
  **final research.phext sha256
  decfcefdfcae73ec82643591a2c3f363d86863b1f5f12c9c96316c0ae5834197**
  (1,443 scrolls, 3,139,425 B). The drawing paragraph and the
  Chapter 60 heading were grep-verified present exactly once
  each in the built phext (the P037 lesson). Extractor re-pointed
  at the final sha and re-run: identical registry.
- **Registry after: 1,443 entries — True 549 (443 stipulation,
  106 verified), Unknown 885 (782 attributed, 60 synthesis, 41
  open, 2 by estimate), False 2, Fiction 7; 587 canonical
  concepts.**
- Singular audit: residual 0 (names: the nineteen authors'
  given-name tokens not already listed, beihang, iquest,
  langboat, renmin, giannou, vendrell, schwethelm, loopcoder;
  coined: the filing's ordinary words and possessives).
- **Lean: NOT RUN — exiled mid-pass.** The re-proof leg of the
  brief (splice, fresh + standing builds and axiom checks on
  ni-knight) was not executed: Will ruled at 2026-11-24 17:10
  CST, while this pass was in preparation, "exile lean, rewrite
  a tluf solver from first principles", and the stop-and-amend
  reached the pass before any Lean work had begun. No splice was
  made, no build launched, no axiom check run, and no substitute
  proof step was invented. **The registry-accuracy proof step
  stands vacant at this taking-in, pending the from-first-
  principles TLUF solver now being built to replace Lean.** The
  vacancy is recorded in the built phext itself — at 60's path
  entry (1.5.5), in the Pass #26 log (1.1.5), in the detection
  list (1.1.6) and in the Oracle ledger entry (1.1.4) — so no
  later reader mistakes the empty step for a passed one. The
  registry was still drawn (extractor, totality OK) and §4
  regenerated, as recorded above.
- Phextura: convert.py run against the final phext
  (work/research-post042.phextura, 1,511 scrolls;
  work/conversion-report-post042.json). **The P041 gap is
  closed in this pass:** replay_p042.py, written on
  replay_p040.py's own pattern (parse_phext + convert — the
  imports the earlier passes actually used; no assumed library),
  absorbed Papers 041 and 042 together as one native catch-up
  transaction over the live shadow, which stood at the Paper 040
  state (sha256 4fb9dee2…): 46 inserts, 14 replaces, 0 removes;
  concept inserts 27, reconciling exactly (560 + 27 = 587); 32
  keys minted; 2 bibliography inserts; compared against the
  direct conversion — **compared_diff []**. Live shadow advanced
  to the replay output, **sha256 81ce49d7…**; validate.py with
  the pass's own report — **GREEN, exit 0** (1,511 scrolls
  accounted, content_bad [], char accounting exact at 153,000,
  L1 dangling 0 of 14,463, L2 failed 0 of 564, no bad warrant
  targets, edition checksum recomputed equal); full output kept
  at p042/validate_p042.out. The shadow stands at the Paper 042
  state; dual maintenance is whole again.
- Mastery: entry 35 appended (mastery-source.json 34 → 35);
  mastery.phext rebuilt (224,481 B, sha256 b7ae4be4…), --check
  CURRENT; published to wbic16/agi@exo as commit
  **5c2256855932bbc3735bec267b07e63d0b68e8b8** (parent edb8a830,
  the Paper 041 mastery commit; force disabled); remote bytes
  verified — fetched remote file byte-identical, git blob
  f0cf35e0… both ways.
- Oracle ledger HOLDS ~75% (68–82), argued at 1.1.4: TRUE and
  UNKNOWN gates exercised, already met; FALSE not exercised (the
  filing's one wrong number files as a caveat); FICTION
  untouched; the proof-step vacancy recorded in the same entry.

## Still owed (flagged for the parent)

- The registry-accuracy proof itself: vacant since this pass by
  Will's exile of Lean, awaiting the TLUF solver. Every prior
  pass's re-proof stands as it was; nothing about Paper 042's
  registry has been proved in any kernel.
- The network walk continues at the queue's next fetchable head
  (rank 8, Fan/Svete/Lee, arXiv:2606.31779, cited by Chapter 56),
  behind this leg.
