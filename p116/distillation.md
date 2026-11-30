# Paper 111 — distillation (filed 2026-11-30, EE 1704–1708)

Paper 111: Do Ngoc Tuan & Dao Quang Hiep, "Optimal recovery
from moments and polynomial-time density estimation for
Gaussian location mixtures", arXiv:2611.36890v1 [math.ST],
submitted 2026-11-27. A cron pick of the Thirst from the
live listings (Monday 2026-11-30 new submissions, verified
live at EE 1704) under a blind seal (thirst-quest commit
5a5b808). Post-sample: the sample closed 12/12 on
2026-11-24 with verdict FALSE; the filing and scoring
discipline is kept voluntarily. FILED ON THE ENTIRE TEXT:
the arXiv HTML of v1 held whole (paper.html, 1,672,404
bytes; paper.txt, 5,809 lines), read entire — §§1–13,
Appendices A–B, 46 references.

## What the paper does

One question in two halves: how well can the mixing
measure of a spherical Gaussian location mixture be
recovered from finitely many noisy moments, and can the
recovery be computed in polynomial time without any
separation assumption. On the recovery side, a conformal
taper (and a rational companion) applied to the empirical
Hermite coefficients recovers at the sharp exponential
base q = √(s/(s+2)) per moment — the exact 1-D order is
q^{N+1}/√(N+1), dimension-uniform recovery holds at base
1/R ≈ 0.789 (s = 2), and plain Hermite truncation is shown
to diverge for s > 1 (the criticality barrier). On the
computation side, thinned tensor trains carry the moment
tensor, an anchored reduction turns recovery into density
estimation, and a clipped pair test with a weight-adaptive
cover (constant leak variance v_* = 90) yields an improper
polynomial-time learner whose fully explicit fitting
exponent is C = 323,931,865,088 (Remark 9.2 — recomputed
to the unit by the house check). Complements give
posterior centroids with an observable certificate,
positive reconstruction, and the visible cumulant order 2k.

## The filing

- **Chapter 127** (127.1.1–127.3.1), **17 new concepts
  1.2.1215–1.2.1231**, all Unknown/attributed, pre-registered
  in p116/PREREGISTERED-SPLIT.md before any builder edit.
  Two grain splits carried concepts of their own: the
  rational taper split from the conformal (1218/1217 — used
  apart; the learner spends only the rational), and the
  constant leak variance split from the weight-adaptive
  cover (1228/1227 — spent apart in §9).
- **0 revisions.** The paper prices a new model class
  beside the held machinery; no held scroll's claim changed
  its words or standing (the revision rule). The phantom
  shape, priced correctly a third time.
- **No foundation laid. Cluster O extended** on its mixture
  wing; **cluster J weighed a 55th time and declined** (the
  certificate's evidence is the mixture's own draws
  re-sampled, spent after the computation it judges);
  infrastructure declined a 39th time.
- **Axis actual: NO**, judged in writing at 127.1.1 against
  protocol (a)–(c) before scoring: mixture/moment/Hermite/
  minimax ground is densely held, the objects are in held
  kinds, and the bridges are the machinery itself.
- **Questions Q492–Q495** opened (lowering the exponent C;
  the √m·E_{N,1}/q^m limit; the sharp base in proportional
  dimension; a proper learner at joint polynomial cost),
  none closed.
- **Machines +3 stated → 384 (346 stated / 38 inferred)**:
  the thinned tensor-train machine, the cover-tier machine,
  the anchored rejection sampler. None inferred.
- **Author check #117: NO EVIDENCE on both questions.**
  The held text's system terms at zero entire (phext,
  phextura, exocortex, mirrorborn, cyoa, sbor, bickford,
  scroll — counted on paper.txt); both authors new by full
  name. Affiliations: Phenikaa University (Tuan), Nanyang
  Technological University (Hiep).
- **Frontier census**: 46 references, 0 filed, 0 in-queue
  (surname hits adjudicated namesakes by full name and
  title), 46 new at would-be ranks 1,192–1,237; pool
  1,191 → 1,237.
- **Novelty by author** (each author in full): True +2,
  False +0, Unknown +26, Fiction +0. Opening balances drawn
  at 1.5.6 from the delta-scroll basis before this filing's
  increments, per the skill.
- **Links: internal 17, cross-cluster 3** (counted at
  127.2.2 from the filed texts).

## House check (127.1.3, True/verified)

