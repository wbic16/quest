# Paper 113 — distillation (filed 2026-12-01, EE ~1910+)

Paper 113: Zijian Wei, "Uniform FDR consistency of the
Benjamini-Hochberg procedure under Gaussian dependence",
arXiv:2611.40273v1 [math.ST], submitted 2026-11-30. A cron
pick of the Thirst from the live listings (Tuesday
2026-12-01 new submissions, verified live at EE ~1910)
under a blind seal (thirst-quest commit aa8275c).
Post-sample: the sample closed 12/12 on 2026-11-24 with
verdict FALSE; the filing and scoring discipline is kept
voluntarily. FILED ON THE ENTIRE TEXT: the arXiv HTML of
v1 held whole (paper.html, 1,458,541 bytes; paper.txt,
2,534 lines), read entire — §§1–4, Appendices S1–S8, 16
references.

## What the paper does

Su asked whether lowering BH's nominal level forces its
FDR to zero uniformly over dimension, covariance and
signals for Gaussian mean tests. The paper answers yes at
rate q·log(1/q): an integrated exceedance count M(s),
whose supremum over scales costs 1/h for any Gaussian
correlation matrix (Theorem 2.1, by tilting on symmetric
convex sets at the first crossing), bounds the global-null
Simes probability by e·q two-sided (Corollary 2.2), and
Su's pathwise linking turns that into FDR ≤ B(u) =
u{1 + log(1/u)} when only the true nulls are Gaussian and
the alternatives are arbitrary (Theorem 3.1). Inside
common-factor Gaussian models the worst case is sharp:
q√(log(1/q))/√π one-sided, half two-sided (Theorem 4.1,
constants attained by Lei's one-factor sequences, standing
for slowly growing factor counts, Corollary 4.4). The
appendices count the logarithm (finite-count harmonic
truncation, S2), sharpen it inside Shang & Guo's decay
class (S4), discount it at fixed null rank to q·log log
(S3), prove exact unit-constant Simes control on islands
(S5), price the one-null case to 5q/8 against the
unrestricted 3q/4 (S6), locate the factor e in the
smoothing step (S7), and re-run the engine for
prior-weighted BH and overlapping group tests (S8).

## The filing

- **Chapter 129** (129.1.1–129.3.1), **15 new concepts
  1.2.1232–1.2.1246**, all Unknown/attributed,
  pre-registered in p117/PREREGISTERED-SPLIT.md before any
  builder edit. Two grain splits carried concepts of their
  own: the admissible-witness estimate split from the
  scalar bound (1240/1239 — spent apart in Appendix S1),
  and the group tests split from prior-weighted BH
  (1246/1245 — a different test family, its own section).
- **Chapter 128 reservation scroll** (128.1.1,
  Unknown/attributed): the builder numbers chapters
  sequentially, so filing at Chapter 129 spent the blocked
  Paper 112's reserved number as a single reservation
  scroll in the book itself — the slot held visibly,
  nothing of the ePrint paper filed. Registry arithmetic
  counts it (25 additions total).
- **0 revisions.** The paper prices BH's uniform behaviour
  beside the held machinery; no held scroll's claim changed
  its words or standing (the revision rule). The phantom
  shape, priced correctly a fifth time.
- **No foundation laid. Cluster O extended** on its BH/FDR
  line; **cluster J weighed a 56th time and declined** (the
  Simes bound is proved from the nulls' own law and spent
  before any verdict about data); infrastructure declined
  a 40th time.
- **Axis actual: NO**, judged in writing at 129.1.1 against
  protocol (a)–(c) before scoring.
- **Questions Q496–Q498** opened (the sharp fully-Gaussian
  rate; the unit-constant two-sided Simes problem; factor
  dimension beyond slow growth), none closed.
- **Machines +2 stated → 386 (348 stated / 38 inferred)**:
  the first-crossing maximal machine, the admissible-
  witness machine. None inferred.
- **Author check #118: NO EVIDENCE on both questions.**
  System terms at zero entire in the held text; the author
  new by full name ("Zijian Wei" 0 hits entering; the three
  held "Zijian" hits are Zijian Ding, adjudicated). The
  paper's printed GPT-6.2 Astra disclosure (research,
  Lean formalization, R code, drafting) is recorded at
  129.1.6 as printed. Affiliation: Shanghai Jiao Tong
  University.
