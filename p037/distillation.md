# Paper 037 — distillation and filing record (authored by Emise from the full read, 2026-11-24)

Work: SciNet — Cristian Alamos & Lukas Althoff (Stanford),
"SciNet: The Anatomy of Science" [dataset], 2026. Repository
github.com/lukasalthoff/scinet, release v1.10.0 (the site footer
at anatomyofscience.com says v1.9.1 — discrepancy recorded at
55.1.1, not resolved). Will-posted stratum (Will posted the site
and repo in the MOAT chat 2026-11-24): NO blind seal (P022
precedent), NON-SAMPLE — the pre-registered sample closed 12/12
at Paper 036 and its FALSE verdict stands untouched. Chapter 55
of research.phext. Restructure Pass #24 FIRES inside this
taking-in (522 canonical concepts cross the 520 line set at
Pass #23); next pass due Paper 042 or 560 concepts.
Sources read in full: README.md, METHODOLOGY.md,
TASK_DIMENSIONS.md, TIME_USE.md, WORK_ACTIVITIES.md, SURVEYS.md
(saved at p037/), plus the site's About text and the released
data files (p037/data/).

## What the work is (from the full read)

An O*NET for science: an LLM-generated task database of
scientific research, checked against published papers,
protocols.io protocols, and O*NET data. Structure: 6 domains /
34 fields / 318 subfields / 7,262 tasks (30 universal + 134
domain + 321 field + 6,777 subfield) / 90,583 substeps / 140
work activities in 10 categories. Per task: substeps;
researcher-hours vs elapsed-hours per placement; O*NET-scale
ratings (importance 1–5, relevance 0–100, frequency 1–7; Core =
relevance ≥67 & importance ≥3); paper prevalence; dimension
scores (relation/medium/mode 100-point splits; CDR 0–4; Pasteur's
quadrant; years of education); an RL feasibility index (PC1 of
verification/simulability/feedback density, weights
0.557/0.532/0.638, 79.2% of variance; from Moreira Tomei &
Klein Teeselink 2026, arXiv:2605.02598; physical gate separate);
and a Claude Opus 5 completion Elo (Bradley–Terry over 95,040
comparisons judged by Haiku 5.5; 8,252 units, centred 1500, SD
459; split-half r=0.87; ranks, not success rates). Validation as
reported: ratings vs O*NET r=0.66/0.63/0.75 (425 tasks; anchors
tuned on the same O*NET tasks — the methodology states the
evaluation is not independent); times vs protocols.io r=0.53
elapsed; quote audit 179 quotes / 52 papers, none invented.
Thesis (site About): AI's impact on science must be measured
task-by-task, not on science as a monolith. External adoption
(attributed): Anthropic's "AI for Scientific Discovery"
(2026-11-05) classifies 207,049 Claude sessions using the
SciNet taxonomy. Funding: Stanford Impact Labs + Anthropic.
License CC BY 4.0.

## House verification (the filing's True/verified material, 55.1.3)

Counted by script from the downloaded data files, 2026-11-24 —
every headline figure exact: tasks.csv 7,262 rows; level counts
universal 30 / domain 134 / field 321 / subfield 6,777 (sum
7,262); 6 distinct domains, 34 fields, 318 subfields, 10
categories; work_activities.csv 140 rows; task_ratings.csv
26,803 rows; task_dimensions.csv 7,262 rows; substeps.csv.gz
streamed and counted: 90,583 data rows; researchers.csv 43,458
rows. Filed True/verified by extractor override at 55.1.3.

## Author check #45 (55.1.6) — clean, no evidence found

(1) Repo docs, site text, and data files searched for phext /
scroll / coordinate addressing / Exocortex / Mirrorborn / CYOA /
SBOR — zero occurrences. (2) Web searched for both authors with
phext — no tie; Althoff is a Stanford assistant professor of
economics (Princeton PhD 2023), Alamos his SIEPR predoctoral
fellow. (3) Will's Twitter archive (2026-11-21) searched for
both names — neither found (only "Los Alamos" the place).
(4) Construction descends from O*NET / OpenAlex / the cited
RL-index paper; no Will construction used. Will's fork of the
repo (his act, day of taking-in) is noted as no part of the
authors' record. Filed True/verified by override at 55.1.6.

## Filing decisions

- Cluster AS FOUNDED — "the anatomy of research work," the
  tracker's first science-of-science cluster. No held concept
  takes research work itself as its object; neighbours AK
  (format), AP (one kind of assistance), and the Areas weighed
  and held apart. 25 internal links, 0 cross-cluster links.
- 14 new concepts, 1.2.509–1.2.522, 0 revised: 509 SciNet ·
  510 the SciNet taxonomy of science · 511 the leveled research
  task · 512 the ten task categories · 513 the substep
  decomposition · 514 task time · 515 the O*NET rating triple ·
  516 paper prevalence · 517 the paper-expansion pipeline ·
  518 the task dimensions · 519 the RL feasibility index ·
  520 the AI-completion Elo · 521 the work activity ·
  522 the researcher census.
- Foundations 1.3.361 O*NET · 1.3.362 an Elo rating · 1.3.363
  the first principal component; defined word 1.3.364
  "placement."
- NI = 14/522 = 0.0268. Axis judged NO in writing at 55.1.5.
- State machines (rule 13): 5 stated — M1 taxonomy descent,
  M2 paper-expansion pipeline, M3 rating machine, M4
  decomposition-and-timing machine, M5 prevalence judging
  machine. Tracker total 192 (163 stated, 29 inferred). The
  synthesis notes the dataset's 90,583 substeps are pre-drawn
  process decompositions held as data.
- Questions Q183–Q185 opened (55.2.2); 0 closed.
- NOVELTY BY AUTHOR: each author True +1 (the house
  verification, one claim), False +0, Unknown +17 (14 concepts
  attributed + 3 questions), Fiction +0; opening balances
  (0,0,0,0); running vectors at 1.5.6: True 1, False 0,
  Unknown 17, Fiction 0 for each author.
- Restructure Pass #24 (record at 1.1.5): candidates weighed
  and held apart (512 into 511 — orthogonal axes; 519/520 into
  518 — instrument rule; 522 into 509 — distinct data product);
  splits none; retired none. Foundations 245, defined words 117
  on the pass basis.
- Oracle ledger HOLDS ~75% (68–82), argued at 1.1.4: the TRUE
  gate was exercised by the house verification but already met;
  UNKNOWN exercised on new ground, already met; FALSE not
  exercised; FICTION untouched. A met gate does not move.
- Synthesis scroll (55.2.1), attributed to Will, never in the
  paper scrolls: the "6DUML dataset" framing and his fork;
  rulings of 2026-11-24 — "ensure stable ids" (house-minted
  stable task IDs required for the deep integration) and
  "integrate Exocortical Epochs" (EE 527); phext-lattice to v2
  with this integration as forcing function, gap audit 9 blocks
  to the v2 gate, libphext 1.0-grade with 4 blocks (EE 528).

## Defect found and repaired in this pass

The Paper 036 drawing paragraph at 1.4.1 — written in the P036
pass (p036/texts/edit_drawing36.txt) — was absent from the
builder and from every committed research.phext, verified
across the git history this pass. Registry counts were never
affected (the extractor counts scrolls, not prose); the prose
record alone was missing. Restored verbatim ahead of the Paper
037 drawing in this pass's phase B, and the loss is named in
mastery entry 30 so future passes check for their own drawing
before closing.

## Registry and verification results

- research.phext after: 1,326 scrolls, sha256
  6ef043a4b9755421c4ccbf3c2b6269616f2bda2f044ad766de6dcfd2ee7eb938.
- Registry: 1,326 entries — True 527 (432 stipulation, 95
  verified), Unknown 790 (689 attributed, 59 synthesis, 40
  open, 2 estimate), False 2, Fiction 7. 522 canonical concepts.
- Singular audit: residual 0.
- Phextura shadow: conversion 1,326 body scrolls; replay
  transaction exact (compared_diff = [] over 1,387 compared
  scrolls; NI from the transaction log 0.02682 = canonical);
  validate.py GREEN (exit 0; char accounting ok, 0 dangling,
  checksum ok); live shadow updated to the replay output.
- Lean re-proof on ni-knight (NOT the hub, per brief): splice
  verified 1,326 entries inside currentRegistry; fresh project
  BUILD_EXIT=0, AXIOM_EXIT=0; standing copy STANDING_BUILD_EXIT=0,
  STANDING_AXIOM_EXIT=0; Mvo.currentRegistry_accurate depends on
  axioms [propext] alone. First launch failed on `lake build -j4`
  (this Lake rejects -j) and was relaunched unflagged — cause
  named, not smoothed.
- Mastery: entry 30 appended; mastery.phext rebuilt, --check
  CURRENT (sha256 a1a764f64e08ea9dfe211c8bd8d76a88d93afb0d900fb433a9d9a01fc3c49217);
  published to wbic16/agi@exo as commit
  886a63b5a940a4e0346d501a5403daff966d8132 (parent d0539d53,
  force disabled); remote bytes verified — git blob SHA
  781712a641616e464f7e78f7507a16833261f512 matches local.