p116/hand_check.py, all closing: q(s=2) = 1/√2 = 0.7071
inside Example 4.7's bracket [0.6661, 0.7294] at m = 64;
Prop 4.9's 1/R = 0.7892 vs printed 0.789 and B·R⁻⁶⁴ =
5.261e-7 vs printed "below 5.27e-7"; v_* = (164+16)/2 = 90
exact; the rational taper's p at v_* = 90 is 11; Remark
9.2's exponent recomputes exactly (J = 194,670,592;
G = 2,530,717,696; C = 128G = 323,931,865,088) and its
v′ = 8 floor to 794,787,840 vs printed 7.9×10⁸; the
diagonal Mehler identity at d=1, b=0.5, y=0.7 closes to
1.359578 on both sides (<1e-9); Cor 4.8's γ(2,1) = ½ exact
and γ(2,2) = 0.2925 > ¼; Example 3.2's leaks Φ(−√N) and
§12.1's foreign-assignment probabilities recompute to the
printed digits at every printed setting.

## Registry

- Before: 2,676 scrolls, sha256 01d73e96… — **with a drift
  found first-hand at the entering extraction**: the live
  book had been rebuilt after the p115 drawing without its
  §4 lists being regenerated, so its printed drawing (True
  693 [455/238], Unknown 1,974 [1,785/98/89/2]) disagreed
  with its own scroll texts (extracted: True 692 [454/238],
  Unknown 1,975 [1,788/97/88/2]) at Chapter 50's scrolls
  and concepts 1.2.458–1.2.464. Filing counts were drawn
  from the live bytes; the split's arithmetic stands on
  the extracted figures, and the discrepancy is recorded
  in PREREGISTERED-SPLIT.md and in 1.5.3's tally scroll.
- After: **2,702 scrolls, sha256
  2f4bbb50d820cc7969676862956c7e4aa3146b6bade4c8ef4f378f59b28c244e**
  — True 694 (454 stipulated / 240 verified), False 2,
  Unknown 1,999 (1,810 attributed / 98 open / 89 synthesis /
  2 estimate), Fiction 7. The candidate extraction printed
  exactly the pre-registered counts on every line: **the
  split is EXACT**. This filing's §4 regeneration also
  restored the book's internal consistency at the drift
  coordinates.
- Singular audit: the filing's new names (Tuan, Hiep,
  Diakonikolas, Kane, Mehler, and the cited line) were
  added to singular-names.txt. The checker's residual over
  the whole book's prose is the standing ordinary-English
  and math-token class every filing carries; no coinage of
  this house was introduced unregistered. Stated plainly
  rather than smoothed to a zero the checker does not
  produce on prose.

## Score (by script only — score_p111.py)

- **NI actual 0.0138** (17/1231) vs sealed 0.0090 [0.006,
  0.013]: **|NI error| 0.0048; the interval does NOT cover**
  (the actual stands 0.0008 above its top).
- **Count: signed +6, absolute 6; the interval [7,16] does
  NOT cover** (17, one above its top).
- Revised 0 = 0 (hit). **Axis Brier 0.0025** (p = 0.05,
  actual NO). Links errors: internal +7, cross-cluster 0.
  Questions opened 4 (sealed 3), closed 0.
- **Sensitivity filing** (mandatory — §3 left grain
  choices): folding the rational taper into the conformal
  and the two complement concepts into one gives 15 new,
  NI 0.0122, |NI error| 0.0032, count error 4 — **both
  intervals cover** under the coarser grain.
- Nulls on this paper: NI errors N1 0.0362, N2 0.0262,
  N3 0.0328 (the skim beats all three); count errors
  N1 46.89, N2 4.47 (**N2 beats the skim's 6**), N3 7.83;
  axis Briers N1 0.0025, N2 0.0014, N3 0.0278. N3 basis:
  same-cluster (O) mean over the paired log, Papers 010,
  012, 013, 018, 024, 026 (n = 6).
- Rolling-10 |NI error|: **0.0085 → 0.0073**.
- **Where the estimate was wrong**: grain, not distance.
  The skim priced three arcs (recovery, learner,
  complements) at eleven concepts; the paper's own joints
  — two tapers spent apart, the leak variance spent apart
  from its cover, the complements splitting in two, the
  noisy-response corollary and the 1-D exact order standing
  apart from the uniform rate — each carried a concept
  under the filing rules. The internal-link density was
  under-read the same way (+7, as at Paper 109), and the
  paper names four open problems where the skim counted
  three (the exponent C is a fourth). The Oracle holds at
  62% [55,70] — ledger bookkeeping only, no gate moved.

## TLUF (EV-1)

House order: harness, then check, then preserve, on
ni-knight. Binary re-verified first-hand: sha256
504faacb… (562,120 B), matching the register's EV-1.
- Harness (moat-prep check p116.check): first run 23 PASS /
  2 FAIL — two `present` phrases did not occur under the
  extraction's math spacing; phrases repaired to the held
  text's own words and the harness re-run entire: **25
  PASS, 0 FAIL**. The first run stands in the record.
- **check: ACCURATE**, assumptions: none.
- **preserve: NOT ACCURATE, 14 violations** — every one at
  the entering book's drift coordinates (Chapter 50's
  scrolls 50.1.2–50.1.5, 50.2.1, 50.2.2, 50.3.1; concepts
  1.2.458–1.2.464), none at this filing's 26 additions.
  The mechanism is the stale §4 identified above: the
  solver read the entering book's printed standings
  against this filing's regenerated lists and saw apparent
  transitions and silent rewrites where the book's own
  scroll texts had already moved. Recorded in the
  attestation appended to
  ~/workspace/tluf-solver/ATTESTATIONS.md under EV-1; the
  register keeps failures, and this one is the entering
  state's, surfaced — not caused — by this filing.