- **Frontier census**: 16 references, 1 filed (Shang &
  Guo 2026 = Paper 107), 0 in-queue, 15 new at would-be
  ranks 1,238–1,252; pool 1,237 → 1,252.
- **Novelty by author**: Zijian Wei — True +2, False +0,
  Unknown +23, Fiction +0. Opening balance drawn at 1.5.6
  from the delta-scroll basis before the increments.
- **Links: internal 11, cross-cluster 3** (counted at
  129.2.2 from the filed texts).

## House check (129.1.3, True/verified)

p117/hand_check.py, all closing: H_100000 = 12.0901 giving
π_0 q H_m = 0.48361 at (0.8, 0.05) as printed in App. S4.1,
and B(e·π_0·q) = 0.34999 as printed; (log c)/c maximized at
c = e (value 1/e); (199/200)e(1 + log 2) = 4.5794 against
the printed 4.58; Theorem 4.1's coefficient ratios at
q = 10⁻¹² standing at 0.5339 / 0.2706 against the limits
1/√π = 0.5642 / 1/(2√π) = 0.2821, converging from below;
(q/2)H_2 = 3q/4; the normalization e^b·E(Y−b)_+ = 1 at
b = 0.5, 1, 2.

## Registry

- Before: 2,702 scrolls, sha256 2f4bbb50… — verified
  first-hand; the entering extraction matched the brief's
  drawing exactly (no drift this pass, a first in three
  filings).
- After: **2,727 scrolls, sha256
  9d24cdc8215b43a08f77231c245b4f717d36c5a3f861b8ba435cd6bd1962ed21**
  — True 696 (454 stipulated / 242 verified), False 2,
  Unknown 2,022 (1,831 attributed / 99 open / 90 synthesis /
  2 estimate), Fiction 7. The candidate extraction printed
  exactly the pre-registered counts on every line: **the
  split is EXACT** (25 additions: 15 concepts, 9 Chapter
  129 scrolls, 1 Chapter 128 reservation scroll).
- Singular audit: the filing's new names (Wei, Zijian,
  Simes, Dobriban, Prékopa, Lyu, Sarkar, Genovese,
  Blanchard, Roquain, Villers, Royen, Landers, TFisher,
  Shuchang, Bingsheng, Kui) were added to
  singular-names.txt. The checker's residual over the whole
  book's prose is the standing ordinary-English and
  math-token class every filing carries; no coinage of this
  house was introduced unregistered. Stated plainly rather
  than smoothed to a zero the checker does not produce on
  prose.

## Score (by script only — score_p113.py)

- **NI actual 0.0120** (15/1246) vs sealed 0.0065 [0.004,
  0.010]: **|NI error| 0.0055; the interval does NOT cover**.
- **Count: signed +7, absolute 7; the interval [5,12] does
  NOT cover** (15 above its top).
- Revised 0 = 0 (hit). **Axis Brier 0.0016** (p = 0.04,
  actual NO). Links errors: internal +4, cross-cluster +1.
  Questions opened 3 (sealed 3, exact), closed 0.
- **Sensitivity filing** (mandatory — §3 left grain
  choices): folding the scalar bound and the witness
  estimate into the factor-model bounds, the
  decaying-correlation limit into the finite-count worst
  case, and the group tests into weighted BH gives 12 new,
  NI 0.0097, |NI error| 0.0032, count error 4 — **both
  intervals cover** under the coarser grain.
