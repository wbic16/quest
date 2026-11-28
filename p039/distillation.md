# Paper 039 distillation — Thinking by Subtraction (Tang et al.)

Filed 2026-11-24 (EE ~546–550), Chapter 57, task
26.7.9/9.12.20/17.6.9 (reference-network ingestion, leg 1).
Stratum: NETWORK — the first taking-in by reference traversal.
Non-sample, no blind seal.

## Part A — the graph and queue (deliverables in ~/workspace/thirst-quest/network/)

- NETWORK.md (method, coverage table, top 25, graph shape, EE 547).
- Graph: 623 frontier nodes, 627 chapter-edges; 4 nodes cited by 2
  chapters, 619 by exactly 1; in-corpus nodes 0. Three edge tiers
  (bibliography / author–year mentions / name mentions), dedupe on
  arXiv ID else (first surname, year, normalized title).
- Coverage: full bibliography ch42, 45, 51, 54; partial ch43, 44, 56;
  ch55 partial via chapter text + held repo docs; ch50 mentions-only;
  all other 47 chapters mentions-only (full texts not held).
- Queue head resolution: ranks 1–4 deferred-no-source (Jacquet &
  Langlands 1970 book; Harish-Chandra name-node; B. Simon 1971
  paywalled journal paper; Sutherland name-node). Rank 5 = first
  fetchable item → Paper 039. Rank 5 now status=filed, chapter 57.
- Fetch count for the whole leg: 1 (arXiv HTML of 2602.18232v1),
  plus 2 web searches for author check #47's web leg (charter duty,
  not corpus scraping). Single-threaded throughout.

## The paper

Tang, Gao (co-first), Zhao, Ma, Jin, Yang, Zou — Peking University,
Zhao at Edinburgh. arXiv:2602.18232v1 [cs.CL], 20 Feb 2026.
CCD: token confidence C_i = −(1/k)Σ log P_i(j) over the top-k;
sliding window; LC-tokens below the window's q_cd quantile get a
contrastive correction (1+α)ℓ_main − αℓ_cd, where the reference is
read from a dual KV cache whose high-confidence (anchor) tokens are
replaced by placeholders — a deliberately confused reference.
Theory (§2.4): anchors carry large attention/Jacobian weight;
masking them can only raise the reference's conditional entropy
(data-processing), flattening it so subtraction sharpens.

## The filing

- Cluster call: EXTENDS AT (founded at P038). Differences filed as
  concepts, not a new country: reference made (context damaged) vs
  found (trajectory state); contrast gated by confidence vs applied
  at every step. Held concept 1.2.525 (contrastive decoding) argued
  NOT revised — a new instance of its form, its assertions intact.
- Concepts 1.2.537–1.2.546 (10): CCD; token-level confidence;
  localized uncertainty; the low-confidence token; the semantic
  anchor; the deliberately confused reference; confidence-gated
  intervention; the dual KV cache; anchor masking raises the
  reference's entropy; trace-level confidence separation.
- Foundation 1.3.368 (the quantile threshold). No defined word.
- Machines +2 stated (196 held: 167 stated, 29 inferred): the CCD
  decoding loop (gap: the gate is relative — a uniformly confident
  trace still yields a lowest tail); the dual-cache maintenance
  (gap: substitutions are permanent, the reference's confusion
  compounds unmeasured).
- Questions Q190–Q193 (gate-signal agreement with LoopCD's margin;
  the untested main-branch anchor control; off-mathematics transfer;
  post-CCD confidence vs DeepConf filtering).
- NI 10/546 = 0.0183. Axis: NO, argued in writing (extension on held
  ground; 1.2.525 confirmed, not re-read). No restructure pass
  (546 < 560; Paper 039 < 042). Next trigger: Paper 042 or 560.

## House check (57.1.3, True/verified)

Recomputed from the printed tables (check_arithmetic.py, kept in
this directory): Table 1 all twelve CCD−Base gains positive, +1.66
to +5.00; CCD vs MTI 8 wins / 1 tie / 3 losses; Table 2's printed
deltas exact (+2.92, +2.49); Table 3 eleven of twelve cells strictly
above Base, none below; §3.4 means consistent as differences
(separation widens 0.64). Two caveats at 57.1.4, neither a False
filing: §3.2.1's "approximately 3–5%" against a true family range
of 1.66–5.00 (the 14B row runs 1.66–2.16 on three benchmarks);
§3.3's "all configurations consistently outperform" against the
(2,5)@8B exact tie at 67.91.

