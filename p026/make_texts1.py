# -*- coding: utf-8 -*-
"""Paper 026 texts — write every scroll/edit file for the filing."""
import pathlib
T = pathlib.Path.home() / "workspace/thirst-quest/p026/texts"
T.mkdir(parents=True, exist_ok=True)
W = {}
def w(name, text):
    W[name] = text.strip("\n")

# ---------------------------------------------------------------- concepts
w("c360.txt", """Concept: Hard cumulative coverage — the pathwise
budget on miscoverages (Definition 1)
The paper's object. An online calibrator issues one
prediction set per round t = 1, 2, ..., choosing its
rule from the past and from fresh independent
randomization, and is feasible when the cumulative
miscoverage count M_t = E_1 + ... + E_t satisfies
M_t <= b_t = floor(alpha t) at EVERY round t, on
every data stream and every realization of its own
randomization — a pathwise budget, not a rate, a
level, or a long-run average. The requirement is
independent of the i.i.d. assumption the paper prices
efficiency under: feasibility needs no distribution
at all. At alpha = 0.1 the budget is zero for the
first nine rounds, so the first nine outputs must be
full sets on every stream; a finite size bound B on
the outcome space is therefore essential to finite
cost. The constraint's state variable is the
miscoverage slack G_t = alpha t - M_t, folded in
here as part of the concept: the slack is what the
controllers of this filing spend and guard (1.2.363,
1.2.364), and its expectation is the first term of
the price's decomposition (1.2.362). The budget does
not imply M_t / t tends to alpha, conditional
coverage, or rolling-window coverage; it is strictly
a running ceiling. Filed beside cluster O's held
coverage ground (1.2.328): the p-value's coverage is
a probability over a draw; this is a ceiling over a
path.
Source: Paper 026. NEW in Paper 026.""")

w("c361.txt", """Concept: The coverage-efficiency frontier j(q) —
the population benchmark the constraint is priced
against
For a fixed family C of prediction-set rules and a
distribution D, let m_D(C) be a rule's population
miscoverage probability and V_D(C) its expected set
size under a size measure mu. Allowing randomized
rules — mixtures pi over C — the frontier is
j(q) = min over mixtures at miscoverage exactly q of
the expected size: the cheapest expected size at
which miscoverage q can be bought inside the family.
Randomization makes j convex and nonincreasing.
Choose lambda >= 0 with j(q) >= j(alpha) - lambda
(q - alpha) for all q — a supporting line of the
convex curve at the target alpha (1.3.307); when j
is differentiable at alpha, lambda = -j'(alpha). The
gap function psi(q) = j(q) - j(alpha) + lambda
(q - alpha) >= 0 measures how far the frontier rides
above that line, with psi(alpha) = 0; psi is the
curvature the whole pricing turns on, folded in here
with the line it is measured from. The frontier is
the benchmark of the constraint price (1.2.362):
T j(alpha) is what T rounds would cost with no
pathwise constraint at all. A foundation-level
condition rides on this concept and on 1.2.362: the
paper's Assumption 2, filed in the formal core
(43.1.2) — the threshold family's size above the
supporting line is at most c_+ (m_D(C_tau) - alpha)^2,
which requires target efficiency, h(alpha) = j(alpha)
for the family's own size curve h; a uniform additive
gap Delta in that bound adds T Delta to the price,
and a gap measured at alpha alone, without the
uniform bound, is insufficient.
Source: Paper 026. NEW in Paper 026.""")

w("c362.txt", """Concept: The constraint price and its
decomposition (Theorem 1)
The paper's currency. Over a horizon of T rounds the
constraint price of a calibrator A is
R_T = E W_T - T j(alpha), the expected cumulative
set size minus the unconstrained population
benchmark of the frontier (1.2.361); the price of
the constraint itself is the infimum over feasible
calibrators (1.2.360). Theorem 1 decomposes the
price of EVERY policy exactly, under the paper's
Assumption 1: R_T = lambda E G_T + E sum_t psi(p_t)
+ E sum_t eps_t, where p_t is the round's conditional
miscoverage probability given the past, eps_t is the
round's expected size above the frontier at its own
miscoverage, j(p_t), G_T is the terminal slack
(1.2.360), and psi is the frontier's gap above its
supporting line (1.2.361). The three terms read:
slack kept unused at the horizon; curvature paid for
letting p_t wander from alpha; size paid above the
frontier itself. All three are nonnegative for a
feasible policy, so small slack alone does not make
a small price — the decomposition is the instrument
by which every later claim of the paper is audited:
the lower bounds (1.2.366-1.2.368) lower-bound its
terms, the controllers (1.2.363, 1.2.364) are priced
through it, and the experiments read their costs off
it (at T = 16,380 the default Barrier's expected-
prefix cost of 18.926 carries a slack contribution
of 18.043 by this identity). The realized form
R_t = W_t - t j(alpha), priced path by path, is the
quantity the retrospective regime (1.2.368) takes
its maximum of.
Source: Paper 026. NEW in Paper 026.""")

