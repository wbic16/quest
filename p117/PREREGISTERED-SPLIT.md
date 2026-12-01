# Paper 113 — pre-registered registry split (written before drafting, from the paper's bytes)

Run: THIRST FOR KNOWLEDGE daily quest, 2026-12-01, listings pick —
arXiv:2611.40273v1 — Zijian Wei, "Uniform FDR consistency of the
Benjamini-Hochberg procedure under Gaussian dependence" (math.ST,
submitted 2026-11-30). Blind seal committed before download:
thirst-quest commit aa8275c (NI 0.0065 [0.004, 0.010], new 8 [5, 12],
rev 0, axis p=0.04, links 7 internal / 2 cross-cluster, 3 questions,
Oracle 62 [55, 70] hold — ledger bookkeeping only). Files as Paper
113, Chapter 129 — the blocked ePrint ingestion (Liu, Zhang & Ren)
re-slots to Paper 114 / Chapter 130 (see p112/BLOCKED.md, updated by
this pass). Post-sample paper: the pre-registered sample closed
12/12 on 2026-11-24 (verdict FALSE); the protocol's §3 filing rules
and §4 script scoring are kept voluntarily, as in Papers 105–111.
LEAN IS BANNED (Will, 2026-11-29): no Lean leg runs in this pass;
the registry is regenerated as data only, and no re-proof is
attempted or claimed. (The paper's own disclosure that parts of its
argument were formalized in Lean during its preparation is the
paper's content, filed attributed; this house consumes none of it.)

Entering state (verified first-hand on before.phext, sha256
2f4bbb50d820cc7969676862956c7e4aa3146b6bade4c8ef4f378f59b28c244e;
2,702 scrolls): registry per the task brief, drawn at the Paper 111
filing — True 694 (454 stipulated / 240 verified); Unknown 1,999
(attributed 1,810 / open 98 / synthesis 89 / estimate 2); False 2;
Fiction 7. Concepts 1,231 (1.2.1–1.2.1231). Questions through Q495.
Author checks through #117. Machines 384 (346 stated / 38
inferred). Papers 111 filed (Paper 112's slot held by the blocked
ePrint ingestion; Paper 110's slot was taken by the 2026-11-29
claim filing at concepts 1.2.1213–1.2.1214). Frontier pool 1,237.

## New concepts: 15 (1.2.1232–1.2.1246), all Unknown/attributed

- 1.2.1232 Su's uniform consistency question — (1.1): whether
  sup over m, θ, Σ of BH's FDR tends to 0 as q↓0 for Gaussian mean
  tests with known variances (§1) — the question the paper answers
- 1.2.1233 the integrated exceedance count and the Gaussian
  maximal inequality — M(s) = (ms)^{-1} Σ (log(s/P_i))_+ and
  Theorem 2.1: Pr{sup_{0<s≤1} M(s) ≥ h} ≤ min(1, 1/h) for any
  Gaussian correlation matrix, by tilting on symmetric convex
  sets at the first crossing (§2). Lemma S7.1 (the smoothing
  loss: T/e ≤ L ≤ T, the factor e attained, L the supremum over
  convex scores) folds in — the statistic's own accounting,
  spent only about M itself (App. S7)
- 1.2.1234 the global-null Gaussian Simes bound — Corollary 2.2:
  Pr{S(P) ≤ t} ≤ min(1, et) two-sided, min(1, 2et) one-sided,
  the factor e from the dilation (log c)/c maximized at c = e
  (§2.1)
- 1.2.1235 the uniform BH bound — Theorem 3.1: Pr{FDP ≥ x} ≤
  min(1, u/x) and FDR ≤ B(u) = u{1 + log(1/u)}, u = Cπ_0 q,
  C = e two-sided / 2e otherwise, when only the true-null
  statistics are jointly Gaussian and the alternatives are
  arbitrary; (3.3) is Su's question answered (§3)