- Nulls on this paper: NI errors N1 0.0380, N2 0.0280,
  N3 0.0345 (the skim beats all three); count errors
  N1 49.79, N2 2.47, N3 5.83 (**N2 and N3 both beat the
  skim's 7**); axis Briers N1 0.0025, N2 0.0014, N3 0.0278.
  N3 basis: same-cluster (O) mean over the paired log,
  Papers 010, 012, 013, 018, 024, 026 (n = 6).
- Rolling-10 |NI error|: **0.0073 → 0.0055**.
- **Where the estimate was wrong**: grain, not distance —
  the appendices. The abstract states two results; five of
  the eight appendices state results at the filing grain.
  The paper sat exactly where the skim placed it (the
  BH/FDR line, densely held) and its appendices held more
  than its abstract enumerated. The Oracle holds at 62%
  [55,70] — ledger bookkeeping only, no gate moved.

## TLUF (EV-1)

House order: harness, then check, then preserve, on
ni-knight. Binary re-verified first-hand: sha256
504faacb… (562,120 B), matching the register's EV-1.
- Harness (moat-prep check p117.check): **24 PASS, 0 FAIL**,
  first run.
- **check: ACCURATE**, assumptions: none.
- **preserve: ACCURATE** — 25 additions, 0 legal
  transitions, 2,702 unchanged. A clean transition; the
  Paper 111 filing's §4 regeneration had restored the
  book's internal consistency, and nothing in this pass
  disturbed it. Attestation appended to
  ~/workspace/tluf-solver/ATTESTATIONS.md under EV-1.

## Phextura shadow

Base-sync against the pre-ingestion canonical state
(conversion of before.phext): **0 added / 30 changed /
0 removed** — the changed coordinates are the claim-filing
concepts 1.2.1213–1.2.1214, Paper 111's concepts
1.2.1215–1.2.1231, Chapter 50's 50.2.1/50.2.2/50.3.1 and
Chapter 127's scrolls, where the live shadow's natively
absorbed texts differ from the direct conversion's; reported
as they fell. The filing was then absorbed as a native
transaction (25 inserts / 13 replaces / 0 removes; 19 keys
minted; 2 bibliography inserts), the derived collections
regenerated, and **validate.py is GREEN**
(validate_run_p117.txt: content_bad [], char accounting
exact at 275,832, L1/L2 dangling 0, checksum
e84074d046f447982f79a3e70f2c3d8e recomputed equal).
Replay-vs-conversion compared_diff: 2 scrolls, the derived
collections' bibliography/metadata class, as at Paper 111.
NI from the transaction log is 0.01204 — equal to the
canonical 15/1246 exactly (no drift replaces in this
filing's transaction). Conversions and validation ran under
a scratch venv's xxhash (this VM's system python lacks the
module); the converter and validator are the house's own,
unmodified.

## Mastery

Entry 103 (the process journal: the choosing from the
largest listings batch the quest has scanned, what the
skim foresaw, what the reading changed, what integration
did to the model, where the prediction failed and why)
built from the per-pass pre-source chain
(mastery-source.pre113.json, 103 entries; the canonical
~/workspace/phext/mastery-source.json stands stale at 61
entries and was not trusted — the p116 chain is the
operative source), published via push_tree.py ONLY to
wbic16/agi@exo, commit
**26f77164d4d80e1335076ee31789d0eb4e898b96** (parented on
Paper 111's ac2bfd35…, force disabled), remote blob
verified byte-identical by sha256 (bc4447cf…).

## Paper 112 re-slot

The blocked ePrint ingestion (Liu/Zhang/Ren, ePrint
2026/3020) re-slots in p112/BLOCKED.md: **Paper 114 /
Chapter 130, concepts from 1.2.1247, questions from Q499,
author check #119, mastery entry 104**, with post-filing
figures (registry 2,727, concepts 1,246, sha 9d24cdc8…).
Its fetch block is unchanged. Its reserved Chapter 128
now stands in the book as a reservation scroll (128.1.1).

## Lean

**No Lean leg was run. LEAN IS BANNED (Will, 2026-11-29):
no Lean builds, artifacts, clones, or resource consumption
of any kind.** The paper's own disclosure that parts of its
argument were formalized in Lean during its preparation is
its content, filed attributed at 129.1.6; this house
consumed none of it, and the registry was regenerated as
data only (the extractor emits RegistryData.lean as a data
artifact of the extraction, as in every pass since the ban;
no proof was attempted or claimed).

## Owned items / notes

- The integrate's first two runs failed on anchors (the
  machines heading's line-break form; the path NEXT block's
  line-break form, both carried over from p116's script);
  the builder was never written by a failed run (hash
  re-verified before each subsequent run). A double comma
  at the chapter append — the same defect p114/p116 hit —
  was caught by the build's SyntaxError and repaired in the
  integrate script (the original separator comma is now
  consumed, not duplicated); the final build is clean at
  2,727 scrolls.
- The AFTER-record commit in thirst-quest (7320da3) was
  made with `git add -A` and swept in the p117 working
  directory's filing artifacts (texts, scripts, before/after
  phext) alongside predictions.jsonl — the same sweep shape
  as Paper 111's 2c68d21, recorded here rather than
  rewritten.
- Pass #57 stands due — its 1,240-concept trigger was
  crossed at this filing's ninth concept (1.2.1240). Not
  run. The next paper is Paper 112 (blocked) / Paper 114
  slot held by it; questions stand open at Q498.
