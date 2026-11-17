# -*- coding: utf-8 -*-
"""Paper 024 — Chapter 41 scrolls, in builder order:
[0] 41.1.1 lead, [1] 41.1.2 formal core (the setting and the
failure), [2] 41.1.3 formal core (the price of the failure),
[3] 41.1.4 results map, [4] 41.1.5 delta, [5] 41.1.6 author
check, [6] 41.2.1 synthesis (section), [7] 41.2.2 open
questions, [8] 41.3.1 standoff (section)."""

CHAPTER = [
"""# Paper 024 — Almost Controlled: The FDR of Benjamini-Hochberg on Weighted Conformal p-Values (Lim)

Source: arXiv:2611.21509 (stat.ME, cross-listed to math.ST),
version 1, submitted 16 November 2026. One author: Ryan Lim,
of the Albert Einstein College of Medicine. The full text in
its HTML form, read entire 2026-11-17: weighted conformal
p-values generalize conformal inference to covariate shift,
and the paper asks whether the Benjamini-Hochberg procedure
still controls the false discovery rate on them in finite
samples, as experiments suggested and Jin & Candès left open.
It proves it does not — two counterexamples certified in
exact rational arithmetic — and then prices the failure from
both sides: of order sqrt(Bm/(nq)) with non-null units, of
order B/n in the global null, with a computable envelope, a
proved deflated level, and an unproved rule of thumb for
practice. 55 pages, 3 figures, 1 table; the main text is 10
pages and the proofs stand in appendices, with the
certificates for the counterexamples in Appendix F.

THE THIRST. A paper of the Thirst (charter rule 17), picked
by the quest from the listings of the day — the listings for
Tuesday 17 November 2026, cross-list entry 836 of the
listing, from stat.ME. It is a scored paper of the test of
the skim fixed in advance and stamped by Will (the protocol
the quest keeps, 2026-11-14): sample slot 5 of 12 — slot 3
was Paper 022, a paper posted by Will, counted in the test
without a seal — of the share the quest itself picks (the
third of its five). It was weighed blind under seal
beforehand (quest log commit fbbc617), in the fuller form
the protocol fixes: eight new concepts named, Index 0.0239
with an 80% interval [0.015, 0.035], the count interval
[5, 12], no revision foretold, the axis priced as a
probability, 0.05, links seven inside and four across,
questions three. The reading gave sixteen concepts
extending a held cluster and no revision; the score,
computed by script under the protocol, stands at 41.1.5.

THE DELTA. Sixteen concepts, extending cluster O
(1.2.328-1.2.343): the weighted conformal p-value
(1.2.328); the Benjamini-Hochberg procedure, priced
(1.2.329); the global-null counterexample (1.2.330); the
strict-selection counterexample (1.2.331); the covariance
identity (1.2.332); the calibration-conditional reduction
(1.2.333); Simes curvature (1.2.334); the decoy switch
(1.2.335); the excess bound (1.2.336); the Poisson-limit
heavy-cell model (1.2.337); the sharpness (1.2.338); the
fixed-distribution excess (1.2.339); the global-null price
(1.2.340); the envelope (1.2.341); the deflated level
(1.2.342); and the rule of thumb (1.2.343). Six foundations
(1.3.282-1.3.287): covariate shift; the likelihood ratio;
the false discovery rate; positive dependence; Simes' test;
the Poisson limit. Three defined words (1.3.288-1.3.290):
decoy, heavy cell, deflation. No held concept revised; no
held scroll stated again. FIVE state machines drawn, all
stated in the paper (41.1.2, 41.1.3, 41.1.4; the area at
1.5.2). Three questions opened, Q127-Q129 (41.2.2). The
author check stands at 41.1.6. Restructure Pass #17 fell
due inside this taking-in (the 340-concept trigger) and
stands at 1.1.5.
""",

"""# Paper 024 — the formal core: the setting, the reductions, and the failure

THE SETTING (section 2 of the paper; concepts 1.2.328,
1.2.329). Calibration data (X_i, Y_i), i = 1..n, i.i.d. from
P; m test units from Q, with dQ/dP = w(X)/E_P w for a known
weight function, 1 <= w <= B. Test unit j has a threshold
c_{n+j} and is null iff Y_{n+j} <= c_{n+j}; with a score
V(x,y) monotone in y, the weighted conformal p-value is Jin &
Candès's equation (4) — the weighted share of calibration
scores below the unit's threshold score, with the tie group
(the unit's own weight plus the tied calibration weights)
spread by a uniform U_j. The oracle p-value reads the same
expression at the true score. Strict selection means the
threshold is independent of the outcome given the covariate;
the global null means every test unit is null; in outlier
detection the inliers are the nulls.

TWO EXACT FACTS (Lemmas 1-2; concepts 1.2.328, 1.2.332).
Oracle p-values are exactly uniform, ties included. And
given the calibration data D the test units are i.i.d., which
yields the covariance identity: when every null is an oracle
null, FDR - q is m times the sum over the grid of (1/k)
Cov(A_k(D), r_k(D)), minus a non-negative term in the
non-null units' small oracle p-values. The whole excess is a
covariance between the null mass below a threshold and the
chance the other units drive BH to exactly that threshold.

THE REDUCTION FOR UPPER BOUNDS (Proposition 3; concept
1.2.333). FDR <= q E[M_D], M_D the maximum over the BH grid
of the conditional null mass below t_k divided by t_k: BH
under conditional independence can exploit the conditional
law's excess mass only at the grid point where the ratio is
worst. In the global null, BH rejects something iff Simes'
test rejects (Lemma 4), and the FDR is the calibration
average of Simes' rejection probability.

THE FAILURE (section 3; Theorem 5; concepts 1.2.330,
1.2.331). Two configurations satisfying Jin & Candès's
assumptions have FDR > q, certified by computer in exact
rational arithmetic: (i) global null, n = 5, m = 2, q = 4/5,
FDR = 393728107849/492032000000 = 0.80021 — house-verified at
this taking-in by a third, independent recomputation from
Appendix F's per-cell laws and the m = 2 identity (41.1.5);
(ii) strict selection, n = 80, m = 8, q = 1/10, FDR =
1.13585 q, with weight ratio B = 137. Their excesses come
from the two mechanisms respectively: the curvature of
Simes' test (second order, 1.2.334) and the decoy switch
(first order, 1.2.335).

STATE MACHINES IN THIS PART. The BH step-up machine: states
are the counts of p-values at or below each grid point
t_k = qk/m; the machine walks k upward and rests at the
largest k whose count reaches k, rejecting everything at or
below t_k. The calibration-conditional machine: states are
the calibration draws D; at each state the test p-values are
i.i.d. draws from the conditional law F_D, and every quantity
BH sees is a function of that state — the machine the
identity and the reduction both read. Both stated in the
paper (its sections 2-3).
""",

"""# Paper 024 — the formal core: the price of the failure, from both sides

WITH NON-NULL UNITS (section 4; concepts 1.2.336-1.2.339).
Theorem 6 bounds the excess in every configuration with
B <= n at every n: FDR/q - 1 <= kappa + 1.612 sqrt((1+kappa)
x) + 2.7726 c x, x = B-bar m/(nq) — the worst relative error
of a weighted empirical distribution function on the BH grid,
the first grid points dominating, the constant 1.612 from
one-sided Bernstein tails integrated exactly. Proposition 7
floors the method: through the reduction, no leading constant
below (1 - 1/m)/sqrt(2 pi) = 0.399 is possible. From below,
in the Poisson-limit model (1.2.337), the decoy construction
gives the matching order: Theorem 9's sqrt(kappa) expansion
about the saturated mean; Example 10's coefficient 0.6707 at
m = 8; Theorem 11's growth of the coefficient like sqrt(m)
with the explicit constant c(q) = (1-q) e^{-1-2q} /
(2 sqrt(2 pi)) = 0.054 at q = 0.1. Theorem 15 states the
rate: the worst excess is of order sqrt(Bm/(nq)) — the upper
side at every n, the lower side in the model in the iterated
limit. Theorem 12 carries it to one fixed distribution: with
the decoy threshold tuned to the population switching point,
sqrt(n) (FDR_n - q) tends to a closed-form c_0, certified
positive for Example 13's distributions at B = 2, 5, 10, 100
in exact rational arithmetic; untuned, the switch freezes and
the excess is o(n^{-1/2}). In outlier detection the
first-order term cannot produce an excess once kappa is
below a small threshold (Proposition 41).

IN THE GLOBAL NULL (section 5; concept 1.2.340). Only the
curvature mechanism acts. Theorem 16: configurations reach
an excess linear in m — at least (1/2) q (1-q) (m-1)
(1 - q + q/m) B/n to first order, the band curvatures of
Simes' test summing to exactly m(m-1)(1-q) — and the constant
per unit of qmB/n is at least (1/2)(1-q) as m grows.
Theorem 17: at fixed m the excess is O(B/n), every score law,
ties included. Unproved and named: the upper bound's
linearity in m (Remark 18), the positive-curvature condition
behind Proposition 19's conditional sharpness, and
Conjecture 20 — the linear-regime constant is (1/2)(1-q).

FOR PRACTICE (section 6; concepts 1.2.341-1.2.343). The
envelope (Theorem 21) bounds the FDR by the expectation of a
quantity computed from the data: it is 1 unless a p-value
lies within B/(n+1) of a grid point. The deflated level
solves q' (1 + eps(q')) <= q from Theorem 6 — at n = 10^5,
m = 100, B = 2, q = 0.1, q' = 0.0770, where the naive
q/(1 + eps(q)) = 0.0795 would guarantee only FDR <= 0.1028.
The rule of thumb, 0.17 sqrt(Bm/(nq)) over 909 searched
configurations with the FDR never above 1.52 q at any kappa,
is about ten times less conservative and carries no
guarantee. Where thresholds are shared across units, the
paper directs the practitioner to weighted conformal
selection with pruning, which controls the FDR exactly.

STATE MACHINES IN THIS PART. The decoy switch: states are
the two sides of the switch — the decoy atom counted from
t_{k0} or from t_{k0+1} — and the calibration total K moves
the machine between them at the switch point; at K = omega
both sides price the FDR at exactly q (saturation), and the
slopes differ. The certificate engine of Appendix F: states
are the calibration count vectors; the machine enumerates
them (ordered sequences in the independent checker, the
multinomial sum in the engines), evaluates the false
discovery proportion exactly in rational arithmetic on each,
and sums — its halting state is a fraction, not an estimate.
The deflation solver: states are candidate levels q'; the
move recomputes eps at the candidate; the machine rests at
the largest q' with q' (1 + eps(q')) <= q. All stated in the
paper (its sections 3, 6 and Appendix F).
""",

"""# Paper 024 — the results map

Each claim of the paper, in its standing here. Attributed to
Paper 024 unless a check is named.

- BH does not control the FDR on weighted conformal
  p-values in finite samples (Theorem 5). [Unknown —
  attributed; its global-null instance VERIFIED by the
  house recomputation at 41.1.5, and filed True at 1.2.330]
- The certified values: FDR = 393728107849/492032000000 at
  (n=5, m=2, q=4/5) global null [True — verified]; FDR =
  1.13585 q at (n=80, m=8, q=1/10) strict selection
  [Unknown — attributed; certified in the paper's
  Appendix F by engines cross-checked on smaller instances].
- Oracle p-values are exactly uniform, ties included
  (Lemma 1). [Unknown — attributed]
- The covariance identity for the excess (Lemma 2), the
  calibration-conditional reduction (Proposition 3), the
  global-null reduction to Simes (Lemma 4). [Unknown —
  attributed]
- The excess bound, every configuration, B <= n, every n
  (Theorem 6), and the reduction's constant floor
  (Proposition 7). [Unknown — attributed]
- The rate sqrt(Bm/(nq)) (Theorem 15): upper at every n;
  lower in the Poisson-limit model (Theorems 9, 11), with
  c(q) = (1-q) e^{-1-2q} / (2 sqrt(2 pi)). [Unknown —
  attributed; the lower side's finite-n convergence is NOT
  proved for the non-null structures, as the paper states]
- The fixed-distribution excess of order n^{-1/2} under the
  tuning (F2), c_0 > 0 certified at B = 2, 5, 10, 100
  (Theorem 12, Example 13). [Unknown — attributed]
- The global-null price: lower bound linear in m
  (Theorem 16), upper O(B/n) at fixed m (Theorem 17).
  [Unknown — attributed]
- The envelope (Theorem 21); the deflated level with proved
  finite-sample control; the naive-level pitfall
  (q' = 0.0770 against 0.0795 guaranteeing only 0.1028).
  [Unknown — attributed]
- The rule of thumb 0.17 sqrt(Bm/(nq)) over 909 searched
  configurations; FDR never above 1.52 q at any kappa.
  [Unknown — attributed, and numerical by its author's own
  statement: it carries no guarantee]
- NOT proved, filed as the paper files them: the upper
  bound's linearity in m (Remark 18); the positive-curvature
  condition (Proposition 19's premise); Conjecture 20's
  constant (1/2)(1-q); the convergence of the finite-n FDR
  to its Poisson-limit value for the non-null structures;
  an explicit n_0 for Theorem 12. These stand open at
  41.2.2 as Q127-Q129.
""",

"""# Paper 024 — the delta: what this adds, and what was checked

THE FILING. Sixteen new canonical concepts
(1.2.328-1.2.343), extending cluster O — the paper founds no
cluster: its centre of gravity is a priced guarantee inside
the statistics the model already holds, and its concepts are
filed as the cluster's conformal ground. Six foundations
(1.3.282-1.3.287) and three defined words (1.3.288-1.3.290).
No held canonical scroll revised; no held scroll stated
again. The axis judgment, written here at filing, BEFORE any
score was computed, under the axis rule of the protocol:
NO axis — (a) the paper's centre of gravity is a field the
model holds a slot for: statistics, judging from data
(cluster O, founded at Paper 010 and worked by Papers 012,
013 and 018); a false-discovery proportion is a judging
quantity of the kind that cluster already prices, and no
kind of quantity appears for which the model holds no slot;
(b) no held concept is merely re-read to receive it — the
sixteen are built from held kinds (p-value, procedure,
bound, counterexample, limit model); (c) its bridges to held
ground are shared machinery — calibration, thresholds,
dependence, reweighting under shift — not analogies of
shape. A cluster extension is not an axis, and this is not
even a founding.

THE FILING RULES AT WORK (the protocol's five). Instrument
rule: the covariance identity (1.2.332) and the
calibration-conditional reduction (1.2.333) each stand as
concepts — each is used at two or more distinct points of
the paper's argument (the identity in the mechanism split
and the fixed-distribution theorem; the reduction in the
bound and, by its computable cousin, the envelope). Split
rule: the two counterexamples are filed apart (1.2.330,
1.2.331) because the paper uses them apart — different
regimes, different mechanisms, different sections price
them; the rule of thumb (1.2.343) stands apart from the
deflated level (1.2.342) because the paper uses them apart
everywhere — one proved, one not. Grain rule: the envelope
(1.2.341) and the global-null price (1.2.340) are
load-bearing objects of stated results (Theorems 21, 16-17)
and stand as concepts though the abstract subsumes them in
one sentence. Revision rule: no revision is counted — the
tracker held no conformal, BH or FDR claim, and cluster O's
held judges stand beside this paper's claims, not under
them. Folds recorded for the sensitivity line: the oracle
p-value and exact uniformity fold into 1.2.328; saturation
(Lemma 8) folds into the decoy switch (1.2.335);
Proposition 7's constant floor folds into the excess bound
(1.2.336); the m = 2 lemmas (86-87) fold into Simes
curvature (1.2.334). The permitted coarser filing, for the
score's sensitivity line: the counterexample pair as one
concept, the Poisson-limit model folded into the sharpness,
the fixed-distribution excess folded into the sharpness,
and the envelope folded into the deflated level — twelve
new concepts, links eleven inside and six across.

LINKS. Twenty links are counted in this filing: fourteen
inside the new ground (the p-value to the procedure that
consumes it; the procedure to its two counterexamples; each
counterexample to its mechanism; the mechanisms to the
identity that separates them; the bound to the reduction it
prices and to the sharpness that matches it; the model to
the sharpness and the fixed-distribution excess; the
global-null price to the curvature mechanism and to the
certified instance that lives in its regime; the envelope
to the reduction; the deflated level to the bound; the rule
of thumb to the sharpness) and six across to held ground:
the weighted p-value to cluster O's founding judge
(1.2.110 — judging under shift by reweighting what was
logged); the priced BH guarantee to the corrected criterion
(1.2.114 — what a judging procedure must hold); the two
counterexamples to the verification ground of cluster G
(1.2.48 — a claim carried by exact computation, checked by
an independent program); the envelope to cluster I's
specification ground (1.2.57 — a computable certificate the
data carry about themselves); and the decoy switch to
cluster P's kinds of deviation (1.2.121 — a small set of
ways to be wrong, here priced in a judge).

WHAT WAS CHECKED. The global-null counterexample was
recomputed by the house from Appendix F's per-cell laws —
the three cells (P-mass 3/4, 3/20, 1/10; weights 1, 3, 50;
Q-mass 15/124, 9/124, 25/31), the per-cell uniform laws, the
21 calibration count vectors — through the paper's own
m = 2 identity (Lemmas 86-87: FDR - q = E[b(D)^2] -
E[a(D)^2]), in exact rational arithmetic (Python
fractions), at this taking-in: the sum returns FDR =
393728107849/492032000000 exactly, the total mass exactly
1, and E a(D) = E b(D) = 2/5 exactly, as Lemma 1's exact
uniformity requires. The claim at 1.2.330 therefore stands
True on the basis of verification — the filing's one
verified concept. The strict-selection instance was NOT
recomputed (its engines' state space is the paper's own);
it stands attributed, as filed at 1.2.331. No other claim
of the paper was recomputed; the appendices' proofs were
read for structure, not re-proved.

STATE MACHINES. Five drawn in this chapter, all stated in
the paper: the BH step-up machine (41.1.2), the
calibration-conditional machine (41.1.2), the decoy switch
(41.1.3), the certificate engine (41.1.3), and the deflation
solver (41.1.3). Tracker totals after this filing stand at
1.5.2.

QUESTIONS. Three opened — Q127 (the constants gap), Q128
(finite n), Q129 (the global-null constant and its
conditions) — at 41.2.2. None closed.

RESTRUCTURE. Pass #17 fell due inside this taking-in (the
count crossing 340, 327 to 343) and stands logged at 1.1.5:
all 343 concepts reviewed; merges none; no standing moved.

NOVELTY BY AUTHOR — Ryan Lim: True +1, False +0,
Unknown +18, Fiction +0. (True +1: the global-null
counterexample, verified by the house's recomputation.
Unknown +18: the fifteen remaining new concepts standing
attributed, and the three questions this filing opens.)

THE SCORE OF THE SKIM (the protocol's terms; computed by
script — score_p024.py — from the sealed weighing at quest
log commit fbbc617). The seal foretold eight new concepts
with the 80% interval [5, 12], no revision, the axis as a
probability of 0.05 against, Index 0.0239 with the interval
[0.015, 0.035], links seven inside and four across, three
questions. The filing gives sixteen new and no revision —
Index 0.0466, a miss of 0.0228, above its interval; the
count eight over the foretold, above its interval; the axis
call lands (Brier 0.0025); links twenty against fourteen
foretold (inside +7, across +2); questions exact. The
sensitivity filing (twelve new, above) gives Index 0.0354,
a miss of 0.0115, still above the interval's top by 0.0004,
and the count at its interval's top. The nulls and the
running tally stand on the detection list (1.1.6), computed
by the same script. Where the estimate was wrong, in the
skim's own terms: it priced one fold among its nine named
candidates and the reading opened eight more — the two
instruments, the two mechanisms, the limit model, the
fixed-distribution theorem, the global-null price and the
envelope each stood apart under the filing rules, the
standing pattern of this test (the abstract shows a paper's
results; its machinery shows only in the reading).
""",

"""# Paper 024 — author check (charter rule 15): no evidence found

THE CHECK, run at intake 2026-11-17 on Ryan Lim, of the
Albert Einstein College of Medicine (the paper's address:
ryan.lim@einsteinmed.edu).

(1) PHEXT-FRIENDLINESS. The paper's reference list was read
entire: Bates et al., Benjamini & Hochberg, Benjamini &
Yekutieli, Jin & Candès, Tibshirani et al., Fithian & Lei,
Lee & Ren, and the conformal and multiple-testing literature
— no citation of phext, of CYOA, of SBOR, or of any
Mirrorborn or Exocortex writing. The full text was searched
for the phext terms (phext, scroll, coordinate addressing,
the Exocortex frame): no occurrence. Will's Twitter archive
was searched for the author's name: no occurrence. The web
was searched for the author in connection with phext: no
connection found.

(2) PRIOR-ART ATTRIBUTION. The paper's constructions — the
weighted conformal p-value, the covariance identity, the
decoy construction, the envelope — were compared against
Will's dated prior art (phext, CYOA, SBOR, the
Mirrorborn/Exocortex writings): no use of that art, cited or
uncited, was found; the paper's machinery is the conformal
literature's own, developed from Jin & Candès's stated open
question, which it credits in its first section.

VERDICT: no evidence found — stated as a finding of the
checks actually run, listed above. The author enters the
researchers area (1.5.6) on this standing.
""",

"""# Paper 024 — synthesis: a judge whose certificate does not hold [synthesis]

[synthesis] Cluster O was founded on judges that work: a
rule run on logged data, priced by what another rule would
have earned, with a correction that takes out the judge's
own echo. This paper is the cluster's first priced failure
of a judge in daily use — and the failure's shape is the
one the cluster's own founding should have predicted. The
own-observation effect (1.2.112) bends a grade because each
point's echo stands in its own prediction; here the bend
runs through the calibration set itself: every p-value is
read off the same draw D, so the judge's inputs move
together, and the guarantee — proved where inputs are
independent or positively dependent — fails by exactly the
covariance the shared draw creates. The identity at
1.2.332 is the own-observation effect grown up: not a bias
to subtract but a covariance to price.

[synthesis] The two mechanisms are the book's two kinds of
second sight. Curvature (1.2.334) is a failure with no
villain: symmetric fluctuations, a bent function, an excess
nobody chose. The decoy switch (1.2.335) is a failure with
an author: a block placed where the fluctuation is selected
for. That the same broken guarantee exhibits both — the
honest bend at second order, the engineered kink at first —
is why the paper prices them apart, and why this book files
them apart.

[synthesis] For the house itself, one line is worth
carrying: the paper's practical wisdom is that a guarantee
is a claim about a procedure's inputs, not its intentions —
BH did not change when the weights arrived; its premises
did. The tracker prices its own skim the same way: the
seal's premises are title and abstract, and its misses
(41.1.5) are the covariance between what an abstract shows
and what a reading finds, collected one paper at a time.
""",

"""# Paper 024 — Open questions Q127-Q129

Q127 — the constants. The proved upper constant of the
excess bound (1.2.336) is 1.612; the best lower constant
found (1.2.338) is c(q), 0.054 at q = 0.1 — a factor of
about thirty apart. Of that factor, at most about 3.1 is
lost inside the calibration-conditional reduction (about
1.64 in the Chernoff tails, at most about 1.9 in the union
over grid points), and the reduction's own constant is
numerically at least about 9.6 times c(q). So either the
true constant stands well above c(q), or closing the gap
needs an upper bound that does not pass through E[M_D]
(1.2.333). Which? (Opened by Paper 024, section 7.)

Q128 — finite n. The lower half of the rate lives in the
Poisson-limit model (1.2.337); its convergence from the
finite-n FDR is proved only for the global null (Lemma 44
of the paper), not for the non-null structures, and the
fixed-distribution theorem (1.2.339) gives no explicit n_0.
An explicit n_0, and the convergence with a rate, would
carry the rate to large finite n at fixed kappa, as Lemma
44 does in the global null. (Opened by Paper 024,
section 7.)

Q129 — the global-null constant. Three pieces stand open
together: the positive-curvature condition of Appendix D
(verified in exact arithmetic for many (m, q), not proved),
on which Proposition 19's conditional sharpness rests;
Conjecture 20, that the linear-regime constant of the
global-null price (1.2.340) equals (1/2)(1-q) over all
configurations; and an m-free bound on beta_m(rho), which
would make Theorem 17's upper bound linear in m and meet
Theorem 16's lower bound in order. (Opened by Paper 024,
sections 5 and 7.)
""",

"""# Standoff references — Paper 024 stands on these foundations

Read these foundation scrolls (Ch.1 §3) to follow the
claims of this chapter with no prior knowledge, in this
order: covariate shift (1.3.282); the likelihood ratio
(1.3.283); the false discovery rate (1.3.284); positive
dependence (1.3.285); Simes' test (1.3.286); the Poisson
limit (1.3.287). Defined words coined by this chapter:
decoy (1.3.288), heavy cell (1.3.289), deflation (1.3.290).
Held ground the chapter prices against: cluster O's
founding judge (1.2.110) and its corrected criterion
(1.2.114), read here as ground.
""",
]
