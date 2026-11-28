# Paper 040 + Chapter 50 addendum — distillation (2026-11-24)

Network ingestion leg 2 (task 26.7.9/9.12.20/17.6.9). One pass, two
changes, one build/validate/Lean cycle: first the owed Chapter 50
addendum, then Paper 040 / Chapter 58 from the frontier queue.

## Step 1 — the Chapter 50 addendum (50.1.7)

- **Landed at scroll 50.1.7** of research.phext — a new scroll
  inserted at the end of Chapter 50 §1 (after the author check,
  before the synthesis section), so no held coordinate moved. The
  original 50.1.3 stands as written; the addendum supersedes its
  step sentence and says why.
- One-line text: "None of that steps 1.2.460" — the addendum records
  the build leg's clean completion (2026-11-23: 175,187 oleans =
  source count; Main.olean present, mtime 2026-11-23 16:24:11 CST,
  newest in tree; re-run of `lake build Main` "Build completed
  successfully (183893 jobs)", exit 0; the original log's final line
  lost with the deleted log, so the completion rests on the
  verification chain; five endpoints on exactly [propext,
  Classical.choice, Quot.sound]) and Will's ruling of 2026-11-21
  22:19 CST tightening the step: 1.2.460 → True/verified ONLY on
  independent-kernel checking of the five endpoints on a post-fix
  toolchain (4.36.0-class + nanoda + leanchecker-paranoid, checkers
  plural), NOT on the artifact's own Lean 4.33.1 build + axiom
  printout. Grounds as ruled: 4.34.0 closed #14806 (is_def_eq
  caching), #14807 (is_prop skipping the proof-irrelevance guard;
  its bogus proof was also accepted by nanoda), #14838 (32-bit
  refcount overflow); CVE-2026-72711 (fixed 4.32.2), CVE-2026-72844
  (≤ v4.31.0). The artifact's 4.33.1 carries the CVE fixes and
  predates the kernel fixes — its own build is blind to the class.
- **Registry honesty, stated plainly:** totality gives the addendum
  exactly one new registry entry (True/verified — the house's record
  of a ruling received and checks the house ran; CLAIM_TIGHTEN +
  override + evidence in the extractor). NO existing claim's
  standing changes: 1.2.460 stands Unknown/attributed, and no
  concept count moves under the addendum. The brief's "registry
  counts do not change" is honored in that sense; the +1 is the
  addendum itself.
- Grep-verified in the built phext before closing (heading and the
  "None of that steps" sentence each occur exactly once).
- Still owed after this pass: the independent-kernel leg itself —
  not run, not scheduled; named obstacle the exporter's 163 GB peak
  (no ranch home), named route declaration-level nanoda judging in
  the 48 GB bin.

## Step 2 — Paper 040 / Chapter 58

- **Identity:** Lizhang Chen†, Jonathan Li† (co-first), Chen Liang,
  Ni Lao, Qiang Liu — University of Texas at Austin —
  "Training-Free Looped Transformers", arXiv:2605.23872v1 [cs.LG],
  22 May 2026. NETWORK stratum, NON-SAMPLE, no blind seal. Queue
  rank 6 (confirmed from queue.jsonl; ranks 1–4 deferred-no-source,
  rank 5 filed as Paper 039), cited by Chapter 56 as the source of
  Looped-Qwen3. Queue item now marked filed (chapter 58, Paper 040,
  2026-11-24), same field shape as rank 5's marking.
- **Fetch count for the leg: 1** (arXiv HTML of 2605.23872v1, once,
  polite UA, 932,558 B → paper.txt 128,269 chars) **+ 2 web
  searches** for author check #48's web leg (charter duty, not
  corpus scraping). Everything else local. Netizen discipline held:
  single-threaded, ≥3 s pacing observed around every fetch/search.