w("c363.txt", """Concept: Counting — feasible-path conditioning
(Algorithm 1)
The terminal regime's controller. Counting knows
the horizon T and prices the budget (1.2.360) by
conditioning on feasibility itself: let A_T be the
set of binary miscoverage paths that satisfy every
quota and end with M_T = b_T exactly, and let
H_t(m) count the feasible completions of the
remaining rounds after t rounds with m miscoverages,
computed once by backward recursion from
H_T(b_T) = 1. At round t the controller requests
the miscoverage probability q_t = the fraction of
feasible completions, counted by H_t, in which
E_t = 1; when only one indicator admits a completion,
a full-set or empty-set map forces it. Under
continuous i.i.d. scores every path of A_T is
equally likely, so Counting is exactly the law of T
independent Bernoulli(alpha) indicators conditioned
on A_T. Its price accounting runs through relative
entropy: K_T = sum_t E kl(q_t || alpha)
= log [1 / P_alpha(A_T)] = O(log T), and since
kl(q || alpha) >= 2 (q - alpha)^2, the squared
deviations of its requests from alpha sum to at
most K_T / 2 — the input the decomposition
(1.2.362) prices at the terminal order (1.2.366).
The count table costs O(T + alpha T^2) operations.
Counting is rerun for each announced horizon, and
its low terminal cost conceals high costs at earlier
prefixes — the paper's Corollary 1 point, priced at
43.1.3. It enforces the budget on every stream and
ends with the budget exactly spent.
Source: Paper 026. NEW in Paper 026.""")

w("c364.txt", """Concept: Barrier — the t^{1/3} barrier
controller (Algorithm 2)
The horizon-free controller. Barrier knows no T;
its whole state is the miscoverage slack G_{t-1}
(1.2.360). At round t it sets the width
L_t = 4 + ceil(t^{1/3}) and the barrier
Phi_t(z) = z (L_t - z) on 0 < z < L_t, zero outside,
and requests q_t as the Phi_t-weighted share of the
two possible next slacks, G_{t-1} + alpha (no
miscoverage) against G_{t-1} + alpha - 1
(miscoverage), weighted by (1 - alpha) and alpha
respectively. Near zero slack the barrier favours
larger sets, guarding the quota; near L_t it favours
smaller sets, refusing to bank slack it does not
need; a zero weight forces a full-set or empty-set
map. The construction keeps 0 < G_t < L_t on every
stream, so lambda L_t bounds the slack term of the
decomposition (1.2.362) at every prefix, while the
potential comparison prices the squared deviations
of its requests at O(1 + log L_T + sum_t L_t^{-2}).
The width L_t of order t^{1/3} is the balance point
of those two costs — the slack bound L_T and the
sum of L_t^{-2} are both of order T^{1/3} — and one
infinite run of Barrier attains both the expected-
prefix price (1.2.367) and the retrospective price
(1.2.368). Barrier stores only G_t and t. Its
finite-horizon constants are another matter: at
T = 16,380 the default width costs about 3.34 times
the numerical expected-prefix optimum (Q135).
Source: Paper 026. NEW in Paper 026.""")

w("c365.txt", """Concept: Empirical ranks — the requested
miscoverage law from past scores alone (Algorithm 3
and Theorem 2)
The implementer both controllers run on. A
controller requests a miscoverage probability q_t;
empirical ranks realizes it knowing no distribution,
from the past scores only. With S_t the round's
nonconformity score (1.3.304) and the past scores
sorted, randomized rounding carries the request:
r_t = floor(t (1 - q_t)), theta_t the fractional
part, and J_t = r_t plus an independent Bernoulli
(theta_t) draw; the issued set is empty when
J_t = 0, full when J_t = t, and otherwise the
threshold set at the J_t-th past order statistic.
The fresh score's insertion rank (1.3.306) among the
first t scores is uniform on {1, ..., t} under
continuous i.i.d. scores, and covering J_t ranks is
what makes the law exact. Theorem 2: the implemented
miscoverage satisfies P(E_t = 1 | rank history)
= q_t exactly, and Var(m_D(C_t) | rank history)
<= 1 / (4t). Priced through the decomposition
(1.2.362) under Assumption 2 (43.1.2), estimation
therefore adds at most c_+ h_T / 4 = O(log T) to any
controller's price, h_T the harmonic sum — the
statistical cost of not knowing the score
distribution, separated by this concept from the
intrinsic cost of the constraint itself. At
T = 16,380 in the paper's continuous model the
measured addition is 0.141 (Counting) and 0.144
(Barrier), under the 0.643 bound. The exact law and
the variance bound require continuity; Counting and
Barrier stay feasible with tied scores. The ranking
is the same machinery cluster O's held p-value
(1.2.328) ranks by, turned from calibration into
control.
Source: Paper 026. NEW in Paper 026.""")