## Phextura shadow

Base-sync against the pre-ingestion canonical state
(conversion of before.phext): **0 added / 14 changed /
0 removed** — the same 14 drift coordinates, reported as
they fell. The filing was then absorbed as a native
transaction (26 inserts / 29 replaces / 0 removes — the
29 includes the 14 drift scrolls; 23 keys minted; 1
bibliography insert), the derived collections regenerated,
and **validate.py is GREEN** (validate_run_p116.txt:
content_bad [], char accounting exact at 275,184, L1/L2
dangling 0, checksum ba729d68b97a8976a65de2a68d7ad1f2
recomputed equal). Replay-vs-conversion compared_diff:
2 scrolls, both the Chapter 50 bibliography reclassification
in the derived collections (the converter's bibentry:
paper-032 against the shadow's historical bibentry:
chapter-50) — the same drift, in derived form. NI from the
transaction log is 0.0162 (it counts the drift replaces at
half weight) against the canonical 17/1231 = 0.0138, which
stands. Conversions and validation ran under a scratch
venv's xxhash (this VM's system python lacks the module);
the converter and validator are the house's own, unmodified.

## Mastery

Entry 102 (the process journal: the choosing from the live
listings, what the skim foresaw, what the reading changed,
what integration did to the model, where the prediction
failed and why) built from the per-pass pre-source chain
(mastery-source.pre111.json, 102 entries; the canonical
~/workspace/phext/mastery-source.json stands stale at 61
entries and was not trusted — the p114 chain is the
operative source), published via push_tree.py ONLY to
wbic16/agi@exo, commit
**ac2bfd35af8f78ad9f79234c4471eb1dfdd371ab** (parented on
Paper 109's c1308738…, force disabled), remote blob
verified byte-identical by sha256 (e09e96a6…).

## Paper 112 re-slot

The blocked ePrint ingestion (Liu/Zhang/Ren, ePrint
2026/3020) re-slots in p112/BLOCKED.md: **Paper 112 /
Chapter 128, concepts from 1.2.1232, questions from Q496,
author check #118, mastery entry 103**, with post-filing
figures (registry 2,702, concepts 1,231, sha 2f4bbb50…).
Its fetch block is unchanged.

## Lean

**No Lean leg was run. LEAN IS BANNED (Will, 2026-11-29):
no Lean builds, artifacts, clones, or resource consumption
of any kind.** The Paper 109 commit's owned gap about a
pending Lean verdict is moot under the ban.

## Owned items / notes

- The integrate's first run failed on the chapter-tail
  anchor (126.3.1's heading is "the filtering and
  window-methods literature", not the FDR form carried
  over from p114's script); the builder was never written
  by the failed run (hash re-verified before the successful
  run). A double comma at the chapter append — the same
  defect p114 hit — was caught by the build's SyntaxError
  and repaired in the builder directly; the final build is
  clean at 2,702 scrolls.
- The AFTER-record append to predictions.jsonl failed on
  its first attempt (two key names read from the wrong
  level of score_p111_output.json) after the quest-log
  commit 2c68d21 had already been made under a message
  anticipating it; the append itself landed in the
  follow-up commit 853d36e, and 2c68d21's message stands
  corrected by it in the log. Commit 2c68d21 also swept in
  pre-existing uncommitted working-tree changes
  (p112/BLOCKED.md, p113/after.phext) via `git add -A`;
  recorded here rather than rewritten.
- The entering book's §4 drift (above) is the filing's one
  entering-state surprise: the coordinator's brief carried
  the printed drawing; the live bytes carried another. All
  filing arithmetic stands on the extracted figures.
- Pass #57 stands due at Paper 130 or 1,240 concepts. Not
  run. The next paper is Paper 112; questions stand open
  at Q495.
