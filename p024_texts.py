# -*- coding: utf-8 -*-
"""Paper 024 (arXiv:2611.21509, Lim) — canonical concepts
1.2.328-1.2.343 (cluster O extended), foundations 1.3.282-1.3.287,
defined words 1.3.288-1.3.290."""

CONCEPTS = [
"""Concept: The weighted conformal p-value
The paper's object. A conformal p-value ranks a test point's
score among the scores of a held-out calibration set; when the
test units are drawn from a covariate distribution Q that
differs from the calibration distribution P, the plain ranking
loses its guarantee, and the weighted form (Tibshirani et al.;
Jin & Candès) corrects for the shift (1.3.282) by reweighting
each calibration point by the likelihood ratio (1.3.283)
w(x) proportional to dQ/dP(x), with a randomized tie term: the
test unit's own weight and the weights of the calibration
points tied at its threshold score are spread by a uniform
U_j. Two tasks consume it: selection (which of m test units
clear a threshold) and outlier detection. Folded into this
concept, as its ground: the oracle p-value — the same
expression read at the unit's true score instead of its
threshold score — which is exactly uniform on [0,1], ties
included (Lemma 1 of the paper): given the multiset of the
n+1 points, the test point is each of them with probability
proportional to its weight, and the randomized weighted CDF
maps each tie group to an interval whose length is exactly
that group's probability, so the intervals tile [0,1]. A null
unit whose threshold equals its outcome (an oracle null) has
p_j = p*_j; every null unit has p_j >= p*_j. The weight ratio
B = max w / min w and kappa = B/n price every result of the
paper. The concept stands in cluster O beside the cluster's
founding judge (1.2.110): both judge under a shift by
reweighting what was logged — there by an importance weight
inside a walk, here by a likelihood ratio inside a ranking.
Source: Paper 024. NEW in Paper 024.""",

"""Concept: The Benjamini-Hochberg procedure, priced
The default tool the paper prices. BH at level q works on the
grid t_k = qk/m: it finds the largest k such that at least k
of the m p-values are at most t_k, and rejects exactly the
units at or below that grid point. Its guarantee — the false
discovery rate (1.3.284) held at or below q — is proved for
independent p-values and for positively dependent ones (PRDS,
1.3.285; Benjamini & Yekutieli), and under arbitrary dependence
only a deflated modification at q / sum_{k<=m} 1/k is proved.
For unweighted conformal p-values the guarantee is safe: those
p-values are positively dependent (Bates et al.; Jin &
Candès). The paper takes the procedure itself as an object
with a priced guarantee, and asks the question Jin & Candès
left open in print — whether the guarantee survives the
weights of 1.2.328, which may break the positive dependence
the proof stands on. Every later concept of this filing is a
price on this one: the failure (1.2.330, 1.2.331), its
mechanisms (1.2.334, 1.2.335), its size (1.2.336-1.2.340),
and its repairs (1.2.341-1.2.343).
Source: Paper 024. NEW in Paper 024.""",

"""Concept: The global-null counterexample — the guarantee fails, certified and verified
Theorem 5(i) of the paper: a configuration satisfying Jin &
Candès's assumptions in which every test unit is null, and
BH's false discovery rate exceeds its target. The instance is
small enough to be checked whole: n = 5 calibration points,
m = 2 test units, q = 4/5; three covariate cells with weights
1, 3 and 50 (ratio B = 50), the weight strictly decreasing in
the score, every p-value an oracle p-value. The FDR is a
finite sum of rational numbers, evaluated in exact rational
arithmetic with no floating point at any stage (Appendix F of
the paper): FDR = 393728107849/492032000000, about 0.80021,
against q = 0.8 — an excess of 102507849/492032000000, about
2.08 x 10^-4. The paper's own checker was validated against a
second, independently written program, and the two agree on
the same fraction. THE HOUSE CHECK: at this taking-in the
instance was recomputed a third time, from the per-cell laws
and the m = 2 identity of the paper's Lemmas 86-87 (FDR = q +
the calibration average of b(D)^2 - a(D)^2 over the 21 count
vectors), in exact rational arithmetic: the same fraction
returned, the total mass exactly 1, and the two means E a(D)
and E b(D) each exactly 2/5, as exact uniformity requires.
The claim therefore stands in this book as VERIFIED, not
attributed: a guarantee in daily use fails, on a configuration
small enough to hold in one hand. Its mechanism is the
second-order one (1.2.334); its regime is priced at 1.2.340.
Source: Paper 024. NEW in Paper 024.""",

"""Concept: The strict-selection counterexample — the failure at a working level
Theorem 5(ii) of the paper: the failure is not an artifact of
the tiny instance or the large level of 1.2.330. In strict
selection — the threshold independent of the outcome given the
covariate, the outcome genuinely random on the light covariate
— with n = 80, m = 8 and the working level q = 1/10, the FDR
is 1.13585 q, again an exact rational certified in Appendix F
by engines checked against an independent program on smaller
instances. The configuration: one light covariate of weight 1
and two heavy covariates, the weight ratio B = 137 exceeding
n = 80. Retuned for each n, the same shape gives FDR = 1.069 q,
1.103 q and 1.136 q at n = 20, 40 and 80 (Remark 88 of the
paper). Where 1.2.330 is the existence proof, this is the
practical one: at the level practitioners actually run, with
weights of the size covariate shift actually produces, plain
BH on weighted conformal p-values does not control the FDR in
finite samples. Its mechanism is the first-order one
(1.2.335); its size in general is priced at 1.2.336-1.2.339.
Source: Paper 024. NEW in Paper 024.""",

"""Concept: The covariance identity — the excess, exactly
Lemma 2 of the paper, the instrument of its fixed-distribution
analysis. Given the calibration data D, the test p-values are
independent, so all the dependence BH sees passes through D.
When every null unit is an oracle null, the excess is exactly
a weighted sum of covariances minus a non-negative term:
FDR - q = m sum_k (1/k) Cov(A_k(D), r_k(D)) - m sum_k (1/k)
eps_k E r_k(D), where A_k(D) is the conditional probability
that a given unit is null with p-value at most t_k, r_k(D) the
conditional probability that the other units drive BH to
exactly k rejections, and eps_k prices the non-null units with
small oracle p-values (in the paper's constructions, zero).
Read plainly: BH overshoots exactly when the null mass below a
threshold moves together with the chance that the other units
set that threshold. The identity is used at two or more
distinct points of the paper's argument — it separates the two
mechanisms (1.2.334, 1.2.335) and it carries the
fixed-distribution theorem (1.2.339) — so under the instrument
rule it stands as a concept of its own, not as a step inside
any one proof.
Source: Paper 024. NEW in Paper 024.""",

"""Concept: The calibration-conditional reduction — the excess as a worst ratio
Proposition 3 of the paper, the instrument of all its upper
bounds, cruder than the identity of 1.2.332 and needing no
oracle assumption. Conditionally on the calibration data D the
test p-values are independent, so BH behaves as under
independence except that a null's conditional law may put more
than t of its mass below t; BH can exploit that excess at
whichever grid point it is largest. Hence FDR <= q E[M_D],
where M_D is the maximum over the BH grid of F*_D(t_k)/t_k,
the conditional null mass below t_k divided by t_k itself.
The whole upper-bound programme of the paper is the pricing
of this one expectation: the excess bound (1.2.336) is a bound
on E[M_D] - 1, and the envelope (1.2.341) is its computable
cousin. The reduction has a floor of its own, priced at
1.2.336: no bound proved through it can have a leading
constant below about 0.399, however the true constant falls.
Source: Paper 024. NEW in Paper 024.""",

"""Concept: Simes curvature — the second-order mechanism
Mechanism 1 of the paper: how the guarantee fails when every
test unit is null. In the global null, BH rejects something
exactly when Simes' test (1.3.286) rejects, and the FDR is the
calibration average of that test's rejection probability for
i.i.d. draws from the conditional law of a test p-value
(Lemma 4). For oracle nulls that conditional law is uniform on
average over the calibration draw, so a fluctuation of the
heavy calibration weight has no first-order effect: the null
mass below each grid point is right on average, whichever way
the draw falls. What remains is second order — Simes'
rejection probability is a curved function of the conditional
distribution on the grid, and averaging a curved function over
a fluctuation pays the curvature times the variance: an
excess of order Var(K) = kappa omega, that is, of order B/n.
The m = 2 case shows the shape exactly (Lemmas 86-87): BH
exceeds q exactly when the calibration draw moves the chance
of a moderate p-value more than the chance of a very small
one, Var b(D) - Var a(D) — the identity the house check of
1.2.330 recomputed. Curvature, not bias: the first-order term
is zero by symmetry, and the failure is what the bend costs.
Source: Paper 024. NEW in Paper 024.""",

"""Concept: The decoy switch — the first-order mechanism
Mechanism 2 of the paper: how the guarantee fails when
non-null units are present, at first order. A block of
non-null units — decoys (1.3.288) — shares one threshold, so
their p-values coincide and sit near a BH grid point; whether
BH counts them switches on and off with the calibration draw.
Folded into this concept, as its hinge: saturation at the
mean (Lemma 8) — at the mean heavy total the deterministic-K
FDR equals q exactly, on both sides of the switch. Away from
the mean each side's FDR moves linearly in the heavy total
with different slopes, and the switch pairs the lighter heavy
total with the side on which the decoys are counted, which is
where the null units gain. The conditional FDR as a function
of the heavy total is therefore kinked at its mean, and the
average of a kinked function exceeds its value at the mean by
the slope difference times the expected positive part of the
fluctuation — of order sqrt(kappa omega), a first-order
effect, against the second-order curvature of 1.2.334. The
contrast is the paper's organizing insight: one shared
threshold converts a fluctuation that averages out into one
that is selected for. The switch is the engine of the
sharpness results (1.2.338) and of the counterexample at
1.2.331.
Source: Paper 024. NEW in Paper 024.""",

"""Concept: The excess bound — the failure, priced from above
Theorem 6 of the paper, collected as the upper half of the
rate at Theorem 15: in every configuration satisfying Jin &
Candès's assumptions with weight ratio at most B and kappa =
B/n <= 1, at every n, the relative excess obeys FDR/q - 1 <=
kappa + 1.612 sqrt((1+kappa) x) + 2.7726 c x, where x =
B-bar m/(nq) and c = 2 + (1+kappa) q/3; a slightly tighter
form replaces the right side by kappa + J, J an explicit
one-dimensional integral. The proof prices the reduction of
1.2.333: at grid point t_k the relative error of the weighted
empirical distribution is about sqrt(B-bar m/(n q k)), the
first grid points dominate, and one-sided Bernstein tails
summed over the grid and integrated give the constant 1.612 =
sqrt(2) times the integral of min(1, 1/(e^{nu^2}-1)). Folded
into this concept, as its stated limit: Proposition 7 — no
bound proved through the reduction can carry a leading
constant below (1 - 1/m)/sqrt(2 pi), tending to 1/sqrt(2 pi)
= 0.399, shown by a heavy atom placed below every light score.
The bound is what the deflated repair (1.2.342) spends, and
its constant stands a factor of about thirty above the lower
constant of 1.2.338 — a gap the paper prices honestly and
leaves open (Q127).
Source: Paper 024. NEW in Paper 024.""",

"""Concept: The Poisson-limit heavy-cell model
The limit model in which the paper's lower bounds live.
Covariate space is built from many light values of weight 1
and a few heavy cells (1.3.289) of weight kappa n = B and
P-mass lambda/n, with lambda = omega/kappa. If N is the number
of calibration points in a heavy cell, its normalized
calibration weight K = kappa N has mean omega and, in the
model, standard deviation sqrt(kappa omega); that fluctuation
drives every lower-bound construction of the paper. In the
Poisson limit (1.3.287) — n to infinity at fixed kappa — the
heavy calibration counts are independent Poisson(lambda)
variables and the light calibration scores have exactly the
uniform distribution function. The model's honesty boundary is
stated in the paper and kept here: convergence of the
finite-n FDR to its value in this model is proved for the
global null (Lemma 44) and not for the non-null structures, so
the selection results are stated in the model itself, with the
fixed-distribution theorem (1.2.339) as their finite-n support.
Source: Paper 024. NEW in Paper 024.""",

"""Concept: The sharpness — the bound's order is the right order
The lower half of the rate (Theorems 9, 11 and 15 of the
paper): the excess of 1.2.336 is not a loose price. In the
Poisson-limit model (1.2.337), Theorem 9 expands the decoy
construction's FDR as q + sqrt(kappa omega) (h_+ - h_-)
phi(z_0) + O(kappa): the kink of 1.2.335, priced. Example 10
evaluates one instance whole: at m = 8, q = 0.1, the relative
excess is 0.6707 sqrt(kappa) + 1.68 kappa — at kappa = 10^-3
already about 0.023. Theorem 11 places the decoys at the
second BH threshold and lets m grow: the coefficient of
sqrt(kappa) grows like sqrt(m), with the explicit limit
lim C_m / sqrt(m/q) = c(q) = (1-q) e^{-1-2q} / (2 sqrt(2 pi)),
0.054 at q = 0.1 — an iterated limit, kappa to 0 first, the
limits not shown to commute. Theorem 15 collects the rate:
the worst excess is of order sqrt(Bm/(nq)), the upper side at
every n, the lower side in this model. Numerical searches
over richer families (bottom-placed and stacked heavy cells,
up to three decoy blocks) found no better lower constant; the
gap to 1.612 stands open (Q127). In outlier detection the
first-order term cannot produce an excess once kappa is below
a small threshold (Proposition 41 of the paper) — the
sharpness is a selection phenomenon.
Source: Paper 024. NEW in Paper 024.""",

"""Concept: The fixed-distribution excess — the failure at one fixed law
Theorem 12 of the paper, with Example 13: the Poisson-limit
results let the distribution change with n; for a single fixed
distribution the decoy mechanism can still give an excess of
order n^{-1/2}, but only under a tuning — the decoy threshold
must sit exactly at the population switching point (condition
(F2) of the paper's Appendix A); otherwise the switch freezes
for large n and the excess is o(n^{-1/2}), because each
conditional null mass fluctuates by about 1/sqrt(n) and smooth
dependence on the calibration data contributes only O(1/n) to
the covariance identity (1.2.332), while the on/off switch of
the same fluctuation contributes its expected positive part,
of the order of its standard deviation. Under (F1)-(F4),
sqrt(n) (FDR_n - q) tends to a closed-form constant c_0, which
can still be zero (decoys at t_1) but is certified positive
for the distributions of Example 13 — in exact rational
arithmetic at B = 2, 5, 10, 100, with c_0/(q sqrt(B)) = 0.316,
0.522, 0.595, 0.663 approaching Example 10's Poisson-limit
coefficient 0.6707 as B grows (numerically; the limit in B is
not proved). The theorem gives no explicit n_0 — the price of
carrying the model's rate to finite n stands open (Q128).
Source: Paper 024. NEW in Paper 024.""",

"""Concept: The global-null price — smaller, and linear in m below
Section 5 of the paper: when every test unit is null, only
the curvature mechanism (1.2.334) acts, and the excess is of a
smaller order — with a shape of its own. Theorem 16 (lower
bound): for every m >= 2 and all small kappa with n large,
some global-null configuration has FDR at least q +
(L*_m(q) - eps) B/n, with L*_m(q) >= (1/2) q (1-q) (m-1)
(1 - q + q/m): the excess is linear in m, and as m grows its
constant per unit of qmB/n is at least (1/2)(1-q). The proof's
shape: heavy cells in different bands fluctuate independently
and their curvatures add — the band curvatures of Simes' test
sum to exactly m(m-1)(1-q), because Simes stays exact when a
p-value is duplicated. Theorem 17 (upper bound): at fixed m
the excess is O(B/n), for every score law, ties included, and
for non-oracle nulls too. What is NOT proved is named in the
paper and kept open here: an upper bound linear in m
(Remark 18 — the bound is linear wherever beta_m(rho) stays
bounded, numerically about 1.78 at m = 1000, with an m-free
majorant sketched but not written out); the sharpness of the
constant 1/2(1-q) holds conditionally on the open
positive-curvature condition (Proposition 19); and
Conjecture 20 states the constant outright: in the global
null the linear-regime constant equals (1/2)(1-q) (Q129).
The certified instance of 1.2.330 lives in this regime.
Source: Paper 024. NEW in Paper 024.""",

"""Concept: The envelope — a bound the practitioner can compute
Theorem 21 of the paper, the first of its three practical
tools: an upper bound on the FDR by the expectation of a
quantity computable from the data themselves. FDR <= (q/m)
sum_j E Gamma*_j <= (q/m) sum_j E Gamma-sup_j <= (q/m) sum_j
E Gamma-tilde_j, where Gamma-tilde_j = R^0(p_-j - tau-bar_j) /
R^0(p_-j + tau-bar_j), R^0 the BH rejection count with an
appended zero, and tau-bar_j <= B/(n+1) the most one unit's
weight can shift the others' p-values. Each Gamma-tilde_j is
at least 1 and equals 1 unless shifting the other p-values by
plus or minus tau-bar_j changes the BH count — so the envelope
is close to q when few p-values lie within B/(n+1) of a BH
threshold, and it flags exactly the data sets on which the
weights could matter. Where the reduction (1.2.333) prices the
worst ratio over all calibration draws, the envelope prices
this draw: the same idea made computable, and the tool the
global-null upper bound (1.2.340) is built from.
Source: Paper 024. NEW in Paper 024.""",

"""Concept: The deflated level — the proved repair, and its pitfall
The second practical tool of the paper (Section 6): run BH at
a lowered level and the guarantee is restored, proved. By the
excess bound (1.2.336), BH at level q' with q' (1 + eps(q'))
<= q controls the FDR at q in finite samples, where eps is
computed from the bound using only n, m, q and a weight bound
B. At q = 0.1, eps is at most 0.3 once n/B is about 3.8 x 10^4
(m = 100) or 3.8 x 10^5 (m = 1000). Folded into this concept,
as its stated warning: the level must be solved from the
inequality, not set to q/(1 + eps(q)) — because eps grows as
the level falls. At n = 10^5, m = 100, B = 2, q = 0.1 the
solution is q' = 0.0770, while the naive q/(1 + eps(q)) =
0.0795 would only guarantee FDR <= 0.1028: the shortcut
overshoots the very guarantee it restores. The deflation
(1.3.290) is conservative — its constant is the proved 1.612
of the bound — and the paper sets it beside the unproved
rule of thumb (1.2.343) without confusing the two.
Source: Paper 024. NEW in Paper 024.""",

"""Concept: The rule of thumb — the price practice actually sees, unproved
The third practical tool of the paper (Section 6), stated by
its author as a heuristic and filed here at exactly that
standing: across every configuration the paper's searches
found — 909 optimised Poisson-limit configurations over
selection with decoys, strict selection, outlier detection,
non-null signal families and global-null families, at q in
{0.05, 0.1, 0.2} and m from 2 to 1024, plus the bottom-placed
and stacked structures — with kappa = B/n <= 0.1, the relative
excess never exceeded 0.17 sqrt(Bm/(nq)); at any kappa the FDR
never exceeded 1.52 q. The scaled worst case falls with m and
levels off: 0.167 at m = 2, 0.115 at m = 8, 0.057 at m = 32,
close to 0.054 from m = 64 to 256. Used as a deflation it
suggests solving q' (1 + 0.17 sqrt(Bm/(n q'))) = q; its
constant is about ten times smaller than the proved one of
1.2.342. The paper's own cautions stand in the concept, not
under it: the worst cases were not rerun at the lowered
levels, and the rule provides no guarantee. It is the
empirical face of the rate (1.2.338) — what the failure costs
on the configurations a search can find, against what the
bound (1.2.336) proves it could cost at worst.
Source: Paper 024. NEW in Paper 024.""",
]