w("c366.txt", """Concept: The terminal price Theta(log T) —
the cheapest regime (Theorem 4(i) with Theorem 3(i))
The first of the paper's three prices. When
efficiency is judged at one fixed horizon T known
in advance, the minimum constraint price (1.2.362)
over feasible calibrators is Theta(log T). The lower
bound is Theorem 3(i): under the quadratic lower
growth psi(q) >= c_- (q - alpha)^2, every feasible
policy pays R_T >= c_1 log T - c_0. Its argument is
the feasible-path probability: independent
Bernoulli(alpha) miscoverage indicators satisfy all
quotas with probability only O(T^{-1/2}), while a
feasible policy gives that event probability one;
changing the miscoverage law that far costs
logarithmic relative entropy, and the quadratic
growth of psi converts the entropy into excess set
size. The upper bound is Counting (1.2.363), whose
own entropy account K_T is exactly that logarithm.
The regime is the cheapest because the judge's
question is known before the run begins: the
controller may spend the whole budget (1.2.360) by
the final round, ending at M_T = b_T exactly, and
need answer for no earlier prefix. Even here the
price is not zero and not bounded: sequential
reliability at a known horizon still charges a
logarithm, under i.i.d. data with the distribution
and the population-optimal set known exactly.
Source: Paper 026. NEW in Paper 026.""")

w("c367.txt", """Concept: The expected-prefix price
Theta(T^{1/3}) — the middle regime (Theorem 4(ii))
The second price. When efficiency is judged at
every fixed prefix in expectation — the criterion
max over t <= T of R_t, each R_t first averaged over
runs — the minimum constraint price is
Theta(T^{1/3}). Theorem 3(ii) gives the lower bound,
max_t R_t >= c_2 T^{1/3} - 1, by a disjoint-windows
argument that covers arbitrary history-dependent
policies: inside each window, fluctuations demand
either banked slack or reduced miscoverage
probabilities, and summing the demand over disjoint
windows forces the cube-root order. The upper bound
is one horizon-free run of Barrier (1.2.364), whose
width schedule is the balance of exactly those two
costs. Folded into this concept, as the paper folds
it: adaptive stopping pays the same order — the
supremum over stopping times (1.3.308) of E R_tau is
also Theta(T^{1/3}), because at a bounded stopping
time the martingale term of the realized
decomposition has expectation zero, leaving the
slack and the accumulated nonnegative terms to price
the stopped run as a prefix. The regime is dearer
than the terminal one (1.2.366) by the price of
ignorance of the judging moment: slack must be kept
against every prefix at once, and kept slack is the
decomposition's first term (1.2.362).
Source: Paper 026. NEW in Paper 026.""")

w("c368.txt", """Concept: The retrospective price Theta(sqrt T)
— the dearest regime (Theorem 4(iii) with
Theorem 3(iii))
The third price. When efficiency is judged
retrospectively — each run's realized excess
R_t = W_t - t j(alpha) (1.2.362) first maximized over
its own prefixes, the maximum then averaged over
runs — the minimum of E max_{t <= T} R_t over
feasible calibrators is Theta(sqrt T). Theorem 3(iii)
gives the lower bound, E max_t R_t >= c_3 sqrt T, by
martingale fluctuations: the realized cost carries a
martingale term whose excursions are of square-root
order, and psi(1) > 0 alone — the frontier's gap at
full miscoverage — suffices for this bound in place
of the quadratic lower growth the other regimes
use. The upper bound is the same single run of
Barrier (1.2.364) that attains the expected-prefix
price (1.2.367), read through the martingale maximal
inequality. The regime is the dearest because the
judge is hindsight itself: no averaging over runs
smooths a run before its worst moment is taken, so
the price is set by fluctuation, not by expectation.
Together the three prices are the paper's trichotomy:
the same quota (1.2.360), the same frontier
(1.2.361), three judging moments, three orders —
log T, T^{1/3}, sqrt T — and the evaluation time,
not the data, decides which is charged.
Source: Paper 026. NEW in Paper 026.""")

