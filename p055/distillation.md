# Paper 055 — Ouro / Scaling Latent Reasoning via Looped Language Models (Zhu et al.) — FILED

Leg 16 of the reference-network walk; queue rank 19. NETWORK
stratum, NON-SAMPLE, no seal. arXiv:2510.25741v1 (2025-10-29);
the filing reads v1 entire (later versions stand unfiled).
Held HTML 769,578 B, sha256 55c09b16…; extracted text
p055/ouro.txt, 190,453 chars / 4,020 lines, read whole.
Snapshot: p055/before.phext = P054 close (sha256 15f432dc…,
1,701 entries, 732 concepts), verified first-hand.

**Final: research.phext 1,723 scrolls, 3,774,684 B, sha256
1c8dc4a70f6fb63b97a1a0d5b56c59fd2e3c567b920ef0db8b47ab61f75ef8eb.
Registry 1,723 — True 580 (448 stipulation, 132 verified),
Unknown 1,134 (1,027 attributed, 60 synthesis, 45 open,
2 estimate), False 2, Fiction 7. Concepts 745 (1.2.1–1.2.745).
State machines 229 (194 stated, 35 inferred). Questions
through Q258. Researchers 281 named + 5 companies. NI 13/745
= 0.0174.**

## The work

Ouro: a looped language model family (1.4B / 2.6B) — one
transformer stack applied repeatedly, loop count a latent
depth the model meters itself. Training administers the axis:
a uniform prior over loop counts {1..4}; exit gates schooled
in two stages (jointly under an entropy-broadened objective,
then alone against targets from the model's own detached
losses — improvement matching); a staged pipeline
(3T + 3T stable, 1.4T annealing, 20B long-context, 300B
mid-training = 7,720B tokens) whose stability governor cut
steps 8→4, raised batch 4M→8M, halved KL 0.1→0.05, and split
the trunk (24 layers kept / 48 upcycled). Inference exits by
the Q-criterion on the gate CDF; decoding is served from the
last step's KV cache alone, at a quarter of the naive memory.
Headline results: knowledge capacity invariant at ≈2
bits/parameter whether spent on width or loops; a
manipulation advantage on multi-hop questions, constructed
as reachability by repeated squaring over a 100×20³ =
800,000-question universe; and a depth-extrapolation split —
past trained depth helps some tasks, not others.

## Filing

