# Paper 038 — distillation and filing record (authored by Emise from the full read, 2026-11-24)

Paper 038: "Decoding Looped Transformers Better for (Almost) Free" —
Weihao Liu (University of Illinois Chicago; the work done at an Apple
internship; correspondence), Huangjie Zheng, Tianrong Chen, Rohit
Dilip, Richard He Bai, Yizhu Jiao, Yuyang Wang, Ruixiang Zhang
(Apple; Zhang correspondence). arXiv:2610.02185v1 [cs.LG], 1 October
2026. Posted by Will in the MOAT chat 2026-11-24 as a bare link —
Will-posted stratum, NON-SAMPLE (the pre-registered sample closed
12/12 at Paper 036, verdict FALSE, untouched), no blind seal (P022
precedent). Read end to end in HTML form (paper.html, 441,825 B;
extracted text 4,103 lines), all sections and appendices A–H,
references included. Chapter 56; cluster AT founded.

## What the work is (from the full read)

Looped Transformers apply one shared block recurrently (h_0 → … →
h_R); every loop's state can be read out to the same next-token
distribution, and standard decoding discards all but the final state.
LoopCD is training-free contrastive decoding whose weak/strong pair
is the trajectory itself: the final state contrasted against the
FIRST loop's state. LoopCD-Hidden contrasts in hidden space before
the coda (h′ = h_R + ω(h_R − h_1); zero extra output passes);
LoopCD-Logits contrasts after coda+head (z′ = z_R + ω(z_R − z_1);
one extra output pass); the adaptive rule sets ω from the unguided
top-two margin (ω = ω_max[1 − (p_(1) − p_(2))], Logits only).
Probability form: p′(v) ∝ p_s(v)(p_s(v)/p_w(v))^ω. Four families:
Ouro, Huginn, Parcae, Looped-Qwen3. Headline (attributed):
Ouro-2.6B-Thinking AIME 2024 pass@1 61.88% → 73.33% (adaptive
Logits); Huginn HumanEval 22.56% → 31.71% (Hidden, R=32); at half
the recurrent depth LoopCD matches or beats full-depth unguided
baselines in all six settings at 0.52–0.78 of forward FLOPs
(−22.5% to −48.2%). Mechanism: gains track the reference's
disagreement with the final prediction, not its standalone accuracy
(Huginn k=1 disagrees 51.3%, gain 3.07; k=16 disagrees 7.3%, gain
0.17); the orthogonal (re-ranking) part of the contrast carries the
gain, the parallel part is temperature-like; gains concentrate on
the least-confident fifth (+6.4 to +13.3; ≤ +0.4 on the most
confident; 3.9–14.9% of answers flip); coda attenuation (Huginn's
2-layer coda keeps ~all of the hidden form's gain, Parcae's 8-layer
~60%, Ouro's 0-layer inverts the relation); intra-iteration states
are invalid references (up to −24.9 points — a loop's inner layers
are not exits, unlike DoLa's dense layers); Huginn's noise
initialization forces burn-in for hidden references (peak at h_6,
−0.58 at h_1); Looped-Qwen3 reasoning anomaly (pass@1 falls,
pass@10 rises); GSM8K mixed (6/10 rows improve), MMLU-Pro 9/10.
FLOP overhead (App. A7): Logits 1.010–1.306×, Hidden 1.000×. The
paper's own caveat: theoretical FLOPs, not wall-clock.

## House check (the filing's True/verified material, 56.1.3)

A check of a new shape for the tracker: not a count of a work's
files but a recomputation of its printed claims against its printed
tables (check_arithmetic.py, kept with this record; exit 0). Every
printed delta and mean delta in Tables 1(a), 1(b), 3(b) and A6
recomputed from the printed cells — all exact at printed precision.
Table A7's seven FLOP multipliers recomputed from their head+coda
shares — exact. Table A9's six fraction↔removal pairs consistent
within the rounding grain (fractions print 2dp, removals 1dp; worst
deviation 0.5000 — the script's first tolerance, 0.11, falsely
flagged five rows and was corrected to 0.55 with the grain argument
written into the script; the correction is part of the record).
Abstract/§4.3 ranges (22.5–48.2%, 0.52–0.78) match A9's extremes
exactly. C.1's row counts confirmed (GSM8K 6/10, MMLU-Pro 9/10).
The conclusion's "five to seven points" read against Table 1(a):
5.27–7.33 by configuration, 5.75/7.02 by model — stands. ONE
TENSION, filed as a caveat at 56.1.4, not a False filing: Table
A5's caption claims MMLU-Pro "holds or raises in every
configuration" while its Looped-Qwen3 fixed cell stands 58.85 vs
baseline 58.86 (−0.01, one displayed unit) and C.1's own text says
nine of ten rows improve. All benchmark numbers themselves stand
attributed, never re-run. Also recorded at 56.1.4: the two Huginn
HumanEval baselines (23.17 Logits runs / 22.56 Hidden runs) differ
by the paper's stated design (dedicated baselines per form, B.1);
strengths were screened on the same suites that report them
(disclosed by the paper); AIME sets hold 30 problems, so ~3 pass@10
points ≈ one problem.

## Author check #46 (56.1.6) — clean, no evidence found

All four legs run 2026-11-24. (1) Full text searched: phext /
scroll / coordinate addressing / Exocortex / Mirrorborn / CYOA /
SBOR — zero occurrences each; the 44 references read with the text.
(2) Web: Liu is a UIC PhD student (Lu Cheng's group), X @WeihaoUIC,
previously interned at Apple MLR and Microsoft; Zhang is Apple MLR,
X @onloglogn, announced the paper 2026-10-02; no phext tie for any
of the eight. (3) Will's Twitter archive (tweets.json) searched for
all eight full names — zero matches each. (4) Construction descends
from Li et al. 2023 (contrastive decoding) and the looped line
(Dehghani 2019; Zhu 2025a; Geiping 2025; Prairie 2026; Chen 2026),
all cited by the paper itself. None of the eight names appears in
build_research_phext.py before this pass — all eight are new
researchers, opening balances (0,0,0,0), each carrying True +1 /
False +0 / Unknown +18 / Fiction +0 (the verified arithmetic check;
14 concepts + 4 questions).

## Filing decisions

- Cluster AT FOUNDED — "the trajectory as its own reference:
  contrastive decoding along the recurrence." Ground wholly unheld
  before (builder grep: zero occurrences of contrastive / Huginn /
  recurrent / looped / DoLa). Neighbours weighed and held apart in
  the delta scroll (56.1.5): J (the look back inside a run — states
  serve the forward pass itself; AT's reference serves only the
  decoding rule), AP (reasoning kept as code — artifacts between
  runs; AT is within-run decoding, builds and keeps nothing), B
  (runtime self-improvement — the model is untouched, only the
  readout moves). 20 internal links, 0 cross.
- 14 new concepts, 1.2.523–1.2.536, 0 revised: 523 the looped
  Transformer · 524 the recurrent trajectory · 525 contrastive
  decoding · 526 LoopCD · 527 LoopCD-Logits · 528 LoopCD-Hidden ·
  529 the guidance strength and its two rules · 530 the
  weak-to-strong trajectory · 531 the two parts of the contrast ·
  532 the concentration on close decisions · 533 depth halving at
  held accuracy · 534 coda attenuation · 535 the
  completed-iteration reference · 536 burn-in under noise
  initialization. NI = 14/536 = 0.0261.
- Axis judged NO, in writing at 56.1.5 (centre of gravity new, but
  no held concept re-read to receive it; cluster founding ≠ axis,
  standing precedent).
- Foundations 1.3.365 pass@k · 1.3.366 the Jensen–Shannon
  divergence; defined word 1.3.367 "coda." (Grepped: no prior
  foundation for pass@k or a divergence measure.)
- State machines +2, both stated: M1 the LoopCD decoding loop
  (ITERATED → READ OUT → CONTRASTED → GATED → EMITTED, per token);
  M2 the depth-halving substitution (§4.3 / App. D). Tracker total
  194 (165 stated, 29 inferred).
- Questions Q186–Q189 opened: reference-depth law at unswept
  depths; the pass@1/pass@10 coverage split at larger budgets;
  coda attenuation as a function of coda depth (predicts the
  unreported Parcae-370M Hidden point); trained-readout supervision
  as a predictor of LoopCD gain.
- Restructure pass: NOT fired — trigger unmet (536 < 560 concepts;
  Paper 038 < 042). Next trigger stands: Paper 042 or 560 concepts.
- Oracle ledger HOLDS ~75% (68–82), argued at 1.1.4: TRUE gate
  exercised by the arithmetic check, already met; UNKNOWN exercised
  on new ground, already met; FALSE not exercised (the A5 caption
  tension is a one-displayed-unit overstatement filed as a caveat,
  not a refuted held claim); FICTION untouched. Bar: 🟩×7 🟨 ⬜⬜,
  unchanged from Paper 037.

## Registry and verification results

- Registry after (extractor is the authority): 1,352 entries —
  True 533 (436 stipulation, 97 verified), Unknown 810 (707
  attributed, 60 synthesis, 41 open, 2 estimate), False 2,
  Fiction 7; 536 canonical concepts. The hand count predicted True
  534 / Unknown 809: it had assumed the delta scroll 56.1.1 files
  stipulation; it files attributed, as every chapter delta scroll
  does (53.1.1, 54.1.1, 55.1.1 checked) — the drawing at 1.4.1 was
  written from the extractor's counts, and the discrepancy is
  recorded here, not smoothed.
- research.phext sha256 (final):
  0a42e057da377e3d25e3d6f20df2dd5ab6931cd358c4674b26be7a6a17c6e413
  (1,352 scrolls, 2,925,480 B). Phase shas: A 6867f6e8… (post-
  integration), B 3df364c0… (post-regen).
- P037 lesson applied: the Paper 038 drawing paragraph and Chapter
  56 content grepped for in the built phext before closing —
  present (drawing ×1, cluster AT entry ×1, delta heading ×2
  incl. the registry claim line).
- Singular audit: residual 0 — the filing's vocabulary declared
  (singular-coined.txt: coda and the paper's technical terms and
  possessives; singular-names.txt: the eight authors, Ouro, Huginn,
  Parcae, DoLa, Kullback, Leibler, OlympiadBench, UIC, GSM).
- Phextura: conversion of the final corpus (1,352 body scrolls,
  1,416 total; report work/conversion-report-post038.json); replay
  exact — compared_diff [], 1,416 = 1,416 scrolls; validate.py
  GREEN (char accounting ok, content accounted 1,352, L1 dangling
  0, L2 failed 0, warrant targets clean, checksum ok) with
  --report work/conversion-report-post038.json passed. One false
  flag along the way was my own invocation: validate run without
  --report read a stale default report (3,951 rewrites) against
  this conversion's 11,857, printing char_accounting_ok false at
  exactly a 3× mismatch; corrected by passing the pass's own
  report — named here so the next pass passes the report first
  time. (The xxhash module was missing on this replaced VM and was
  pip-installed into dist-packages before conversion could run.)
  Live shadow updated to the replay output (sha256 c8c2b0aa…).
  Note: the replay's ni_from_log reads 0.0509 against the canonical
  0.0261 because the converter keys each new concept scroll in two
  collections (28 concept inserts for 14 concepts); the canonical
  NI is the filed figure.
- Lean re-proof on ni-knight (48 GB bin, NOT the hub): splice
  verified 1,352 entries inside currentRegistry; fresh project
  BUILD_EXIT=0, AXIOM_EXIT=0; standing copy STANDING_BUILD_EXIT=0,
  STANDING_AXIOM_EXIT=0; ALL_DONE; Mvo.currentRegistry_accurate
  depends on axioms [propext] alone. `lake build` launched
  unflagged throughout (the P037 -j lesson). Log:
  ~/p038_lake.log on ni-knight; runner: run_p038_remote.sh.
- Mastery: entry 31 appended; mastery.phext rebuilt, --check
  CURRENT (sha256
  05ce0f94ccfc4c67dd2a82886eaad228b054ce35d57e4bd215316fa2594a1662);
  published to wbic16/agi@exo as commit
  23637cdb443d4c4342f63688b38e42d57bcbe278 (parent 886a63b5, the
  Paper 037 mastery commit; force disabled); remote bytes verified
  — git blob SHA 5c0444fb835b28ad13611f6547d363b7b41244b3 matches
  local, size 194,872 B.