w("c369.txt", """Concept: The quota guard and guarded ACI —
feasibility bought around an existing method
The paper's bridge to practice. Adaptive conformal
inference (ACI; Gibbs and Candes) with fixed step
gamma updates a working level by gamma (alpha - E_t)
each round; the paper prices it exactly (its
Proposition 3, Appendix I): on every stream ACI
satisfies M_t <= b_t + k_gamma, with the allowance
k_gamma = ceil(alpha / gamma + 1 - alpha) — it meets
a quota only with that allowance, never the hard
budget (1.2.360) itself, and under the lower-bound
assumptions its expected-prefix cost is
Omega(T^{1/3}); allowances of order o(T^{1/3}) cannot
improve that order (Appendix H), and with population
thresholds its excess cost is asymptotically linear
in T. The quota guard is the repair: a wrapper that
returns the full set whenever one more miscoverage
could violate the quota, whatever the wrapped method
proposes. The guard makes any method feasible —
under drift included, with immediate labels — at a
measured price: in the paper's learned-score
experiments unguarded ACI exceeds the quota in every
run, by up to 12 errors, and the guard removes every
violation at +2.9% (Ridge) and +4.1% (Extra Trees)
mean length, against which Barrier (1.2.364) still
wins by 1.33% and 1.83% of mean length (1.68% and
2.21% with matched empirical ranks, 1.2.365).
Delayed labels by a fixed d rounds preserve all
three prices; restarting over N stationary periods
costs O(N^{2/3} T^{1/3}) of expected-prefix price.
Source: Paper 026. NEW in Paper 026.""")

# ------------------------------------------------------------- foundations
w("f304.txt", """Foundation: nonconformity score
A fixed function s(x, y) that prices how badly a
candidate outcome y conforms to what a model expects
at a feature x: small where y sits well with x, large
where it does not. A threshold tau turns the score
into a prediction set (1.3.305), the outcomes with
s(x, y) <= tau. The score is chosen from training
data and then held fixed while it is used; the
paper's online protocol prices everything downstream
of that fixing.
Builds on: function; threshold.
Source: Paper 026.""")

w("f305.txt", """Foundation: prediction set (a set-valued rule)
A rule C that assigns to each feature x a set C(x)
of outcomes — the set issued as the prediction at x.
A round miscovers when the true outcome falls
outside the issued set. The family C of available
rules is fixed before deployment; a calibrator's
round-by-round work is choosing which member of the
family to issue. Set size is measured by a fixed
measure mu on the outcome space, and the full set —
the whole outcome space — is the member that can
never miscover.
Builds on: set; function.
Source: Paper 026.""")

w("f306.txt", """Foundation: insertion rank
The place a new number takes among numbers already
held: the insertion rank of S_t among the first t
scores is 1 plus the count of earlier scores strictly
below it. When the scores are independent draws from
one continuous distribution, symmetry makes the new
score's insertion rank uniform on {1, ..., t} — each
place equally likely, whatever the distribution is.
That uniformity, needing no knowledge of the
distribution, is the engine of the empirical-rank
implementation (1.2.365).
Builds on: rank; uniform distribution.
Source: Paper 026.""")

w("f307.txt", """Foundation: supporting line of a convex curve
A line that touches a convex curve at one point and
lies nowhere above it: the curve rides on or above
the line everywhere. At a point where the curve has
a slope, the supporting line is the tangent there;
at a corner, a range of slopes supports it. The gap
between the curve and its supporting line at another
point prices the curve's bending away from straight —
the gap function psi of the frontier (1.2.361) is
exactly such a gap.
Builds on: convex; line; tangent.
Source: Paper 026.""")

w("f308.txt", """Foundation: stopping time
A rule for ending a run whose decision at each round
uses only what has been observed up to that round:
whether to stop now may depend on the past, never on
the future. 'Stop when the miscoverage count first
reaches a prescribed level, or at T' is a stopping
time; 'stop at the round where the realized cost was
largest' is not — that choice reads the whole run.
The paper's adaptive-stopping criterion prices cost
at stopping times (1.2.367).
Builds on: sequence; observation.
Source: Paper 026.""")

for name, text in W.items():
    (T / name).write_text(text + "\n", encoding="utf-8")
print("wrote", len(W), "files")