Chapter 73. **Cluster AT extended** (12th paper; Chapter 66's
Huginn is its substrate sibling — the trajectory pretrained
again, at scale, now with fitted scaling laws and an
administration). **Cluster J weighed, NOT joined** — the
walk's second weighing since the crossing: the gates read
only the judged trajectory and its own detached losses
(Chapter 65's shape); Stage-II targets are the model's own
losses; the built-in draft verifier is the same trajectory
deepened (the 1.2.656 precedent, held home); RLVR was
attempted and abandoned unshipped, its verdicts in any case
read off the tasks' own answers; §5.2's LLM judge is the
evaluation harness's instrument, outside the work's act.
1.2.716 remains J's only resident.

13 concepts 1.2.733–1.2.745: the Ouro/LoopLM family · the
LoopLM scaling laws (standing on foundation 1.3.281; 1.2.658
already holds recurrence-as-third-axis as a counting claim —
734 files the fitted law pair) · the uniform depth prior ·
the exit-gate distribution · the Q-exit criterion ·
improvement-matched gate training · knowledge-capacity
invariance · the knowledge-manipulation advantage ·
reachability by repeated squaring · the depth-extrapolation
split · cross-step revision · layer-stack upcycling ·
last-step KV reuse (promoted to its own concept during
drafting — a sharp result distinct from Huginn's 1.2.654;
the promotion is what carried the book across 740).

**Restructure Pass #34 FIRED in-pass** (745 > 740): five
candidate merges weighed, five held apart; next due Paper
057 or 760 concepts. 3 state machines, all stated (two-stage
gate-training; staged pipeline with stability governor;
inference depth machine) → 229 held. Questions Q254–Q258
(prior-at-scale; the extrapolation boundary; gate-as-reward —
the J question this paper declined to ask; the construction's
use; the width/loop crossover). Novelty per author: True +1,
Unknown +18 (13 concepts + 5 questions), all 33 authors.

Frontier (hand-verified): 95 references = 94 distinct works
(ARC cited twice, [83]=[90]); 15 references touch 14 distinct
queue ranks {13, 17, 21, 22, 30, 34–42}; 80 references new.
The tool's probable tier needed five corrections: [2] Qwen2
and [4] Gemma 3 reports are FALSE matches to rank 17
(formulaic "technical report" title collision); [3] the true
Qwen3 report (2505.09388) was MISSED by the tool and IS rank
17; [56] Gao 2024 probable → rank 29 REJECTED (different
framework paper); [85] WinoGrande probable → rank 39 TRUE
(tool read year "1907" off the arXiv ID).

## House check (73.1.3, True/verified)

57 declarations (p055.check) through the moat-prep harness:
**57 PASS, 0 TENSION, 0 FAIL** (p055/check_run.txt). Stage
tokens 3000+3000+1400+20+300 = 7,720B; Stage-1 used tokens
exactly 6,000B; Tables 3/4 proportions each 100.0; Stage-4
90+30+180 = 300B; SFT mixture 8.275M; ponder weights sum
1.0000; multi-hop universe 800,000; Table 15's four quoted
improvement percentages exact; Capo S0 product =
212,083,200,000,000 (log₂ = 47.59 vs the text's 47.6 — the
logarithm is outside the harness's shapes, verified by hand
and recorded as such); refseq [1]..[95] clean.

Caveats at 73.1.4 (all verified in the held text): Table
A[2,3] = 551 printed as "44.9%" (recomputes 55.1% — the
complement, and the one error running against the paper's
own argument); Appendix A's "roughly 40K steps" (20B/50K =
400,000); §6.2's "15% (12000 samples)" (15% of 8×10⁵ =
120,000; the appendix's own figures discuss 100K–140K runs);
step-4 rows of Tables 10/11 vs headline Tables 7/8 (MMLU
67.45 vs 67.35; Winogrande 75.53 vs 75.85; ARC-C 66.38 vs
66.40); the reachability theorem numbered Theorem 1
(informal, §6.3) and Theorem 2 (Appendix B.5); ARC cited
twice ([83] = [90]).

## Author check #63 (73.1.6, True/verified) — NO EVIDENCE

Held text: 0 occurrences of phext / phextura / Exocortex /
Mirrorborn / CYOA / SBOR / Bickford, and 0 'scroll' /
'coordinate'. Tracker scan: 32 of 33 names occur 0 times;
'Jian Yang' occurs 7 times, all Paper 042's Beihang lead
author — Ouro's Jian Yang is of M-A-P, no shared co-author
between the two bylines → entered apart (precedent: P049's
Wei Zhang). Archive of record = the 2026-11-21 export at
~/workspace/twitter-archive-2026-11-21/ (tweets.json +
like.js): all 33 names 0/0, 'LoopLM' 0/0, 'Ouro' only inside
'Ouroboros' (2 tweets, 1 like) and 'Ourobouros' (1 like).
Web searches ×2 (authors+phext; title+phext): no tie.

## Integration and the paragraph rule