FOUNDATIONS = [
"""Foundation: Covariate shift
The setting the paper prices. Calibration points are drawn
from a distribution P and test units from a distribution Q,
and the two differ in the covariate X alone: the conditional
law of the outcome given the covariate is shared, while the
covariate's own law moves, by a likelihood ratio w(x)
proportional to dQ/dP(x). Exchangeability between calibration
and test data — the ground the unweighted conformal guarantee
stands on — is exactly what the shift breaks.
Builds on: distribution; likelihood.
Source: Paper 024.""",

"""Foundation: Likelihood ratio (the weight)
For two distributions Q and P on the same space, the ratio
w(x) = dQ/dP(x) at a point: how much more (or less) likely the
point is under Q than under P. A conformal p-value under
covariate shift weights each calibration point by this ratio
at its covariate. The paper prices everything by the weight
ratio B = max w / min w and by kappa = B/n, n the calibration
size: B measures how far the shift reaches, kappa how far it
reaches per calibration point.
Builds on: distribution; density.
Source: Paper 024.""",

"""Foundation: False discovery rate
For a procedure that rejects some of m tested units, the
false discovery proportion is the share of the rejections
that are null (false), counted as zero when nothing is
rejected; the false discovery rate, FDR, is its expectation.
To control the FDR at level q is to guarantee FDR <= q in
advance, over the randomness of the data. It is the currency
every guarantee and every failure in Paper 024 is priced in.
Builds on: expectation; hypothesis test.
Source: Paper 024.""",

"""Foundation: Positive dependence (PRDS)
A family of p-values is positively regression dependent on the
subset of true nulls (PRDS) when, roughly, the chance that the
family falls in any increasing set does not decrease as a null
p-value is conditioned to be smaller. The Benjamini-Hochberg
procedure's FDR guarantee is proved under independence and
under PRDS. Weighted conformal p-values may fail PRDS — the
shared calibration data couples them through the weights —
and that failure of a hypothesis, not of the procedure, is
the crack Paper 024 prices.
Builds on: dependence; conditional probability.
Source: Paper 024.""",

"""Foundation: Simes' test
A test of the global (intersection) null — that every one of
m hypotheses is null — from the ordered p-values: it rejects
when some p_(k) is at most qk/m, the Benjamini-Hochberg grid.
In the global null the BH procedure rejects something exactly
when Simes' test rejects, so the FDR there is Simes' rejection
probability; the curvature of that probability as a function
of the conditional p-value law is the second-order mechanism
of Paper 024.
Builds on: hypothesis test; order statistic.
Source: Paper 024.""",

"""Foundation: Poisson limit
A limit model in which counts of rare events are taken as
independent Poisson variables and the remaining structure is
taken at its limit law exactly. Paper 024's form: as the
calibration size n grows at fixed kappa = B/n, the numbers of
calibration points in the heavy cells become independent
Poisson(lambda) variables and the light scores become exactly
uniform, so fluctuations that are asymptotic in truth are
exact in the model — and results proved in it carry the
model's boundary with them.
Builds on: Poisson distribution; limit.
Source: Paper 024.""",
]

DEFINED = [
"""Defined word: decoy
Paper 024's word for a non-null test unit placed so that its
p-value coincides with those of a block of its fellows at a
shared threshold, near a Benjamini-Hochberg grid point: not
there to be discovered, but to switch — its rejection turns on
the calibration draw, and the switch is what the null units'
excess is made of. Coined in the mechanism analysis of the
paper (its Section 3) and used throughout its lower bounds.
Source: Paper 024.""",

"""Defined word: heavy cell
Paper 024's word for a covariate value whose weight is of the
order of the whole calibration set's scale — weight kappa n =
B against the light values' weight 1 — with P-mass lambda/n:
rare under the calibration law, heavy under the test law, and
few enough that the count of calibration points landing in it
fluctuates at the order that drives the paper's constructions.
Its partner word, light, names the ordinary weight-1 values.
Source: Paper 024.""",

"""Defined word: deflation
Paper 024's word (in its Section 6 heading, 'provable level
deflation') for the repair of running a procedure at a lowered
level q' chosen so that a proved excess bound, evaluated at
q', brings the guaranteed false discovery rate back to the
target q: the level is deflated by exactly the priced size of
the failure it repairs.
Source: Paper 024.""",
]