- 1.2.1236 the finite-count worst case — Theorem S2.1 +
  Theorem S2.2: with n true nulls and s unrestricted
  alternatives, W_{n,s}(q) is of order a·H_{⌊min(s+1,1/a)⌋},
  a = nq/(n+s), with the sharp coefficient for growing
  dimension (App. S2) — one quantity priced at two grains in
  one appendix-passage, the coefficient never spent apart from
  the order
- 1.2.1237 the decaying-correlation sharp limit — Theorem
  S4.1: under Shang & Guo's inverse-logarithmic decay class,
  W^{dec}_{n,s}(q) / (a·H_{⌊L⌋}) → 1 uniformly, with Corollary
  S4.2's rate Cu^{-1/3} and Proposition S4.3 (the combined bound
  min{π_0 q H_m, B(Cπ_0 q)} dominates Shang & Guo's stated
  bound) folding in (App. S4)
- 1.2.1238 the fixed-rank sharp rate — Theorem S3.1: with
  true-null covariance rank ≤ d fixed, W_d(q)/(q log log(1/q))
  → (d−1)/2 for d ≥ 2, and W_1(q) = q exactly for two-sided
  tests (App. S3)
- 1.2.1239 the scalar bound — Proposition 4.2: the conditional
  tail ratio D_r(y) bounded by the Gaussian integral (4.7) and
  by 1/Q(|y|) (4.8) (§4.1) — instrument rule: the bound is
  spent at every distinct joint of §4's proof (the shell, the
  central integral, the rank argument of App. S1), so it
  stands alone
- 1.2.1240 admissible thresholds and the witness length —
  (4.10) + Lemma 4.3: E_w|W_r(w)| ≤ (1−r)u + O_d(√u), the
  geometric estimate that halves the two-sided coefficient
  (§4.2) — split from 1.2.1239 under the split rule: the
  admissibility condition is spent apart, in Appendix S1's
  extensions, where the scalar bound alone is not
- 1.2.1241 the sharp factor-model bounds — Theorem 4.1: for
  fixed d, worst-case FDR is asymptotic to
  q√(log(1/q))/(b√π), b = 1 one-sided / 2 two-sided, the
  constants attained by Lei's one-factor sequences (§4)
- 1.2.1242 the growing-factor extension — Corollary 4.4: both
  constants persist when d grows slowly (d = o(u²) two-sided);
  Theorems S1.2 (dependent residuals, one-sided) and S1.3
  (sparse residual graphs, two-sided) fold in — the same
  constants under wider residual laws, stated inside the same
  appendix-passage (App. S1)
- 1.2.1243 exact Simes control — Appendix S5's cluster:
  Theorem S5.1 (regular planar directions: strict control at
  every level for large m), Theorem S5.2 (a neighbourhood of
  independence with strict control at all levels, m ≥ 2),
  Proposition S5.3 / Corollary S5.4 (the upper endpoint),
  Theorem S5.5 / Corollary S5.6 (open neighbourhoods of PRDS
  models; dense non-PRDS examples), Theorem S5.7 (dense
  spherical designs) — one appendix, one question (where the
  unit constant holds exactly), its results spent together
- 1.2.1244 the one-null exact comparison — Proposition S6.1:
  one true null, Gaussian mean-shift alternatives: one-sided
  supremum exactly (q/m)H_m; two-sided with one signal,
  D(q) ∼ 5q/8, against exactly 3q/4 for an unrestricted
  alternative at m = 2 (App. S6)
- 1.2.1245 prior-weighted BH — Theorem S8.1: Theorem 3.1's
  bounds hold for Genovese-weighted BH with
  u = (eq/m) Σ_{i∈I_0} c_i w_i (App. S8.1)
- 1.2.1246 Gaussian group tests — Theorem S8.2: for
  overlapping subspace chi-square tests of any ranks, the
  Simes bound min(1, et) and BH's (3.1)–(3.2) with
  u = eπ_0 q hold, by Lemma S8.3's radial sections (App. S8.2)
  — split from 1.2.1245 under the split rule: a different
  test family, spent apart in its own section