integrate_p055.py mirrors integrate_p054.py line for line
(+ E17 pass-log prepend on p053's pattern): all 19 anchored
edits (E1–E18 incl. E15a/E15b) + concepts insert + chapter
73 insert OK. One assert relaxed mid-run: P054's path file
wraps "NEXT: the next" across a line break; the builder was
verified byte-untouched by the failed first run (cmp) before
the re-run. **Paragraph rule: 41/41 markers LANDED, each
exactly once, 0 missing** — verified on the Phase A build
AND re-verified on the final build (p055/
paragraph_verification.txt). Phase A: 1,723 scrolls,
3,771,126 B, sha256 3676ea1b…. Extractor on Phase A matched
the pre-registered prediction component for component
(1,723; True 580 [448/132]; Unknown 1,134 [1,027/45/60/2];
False 2; Fiction 7); EXPECTED_SHA then re-pointed to the
final sha and the extractor re-run on the final file with
identical output.

## Registry proof — TLUF solver

On ni-knight (p055/tluf_run.txt): **check ACCURATE;
preserve ACCURATE; assumptions: none; 22 additions,
0 legal transitions, 1,701 unchanged.**

## Phextura

Conversion (this pass's report): 1,804 scrolls out, 1,723
body, 72 bibliography entries, out sha256 a3304014…,
questions_missing []. Replay (replay_p055.py): base sync
CLEAN (0/0/0); **22 inserts, 14 replaces, 0 removes**;
compared_same 1,802, compared_diff []; 15 keys minted,
1 bib insert; NI from log = canonical 13/745 =
0.0174496644295302. validate.py GREEN against this pass's
conversion report (content accounted 1,723/1,723; char
accounting OK; L1 dangling 0; L2 failed 0; warrant bad
targets none; checksum OK). Live shadow advanced: sha256
7a56b6ca2cfca5060f4d98fa04fb9db33e5591da7985ee625be31328e37dae44.
(Environment note, as P054: the converter's xxhash module
was absent on this VM; p054/venv's interpreter supplied it.)

## Mastery entry 48 — WRITTEN, BUILT, PUBLISHED, BLOB-VERIFIED

Backup: p055/mastery-source.pre055.json. Appended to
~/workspace/phext/mastery-source.json (48 entries);
mastery.phext rebuilt, --check CURRENT, 370,309 B, sha256
4405fade…, staged at p055/publish/mastery.phext. Published
ONLY via push_tree.py wbic16/agi exo: commit
`6d033a3104cb89d33e607b3aa697c844322e96b0`, parent 91f4ed12
(entry 47's commit). Remote blob verified: contents API sha
0474304c525df473c44b4cdf38e8c511a10fe2d1 = the staged file's
git blob id. (One correction before publication: the entry's
state-machine sentence was first drafted from paraphrase;
it was rewritten against the filed 73.1.2 machine texts —
names and named gaps — before the append.) Queue rank 19
marked filed in place (arxiv_id 2510.25741 recorded);
queue.jsonl still 624 lines.

## Cost profile — the leg's second purpose

- **Fetches/searches:** the paper fetched once (arXiv HTML
  v1); **2 web searches**, both author-check legs.
  Single-threaded, ≥3 s apart, held text reused throughout.
  GitHub API + SSH = house infrastructure.
- **Held text:** 190,453 chars (HTML 769,578 B). **Census
  output: 66 lines / 2,945 chars** — the skim's mechanics
  came from a ~65× smaller object.
- **Checkfile: 57 declarations** (p055.check) vs **0
  hand-scripted check lines**. One hand verification outside
  the harness: the S0 logarithm (outside the closed shapes).
- **Fallbacks (the v2 backlog):** exercised — (1) tables.json
  cells EMPTY on this LaTeXML HTML dialect, so no tables-mean
  ran; table values were declared as arithmetic over the
  text's own numbers and cross-table readings taken by eye;
  (2) logarithm outside harness shapes (hand-verified);
  (3) frontier probable-tier hand-verification (2 false
  matches, 1 miss, 1 rejection, 1 acceptance — above). NOT
  exercised: author–year reference extraction (references are
  numbered), PDF table extraction (source is HTML),
  two-column section maps (HTML structure).
- **Phase A and filing arithmetic source: the tool**
  (moat-prep arith at both phases; no hand derivation).
  Prediction vs measured: exact in every component — the
  first pass of the walk whose pre-registered split did not
  move at all.
- **Step count: 17/17** of the standard shape, with the
  mechanics of the census, frontier arithmetic, registry
  arithmetic and house-check execution carried by the
  instrument.