## Author check #47 (57.1.6, True/verified): no evidence found

Four legs: full text searched (no phext/scroll/coordinate
addressing/Exocortex/Mirrorborn/CYOA/SBOR in the work — the only
"scroll" hits are arXiv page CSS); references read (descent via Li
et al. 2023, DoLa, DeepConf, MTI — all cited); web (no tie; PKU /
Edinburgh ML record, Tang's VisFlow paper); Will's Twitter archive
2026-11-21 (33,063 tweets; no author, no title). All seven authors
new to the book; opening balances (0,0,0,0) drawn before increments;
each carries True +1 / False +0 / Unknown +14 / Fiction +0.

## Registry and verification results

- Registry after (extractor is the authority): 1,372 entries —
  True 537 (438 stipulation, 99 verified), Unknown 826 (723
  attributed, 60 synthesis, 41 open, 2 estimate), False 2,
  Fiction 7; 546 canonical concepts.
- research.phext sha256 (final):
  94e64fe7319f8781d9a2d43125f7e02bb60f241148d974ca23c44cbb3c9f73d6
  (1,372 scrolls, 2,967,239 B). Phase A sha e99134ca… (post-
  integration, pre-drawing).
- Drawing paragraph + Chapter 57 grepped in the built phext before
  closing — present (P037 lesson applied).
- Singular audit: residual 0 — the filing's vocabulary declared
  (singular-names.txt: the seven authors; singular-coined.txt: ccd,
  quantile(s), lc, visflow, mti, deepconf, brumo, hmmt and the
  filing's ordinary words and possessives).
- Phextura: conversion of the final corpus (report
  work/conversion-report-post039.json); replay exact — compared_diff
  [], 1,437 = 1,437 scrolls, and the log's NI agreed with the
  canonical 0.0183 this pass; validate.py GREEN (char_accounting_ok
  true, content accounted 1,372, L1 dangling 0, L2 failed 0, warrant
  targets clean, checksum ok) with --report passed explicitly first
  time (P038 lesson). Live shadow updated to the replay output
  (sha256 0d989dda…). xxhash was again missing on the replaced VM
  and was pip-installed before conversion could run.
- Lean re-proof on ni-knight (48 GB bin, NOT the hub): splice
  verified 1,372 entries inside currentRegistry; fresh project
  BUILD_EXIT=0, AXIOM_EXIT=0; standing copy STANDING_BUILD_EXIT=0,
  STANDING_AXIOM_EXIT=0; ALL_DONE; Mvo.currentRegistry_accurate
  depends on [propext] alone in both. `lake build` unflagged
  throughout. Log: ~/p039_lake.log on ni-knight; runner:
  run_p039_remote.sh.
- Mastery: entry 32 appended; mastery.phext rebuilt, --check
  CURRENT (sha256
  74374fd7085b7f74b3097893473b773fce864fefa95bd18f07e3d853824bf489,
  199,216 B); published to wbic16/agi@exo as commit
  71a2e45f86ee0dee3dd2dc47174f7e96abc7b66e (parent 23637cdb, the
  Paper 038 mastery commit; force disabled); remote bytes verified
  — git blob SHA 1408b3a880c0095ae888e26f037c71b3da8004cb matches
  local, fetched remote file's sha256 matches local.
- Oracle ledger HOLDS ~75% (68–82), argued at 1.1.4: TRUE gate
  exercised by the arithmetic check, already met; UNKNOWN exercised
  on the cluster's own ground, already met; FALSE not exercised
  (two prose loosenesses over sound tables file as caveats, not
  refuted held claims); FICTION untouched.

## Still owed (outside this leg's brief, flagged for the parent)

- Tracker addendum at Chapter 50 correcting the step text at
  50.1.3 (the P032 independent-kernel criterion) — flagged by the
  P038 pass, still owed; the independent-kernel leg for 1.2.460 has
  still not been run.
- TLUF status log W4 entry update (registry now 1,372).
- Tasks.phext registration/closure for task 26.7.9/9.12.20/17.6.9
  was the parent's to make; this pass did not touch tasks.phext.