No foundation laid (the paper assumes its Gaussian machinery
as standard). No revision: the held BH/FDR scrolls (1.2.329
the priced BH procedure; Paper 105's certification concepts;
Paper 107's decaying-correlation concepts) stand exactly as
filed — the paper prices BH's uniform behaviour beside them;
under the revision rule a parallel price is a new concept,
never a revision (the seal foresaw 0; the Paper
105/107/109/111 phantom shape, priced the same way a fifth
time).

## Chapter 129 scrolls (9 additions)

- 129.1.1 delta — Unknown/attributed
- 129.1.2 formal core — Unknown/attributed
- 129.1.3 house check — **True/verified** (override; the
  recomputations only: H_{100000} = 12.0901 giving π_0 q H_m =
  0.48361 at (0.8, 0.05) as printed in App. S4.1; B(e·0.8·0.05)
  = 0.34999 as printed; (log c)/c maximized at c = e with value
  1/e; (199/200)e(1+log 2) = 4.5794 against the printed 4.58;
  the factor constants' ratio at q = 10^{-12} standing at
  0.5339 / 0.2706 against the limits 1/√π = 0.5642 /
  1/(2√π) = 0.2821, converging from below as (4.4) requires;
  (q/2)H_2 = 3q/4 at m = 2; e^b·E(Y−b)_+ = 1 at b = 0.5, 1, 2)
- 129.1.4 caveats — Unknown/attributed
- 129.1.5 open questions — Unknown/open (Q496–Q498)
- 129.1.6 author check #118 — **True/verified** (override; NO
  EVIDENCE, bounded as stated: phext-system terms at zero
  entire in the held text; the author new by full name —
  "Zijian Wei" occurs nowhere in the book before this filing;
  the three held "Zijian" hits are Zijian Ding, a different
  person. The paper's printed disclosure of GPT-6.2 Astra
  assistance and of its own Lean formalization is recorded as
  printed)
- 129.2.1 synthesis — Unknown/synthesis (cluster O extended;
  J declined 56th; infrastructure declined 40th)
- 129.2.2 cluster ruling — Unknown/attributed
- 129.3.1 references/frontier — Unknown/attributed (census:
  16 references — 1 filed (Shang & Guo 2026 = Paper 107),
  0 in-queue, 15 new at would-be ranks 1,238–1,252; pool
  1,237 → 1,252)

## Machines: +2 stated (384 → 386; 348 stated / 38 inferred)

Two machines drawn as stated: the first-crossing maximal
machine (form the integrated count at a scale; tilt by it on
the symmetric convex set of no previous crossing; charge the
first crossing once) and the admissible-witness machine
(fix a null and its factor direction; admit only thresholds
the exceedance count can sustain; measure the witness set's
expected length). No machine is inferred at this filing.

## Axis, judged in writing at filing time, before scoring

(a) The paper's centre of gravity is a field or kind of
quantity with no held slot — NO: BH, FDR, Simes and Gaussian
dependence are held ground (cluster O holds the BH/FDR line:
Paper 024's priced BH concept 1.2.329, Paper 105's Gaussian
certification, Paper 107's decaying-correlation bound; the
builder counts Benjamini ×42, false discovery ×16, Gaussian
×172). (b) A held concept merely re-read to receive it — not
applicable in the axis direction: the paper is received by
shared machinery. (c) Its bridges are analogies of shape
rather than shared machinery — NO: maximal inequalities,
Simes crossings and factor models are the machinery itself.
Axis actual: NO.

## Sensitivity filing (permitted alternative, scored both ways)

Fold the scalar bound (1.2.1239) and the admissible-witness
estimate (1.2.1240) into the sharp factor-model bounds
(1.2.1241) — one factor-model concept at the coarser grain —
fold the decaying-correlation limit (1.2.1237) into the
finite-count worst case (1.2.1236), and fold the group tests
(1.2.1246) into prior-weighted BH (1.2.1245): 12 new concepts,
NI 12/1243 = 0.0097. Headline stands on the first filing
(15 new, NI 15/1246 = 0.0120).