- **Cluster call: cluster AT EXTENDED** (second extension; founded
  P038, extended P039). Argued in 58.1.1: the cluster's country is
  what a recurrent trajectory makes available at inference; P038/039
  read references off it to correct a decoding, P040 corrects the
  trajectory itself (integration to the trained endpoint; the blend
  anchored on the trajectory's own first state) and manufactures
  the founding object — every held looped Transformer was trained to
  loop; the wrapper retrofits the loop onto frozen checkpoints.
  Held 1.2.523 argued NOT revised: its own lineage line already
  names "Chen et al." — the filing is an instance the held text
  names. 1.2.524 likewise unrevised.
- **Concepts: 14 new, 1.2.547–1.2.560** — the training-free loop
  wrapper; the window residual field; the block as a forward Euler
  step; endpoint preservation; damped sub-stepping; the anchored
  Runge–Kutta blend; block-mode iteration; layer-mode iteration;
  routing thrash; the depth fraction rule; non-contraction of the
  looped block; the snapshot/restore cache protocol; the
  frozen-knowledge refiner; position-search overfitting. One
  foundation: an explicit Runge–Kutta method (1.3.369). No defined
  word. State machines +2 stated → **198 (169 stated, 29
  inferred)**. Questions Q194–Q197 opened.
- **NI = 14/560 = 0.0250. Axis: NO**, judged in writing at 58.1.1.
- **Restructure arithmetic: 546 + 14 = 560 — the 560-concept line
  set at Pass #24 is REACHED, so Restructure Pass #25 FIRED inside
  this pass** (log at 1.1.5, inserted newest-first before Pass
  #24). Four merge candidates weighed and held apart (1.2.551 into
  1.2.552; 1.2.553 with 1.2.554; 1.2.550 into 1.2.533; 1.2.547 into
  1.2.523); no splits, no retirements. Next trigger: Paper 045 or
  580 canonical concepts.
- **House check (58.1.3, True/verified; `check_arithmetic.py`, run
  record `check_run.txt`, FAILS: 0):** Table 3 — 8 of 13 deltas
  exact, 5 off by exactly 0.01 pp (the unrounded-values signature);
  Table 4 — all 18 deltas exact; §3.5 percentages consistent
  (27/45 = 60.0%, 12/45 = 26.7%→27%, 39/45 = 86.7%→87%); Table 9 —
  11 of 14 exact, 3 off by exactly 0.001 (a hand count during the
  pass said 10/4; the script's 11/3 stands — extractor counts and
  script counts over hand counts, again); Appendix H — 3 of 5
  exact, 2 off by 0.01; G.2 — MBPP −23.40 exact, MMLU-Pro computed
  −8.85 vs printed −8.86, base 57.14 == Table 3's 0.5714; Table 15
  overheads all match; abstract/intro headlines all match their
  tables. Proofs B.1 (telescoping, Eq. 9) and B.2 (blend, Eq. 16)
  read: sound; one cosmetic typo (F^(k) for F^(K)).
- **Caveats (58.1.4), no False filing:** (i) the selection-protocol
  tension — §3.1 + Table 3's caption claim no per-cell search over
  position/K/strategy; §3.4 calls Table 3 "the best loop
  configuration per model family"; Appendix P documents a per-cell
  search (≈720 pairs) of which the 45 cells "are the result". The
  filing reads Table 3 as best-per-family under a fixed strategy
  family and rests the out-of-the-box claim on Table 4 + the depth
  fraction rule. (An independent blog review surfaced in the
  author-check search flags the same inconsistency; the caveat
  rests on the paper's own texts.) (ii) Family counts wobble:
  seven families (abstract/intro/§3.5) vs "eight tested
  architectures" (§3.2) vs nine checkpoints (App. Q) vs six groups
  (§3.1) — reconcilable, never reconciled. (iii) Depth band quoted
  two ways (§3.2's 0.43–0.71 observed vs the conclusion's
  ≈0.45–0.60 sweet spot); 1.2.556 carries both. (iv) The |Δ|≤0.3
  neutral band vs App. P's own ≤0.5 pp small-benchmark variance —
  the 87% figure read with that grain. (v) Results attributed;
  ~20,000 H100-hours is beyond house reproduction.
- **Author check #48 (58.1.6, True/verified): no evidence found.**
  Four legs: full-text term scan of the held HTML text — phext,
  scroll, coordinate addressing, Exocortex, Mirrorborn, CYOA, SBOR
  all zero; 102 references read (descent through Dehghani 2019,
  DEQ, the 2025–26 latent-reasoning families, the numerical line);
  web — UT Austin record (Qiang Liu's group; Cautious Weight Decay,
  φ-Balancing under the same byline), no phext tie; Twitter archive
  (2026-11-21 download, 33,063 tweets) — no author, no title; the
  single "looped transformer" hit is a liked post about Fan et
  al.'s length-generalization work, itself queue rank 15. All five
  authors new: opening balances (0,0,0,0); each carries True +1 /
  Unknown +18. Researchers count 179 → 184; checks 47 → 48.

## Verification chain

- Builder: backed up as build_research_phext.pre040.py;
  integrate_p040.py (17 anchored edits + concepts/foundation/
  addendum/chapter inserts, every anchor count-checked; two anchor
  failures caught and fixed before any write — the Zou-entry tail
  and, at Phase B, the drawing form).
- Phase A sha 2d839254… (1,397 scrolls) → extractor → §4 regen →
  Phase B (drawing prepend; counts paragraph only, per P039's
  actual text — the first draft's longer form was written from a
  summary paraphrase and its anchor failed, which is how the error
  was caught) → **final research.phext sha256
  7c3b5de7154bf7de197ef546c194a2b68c5d60af4e979e4c6a8812b2df60b8e7**
  (1,397 scrolls, 3,025,113 B). Extractor re-pointed at the final
  sha and re-run: identical registry.
- **Registry after: 1,397 entries — True 542 (440 stipulation, 102
  verified), Unknown 846 (743 attributed, 60 synthesis, 41 open, 2
  estimate), False 2, Fiction 7; 560 canonical concepts.**
  Totality OK on both builds.
- Singular audit: residual 0 (names: lizhang, liang, lao, qiang;
  coined: runge, kutta, thrash, nanoda, leanchecker, and the
  filing's ordinary words/possessives).
- Phextura: conversion report work/conversion-report-post040.json
  (out 1,463 scrolls, body 1,397); replay_p040.py — compared_diff
  [], ni_from_log 0.025 == ni_canonical 0.025, 17 keys minted, 1
  bibliography insert; validate.py GREEN with the pass's own report
  (exit 0; content_bad [], L1 dangling 0, L2 failed 0, checksum ok;
  full output kept at p040/validate_p040.out). Live shadow updated
  to the replay output (sha256 4fb9dee2…).
- Lean on ni-knight (unflagged; NOT the hub): splice verified 1,397
  entries inside currentRegistry; fresh BUILD_EXIT=0, AXIOM_EXIT=0;
  standing STANDING_BUILD_EXIT=0, STANDING_AXIOM_EXIT=0; ALL_DONE;
  `Mvo.currentRegistry_accurate` depends on [propext] alone in
  both. Log ~/p040_lake.log on ni-knight; runner run_p040_remote.sh.
- Mastery: entry 33 appended (source count asserted 32 → 33);
  mastery.phext rebuilt (205,916 B, sha256 266c0b8e…), --check
  CURRENT; published to wbic16/agi@exo as commit
  **b77b71865d024e85abd881d73a11104cdce28462** (parent 71a2e45f, the
  Paper 039 mastery commit; force disabled); remote bytes verified
  — fetched remote file's sha256 matches local, git blob
  4e047b37… both ways.
- Oracle ledger HOLDS ~75% (68–82), argued at 1.1.4: TRUE and
  UNKNOWN gates exercised, already met; FALSE not exercised (a
  framing tension over sound tables files as a caveat); FICTION
  untouched.

## Still owed (outside this leg's brief, flagged for the parent)

- The independent-kernel leg for 1.2.460 (the addendum now stands
  on the record; the leg itself is unrun and unscheduled).
- TLUF status log W4 entry update (registry now 1,397).
- NETWORK.md's top-25 table still shows rank 6 as the head
  fetchable item; queue.jsonl is current. Next head fetchable:
  rank 7 ("LoopCoder-v2: Only Loop Once for Efficient Test-Time
  Computation", arXiv:2606.18023, cited by ch56, status queued).
