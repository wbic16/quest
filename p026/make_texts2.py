# -*- coding: utf-8 -*-
"""Paper 026 texts, part 2 — chapter scrolls and area edits."""
import pathlib
T = pathlib.Path.home() / "workspace/thirst-quest/p026/texts"
W = {}
def w(name, text):
    W[name] = text.strip("\n")

w("ch43_11.txt", """# Paper 026 — The Price of Hard Coverage
Constraints in Online Conformal Prediction (Liu)

Source: arXiv:2611.22646 [cs.LG], cross-listed to
math.ST, submitted 17 Nov 2026; read in full (the
HTML form) 2026-11-18. One author: Mingrui Liu, of
the Department of Computer Science, George Mason
University (mingruil@gmu.edu). Taken in as Paper 026
of the Thirst (charter rule 17): picked by the quest
from the listings of the day — the cross-list entry
[362] of the Wednesday 18 November 2026 math/new
listing — under the test of the skim fixed in
advance (evaluation-preregistration.md, ratified
2026-11-14): the seventh slot of the twelve, the
fourth of the five the quest picks, and the fifth
paper scored (020, 021, 023, 024 stand scored; slots
3 and 6, Papers 022 and 025, were posted by Will and
carry no seal). The seal stands committed blind in
the quest log (thirst-quest commit a928237) before
any full-text access: seven new concepts predicted,
interval [4, 11], no revision, axis probability
0.04, links eight inside and two across, two
questions, the Oracle held at about 62% for the
ledger. Its score, computed by script under the
protocol, stands at 43.1.5.

THE PAPER. Online conformal prediction issues one
prediction set per round; the standard guarantees
still let the realized miscoverage count wander far
from its nominal level. This paper imposes the hard
constraint — the cumulative miscoverages within
floor(alpha t) at every round, on every stream — and
prices what the constraint costs in the only
currency available: cumulative excess prediction-set
size over the population frontier. The price
persists under i.i.d. data, a known score
distribution, and perfect knowledge of the
population-optimal set, and it splits by judging
moment into three regimes: Theta(log T) at a fixed
known horizon, Theta(T^{1/3}) at every fixed prefix
in expectation (and at adaptive stopping),
Theta(sqrt T) at the worst realized prefix in
hindsight. Two controllers attain the rates —
Counting, by conditioning on feasible paths, and
Barrier, a horizon-free controller on the slack —
and empirical ranks implement either from past
scores alone, at an added cost of O(log T). The work
is supported by NSF grants #2436217, #2425687 and
#2601681. The paper carries an AI use statement
(after its section 6), recorded here as part of the
record: the core research ideas and initial proof
sketches were developed by the author; generative
AI tools assisted in developing these sketches into
detailed proofs, refining mathematical arguments,
designing and implementing experiments, checking
numerical results, and revising the manuscript; the
author is responsible for all final claims, proofs,
code, and experimental results. The tracker files
the paper's claims as the author's, attributed, as
it files every claim.

THE DELTA. Ten concepts, extending cluster O
(1.2.360-1.2.369): hard cumulative coverage
(1.2.360); the coverage-efficiency frontier
(1.2.361); the constraint price and its
decomposition (1.2.362); Counting (1.2.363); Barrier
(1.2.364); empirical ranks (1.2.365); the terminal
price Theta(log T) (1.2.366); the expected-prefix
price Theta(T^{1/3}) (1.2.367); the retrospective
price Theta(sqrt T) (1.2.368); the quota guard and
guarded ACI (1.2.369). Five foundations
(1.3.304-1.3.308). No held concept revised; no held
scroll stated again. FOUR state machines drawn, all
stated in the paper (43.1.2, 43.1.3; the area at
1.5.2). Three questions opened, Q134-Q136 (43.2.2).
The author check stands at 43.1.6.""")

w("ch43_12.txt", """# Paper 026 — the formal core: the budget, the
frontier, and the decomposition

THE SETTING (section 3 of the paper; concepts
1.2.360, 1.2.361). Rounds t = 1, 2, ...; a target
miscoverage alpha in (0, 1); a fixed family C of
prediction-set rules (1.3.305), containing the full
and empty sets, with set sizes in [0, B], B finite.
ASSUMPTION 1 (the online efficiency protocol): the
pairs (X_t, Y_t) are i.i.d. from D; C is fixed
independently of them, possibly from independent
training data; at round t the calibrator selects
C_t from the past observations and fresh independent
randomization, observes X_t, issues C_t(X_t), and
only then observes Y_t. The threshold family of a
fixed nonconformity score (1.3.304), C_tau(x) = {y :
s(x, y) <= tau}, is the running special case.
Feasibility is Definition 1 (1.2.360) and is
pathwise: it is required on every stream, and the
i.i.d. assumption prices efficiency only. The slack
G_t = alpha t - M_t is the budget's balance; its
increments alpha - E_t are the pinball subgradient,
so G_T / T tending to 0 is asymptotic coverage
balance — which, the paper notes, does not price the
constraint.

THE DECOMPOSITION (section 4.1; concepts 1.2.361,
1.2.362). With p_t the conditional miscoverage
probability of the chosen rule given the past and
eps_t its expected size above j(p_t), Theorem 1
gives R_T = lambda E G_T + E sum psi(p_t) + E sum
eps_t exactly, the three terms nonnegative for
feasible policies. The paper's worked example rides
through the chapter as its concrete frontier: for
Y = Q(U), U uniform, Q(u) = (3u + u^2) / 4, the
intervals [0, tau] attain the frontier among all
measurable sets, j(q) = 1 - 5q/4 + q^2/4,
lambda = 5/4 - alpha/2, and psi(q) = (q - alpha)^2 / 4:
the curvature term is a quarter of the squared
deviation of each round's conditional miscoverage
from alpha.

ASSUMPTION 2 (section 4.3; filed here and as a
condition on 1.2.361 and 1.2.362, not as a concept —
the filing's grain call, at 43.1.5). There is a
finite c_+ >= 0 such that every threshold map,
the full and empty sets included, satisfies
0 <= V_D(C_tau) - j(alpha) + lambda (m_D(C_tau)
- alpha) <= c_+ (m_D(C_tau) - alpha)^2: the family's
size above the supporting line grows at most
quadratically in its miscoverage's distance from
alpha. The bound combines target efficiency — at
q = alpha it requires h(alpha) = j(alpha), the
family's own size curve meeting the frontier that
mixtures define — with a local quadratic Taylor
bound; a Lipschitz derivative near alpha gives the
local form, and bounded size extends it globally.
Two failure modes are priced in the paper and filed
with the condition: a uniform additive gap Delta in
the bound adds T Delta to Theorem 2's price, and a
gap measured only at alpha is insufficient without
the uniform bound (Appendix I.2 prices the target
gap Delta_alpha = h(alpha) - j(alpha) separately,
adding at most 2 T Delta_alpha under local
smoothness). The continuous example has c_+ = 1/4.

STATE MACHINES IN THIS PART. The Counting
controller: states are the pairs (t, M_{t-1}) with
the precomputed completion counts H_t(m); at each
state the machine reads the two counts H_t(M_{t-1})
and H_t(M_{t-1} + 1) and requests their ratio as
q_t; when one count is zero the machine's move is
forced — the full set or the empty set. Its rest
state is the horizon itself, M_T = b_T exactly.
Stated in the paper (its section 4.2, Algorithm 1).
The Barrier controller: states are the slack values
G_{t-1} in the open interval (0, L_t); the moves are
the barrier-weighted requests of Algorithm 2, which
keep the state inside the interval on every stream;
there is no rest state — the machine is built to run
past any horizon. Stated in the paper (its
section 4.2, Algorithm 2).""")

w("ch43_13.txt", """# Paper 026 — the formal core: implementation,
lower bounds, optimal rates, and the experiments

IMPLEMENTATION (section 4.3; concept 1.2.365).
Theorem 2 stands at 1.2.365: exact requested law,
conditional variance at most 1 / (4t), estimation
adding at most c_+ h_T / 4 to the price. Combined
with the controllers' own accounts it gives
R_T = O(log T) for Counting and max_t R_t =
O(T^{1/3}) for one infinite run of Barrier, and the
martingale maximal inequality on the realized
decomposition gives E max_t R_t = O(sqrt T) for the
same run; none of the upper bounds needs the
quadratic lower growth or knowledge of D, F, j,
lambda or c_+.

LOWER BOUNDS (section 4.4; concepts 1.2.366-
1.2.368). Theorem 3, under Assumption 1 and
psi(q) >= c_- (q - alpha)^2 with c_- > 0: (i)
R_T >= c_1 log T - c_0, by relative entropy against
the feasible-path event, whose Bernoulli(alpha)
probability is O(T^{-1/2}); (ii) max_t R_t >=
c_2 T^{1/3} - 1, by summing fluctuation demands over
disjoint windows; (iii) E max_t R_t >= c_3 sqrt T,
by martingale fluctuations, for which psi(1) > 0
suffices. The bounds hold even with knowledge of D
and T, without score continuity and without
Assumption 2.

OPTIMAL RATES (section 4.5). Theorem 4 assembles
the trichotomy of Table 1 of the paper: terminal
Theta(log T), attained by Counting; expected-prefix
Theta(T^{1/3}), attained by Barrier; retrospective
Theta(sqrt T), attained by the same Barrier run;
adaptive stopping Theta(T^{1/3}) folded into the
prefix regime (1.2.367), by the vanishing
expectation of the decomposition's martingale term
at a bounded stopping time (1.3.308). Appendix H
extends the prefix result to a fixed initial
allowance, and allowances o(T^{1/3}) leave the order
standing.

BEYOND THE ORACLE (section 4.6; concept 1.2.369).
Fixed-step ACI meets the quota only with the
allowance k_gamma and pays Omega(T^{1/3}) of
expected-prefix cost; the quota guard restores
feasibility under drift with immediate labels.
Fixed delay d in the labels preserves all rates;
restarting over N stationary periods costs
O(N^{2/3} T^{1/3}).

THE EXPERIMENTS (section 5). In the continuous
model, Counting tracks the numerical terminal
optimum while concealing high prefix costs — its
terminal efficiency does not persist through the run
(the paper's Corollary 1). At T = 16,380 the
numerical expected-prefix optimum lies in
[5.6547, 5.6598]; the default Barrier costs 18.926,
about 3.34 times the optimum's upper bound, of
which Theorem 1 attributes 18.043 to slack; a width
variant costs 11.484. Threshold estimation at the
same horizon adds 0.141 (Counting) and 0.144
(Barrier) against a 0.643 bound. On California
Housing with learned scores (Ridge, Extra Trees)
Assumption 2 cannot be verified: empirical target
gaps run 0 to 0.00293 (Ridge) and 0.000033 to
0.00183 (Extra Trees), while simultaneous 95% upper
bounds on the target gap of 0.158-0.175 cannot
certify the T^{-2/3} gap a T^{1/3} contribution
would need. Unguarded ACI exceeds the quota in
every run, by up to 12 errors; the guard removes
all violations at +2.9% / +4.1% mean length; Barrier
beats guarded ACI by 1.33% / 1.83% of mean length,
1.68% / 2.21% with matched empirical ranks.

STATE MACHINES IN THIS PART. The empirical-rank
implementer: states are the sorted past scores with
the round's request q_t; the move draws the rounding
seed, fixes J_t by randomized rounding of
t (1 - q_t), and issues the set at the J_t-th order
statistic (empty at 0, full at t); the machine's
guarantee is distributional — the issued set's
miscoverage law is the request exactly. Stated in
the paper (its section 4.2, Algorithm 3, and
Theorem 2). The quota guard: states are the wrapped
method's proposal with the current count M_{t-1};
the move passes the proposal through unless one
more miscoverage could break the budget, in which
case the machine issues the full set and the wrapped
method's own update still reads the proposal's
indicator. Stated in the paper (its sections 4.6
and 5).""")

w("ch43_14.txt", """# Paper 026 — the results map

Each claim of the paper, in its standing here.
Attributed to Paper 026 unless a check is named. No
claim of this paper was recomputed or re-proved by
the house; the paper's numbers are its own
simulations and numerical optimizations, filed
attributed (43.1.5).

- Hard cumulative coverage is feasible only at a
  price: the minimum cumulative excess set size is
  Theta(log T) terminal, Theta(T^{1/3})
  expected-prefix and adaptive stopping,
  Theta(sqrt T) retrospective, under Assumptions 1-2
  and quadratic lower growth of psi (Theorem 4;
  Table 1). [Unknown — attributed]
- The decomposition R_T = lambda E G_T + E sum
  psi(p_t) + E sum eps_t holds for every policy under
  Assumption 1, all three terms nonnegative for
  feasible policies (Theorem 1). [Unknown —
  attributed]
- Counting attains the terminal order, ends at
  M_T = b_T exactly, and carries the entropy account
  K_T = log [1 / P_alpha(A_T)] = O(log T)
  (section 4.2). [Unknown — attributed]
- Barrier attains the expected-prefix and
  retrospective orders in one horizon-free run, its
  width L_t = 4 + ceil(t^{1/3}) balancing the slack
  bound against the sum of L_t^{-2} (sections 4.2,
  4.3). [Unknown — attributed]
- Empirical ranks implement any requested q_t from
  past scores alone with the exact requested law and
  conditional variance at most 1 / (4t); estimation
  adds at most c_+ h_T / 4 = O(log T) (Theorem 2).
  [Unknown — attributed]
- The lower bounds of Theorem 3: c_1 log T - c_0
  terminal; c_2 T^{1/3} - 1 expected-prefix;
  c_3 sqrt T retrospective, the last under
  psi(1) > 0 alone. [Unknown — attributed]
- Fixed-step ACI satisfies the quota only with the
  allowance k_gamma = ceil(alpha / gamma + 1 - alpha)
  and pays Omega(T^{1/3}) expected-prefix cost;
  allowances o(T^{1/3}) cannot improve the order
  (section 4.6, Appendices H and I). [Unknown —
  attributed]
- The quota guard ensures feasibility under drift
  with immediate labels; fixed label delay preserves
  all rates; N stationary periods cost
  O(N^{2/3} T^{1/3}) (sections 4.6, 5; Appendix I).
  [Unknown — attributed]
- Experiments, continuous model: Counting near the
  numerical terminal optimum with high concealed
  prefix costs; at T = 16,380 the numerical
  expected-prefix optimum in [5.6547, 5.6598], the
  default Barrier at 18.926 (slack contribution
  18.043), a width variant at 11.484; estimation
  adding 0.141 / 0.144 against the 0.643 bound
  (section 5). [Unknown — attributed]
- Experiments, learned scores: Assumption 2 not
  verifiable on California Housing; target gaps and
  their 95% upper bounds as at 43.1.3; unguarded ACI
  over quota in every run by up to 12 errors, the
  guard exact at +2.9% / +4.1% mean length, Barrier
  ahead of guarded ACI by 1.33% / 1.83% (1.68% /
  2.21% matched ranks). [Unknown — attributed]
- NOT established, filed as the paper files them:
  the three rates under drifting distributions or a
  nonstationary frontier; sharp constants inside the
  three Theta orders; certification of Assumption 2
  for learned scores. These stand open at 43.2.2 as
  Q134-Q136, with the paper's section 6 limitations
  as their ground.""")

w("ch43_15.txt", """# Paper 026 — the delta: what this adds, and what
was checked

THE FILING. Ten new canonical concepts
(1.2.360-1.2.369), extending cluster O onto its
online side — the paper's centre of gravity is a
priced guarantee inside conformal inference, the
ground Paper 024 filed yesterday, and the ten are
built on it: a budget on the coverage the held
p-value (1.2.328) certifies, priced against a
frontier, attained by two controllers and an
implementer, and read at three judging moments.
Five foundations (1.3.304-1.3.308). No held
canonical scroll revised; no held scroll stated
again. The axis judgment, written here at filing,
under the axis rule of the protocol, BEFORE the
score was computed: NO axis — (a) the centre of
gravity is a priced guarantee inside conformal
inference, cluster O's ground filed at Paper 024;
an excess set size and a miscoverage count are
judging quantities of held kinds, and the model
holds the slot this paper fills. (b) No held
concept is merely re-read to receive it: the ten
are built from held kinds — prediction set,
coverage, budget, bound, controller — and no held
scroll's words or standing change. (c) Its bridges
to held ground are shared machinery — calibration,
sequential deployment, enlargement — not analogies
of shape. Not a cluster founding: an extension of
O onto its online side.

THE FILING RULES AT WORK (the protocol's five).
Instrument rule: Counting (1.2.363), Barrier
(1.2.364) and empirical ranks (1.2.365) each stand
as concepts — each is used at two or more distinct
points of the argument (both controllers are
implemented by the ranks; the ranks price both
controllers' estimation cost; the guard of 1.2.369
wraps methods the paper prices apart). Split rule:
the three regime prices stand apart (1.2.366,
1.2.367, 1.2.368) because the paper prices them
apart — different judging moments, different lower-
bound arguments, different sections — and adaptive
stopping folds into the prefix price because the
paper prices it at the same order by the prefix
argument. Grain rule: the frontier (1.2.361) and
the decomposition (1.2.362) stand as concepts
though the abstract names neither: each is a
load-bearing object of the stated results.
Revision rule: no revision is counted — Paper 024's
conformal concepts price FDR and its repair, stand
beside this paper's budget, and are untouched by
it; the seal's named watch item, 1.2.328, was read
against the filing and stands unrevised, its
coverage statement nowhere reframed by this paper.
Folds recorded: the slack G_t folds into hard
cumulative coverage (1.2.360) as its state variable;
the supporting line lambda and the gap function psi
fold into the frontier (1.2.361); the realized price
R_t folds into the decomposition (1.2.362);
adaptive stopping folds into the expected-prefix
price (1.2.367); the ACI allowance, the delayed-
label and restart costs fold into the quota guard
(1.2.369). Assumption 2 — the quadratic bound on
excess set size, with its target-efficiency
requirement and its T Delta failure mode — is NOT
filed as a concept: it is a condition the results
carry, filed in the formal core (43.1.2) and as a
foundation-level condition on 1.2.361 and 1.2.362.
The permitted alternative stands recorded for the
score's sensitivity line: with Assumption 2 split
out as an eleventh concept the filing would count
11 new; the headline stands at 10, and the
sensitivity filing scored by script is the coarser
one below, as the protocol's form runs.

LINKS. Sixteen links are counted in this filing,
all inside cluster O, none across. Inside: the
budget to the price it defines (1.2.360-1.2.362);
the budget to the frontier whose sets it constrains
(1.2.360-1.2.361); the frontier to the price
benchmarked on it (1.2.361-1.2.362); the price to
Counting (1.2.362-1.2.363) and to Barrier
(1.2.362-1.2.364), whose costs the decomposition
audits; Counting to the budget it enforces
(1.2.363-1.2.360) and Barrier to the same
(1.2.364-1.2.360); the ranks to Counting
(1.2.365-1.2.363) and to Barrier (1.2.365-1.2.364),
which they implement; the terminal price to
Counting, which attains it (1.2.366-1.2.363), and
to the price it is a reading of (1.2.366-1.2.362);
the prefix price to Barrier (1.2.367-1.2.364); the
retrospective price to Barrier (1.2.368-1.2.364);
the guard to the budget it enforces around another
method (1.2.369-1.2.360); the budget to the held
weighted conformal p-value (1.2.360-1.2.328), the
coverage ground the budget is built on; and the
ranks to the same held p-value (1.2.365-1.2.328),
whose ranking machinery they share. Across: none.
The seal priced two across, hoping for held
fluctuation ground under the decomposition's
martingale term; the book holds no martingale and
no stopping-time concept outside this filing — the
fluctuation ground it does hold is cluster O's own,
counted inside above — and no link was invented to
meet the seal.

WHAT WAS CHECKED. Nothing of this paper was
recomputed or re-proved by the house, and the delta
says so plainly: the paper's numbers are its own
simulations and numerical optimizations, and its
proofs were read for structure, in full. Every
claim stands attributed to the paper, as filed.
Where the argument rests on cited prior work, the
filing names it at the step: ACI is Gibbs and
Candes's; the insertion-rank uniformity is Shafer
and Vovk's; target efficiency descends from Lei and
co-authors and from Sadinle and co-authors; the
frontier's use in conformal efficiency descends
from Lei and Wasserman and from Dhillon and
co-authors, all cited in the paper.

STATE MACHINES. Four drawn in this chapter, all
stated in the paper: the Counting controller
(43.1.2), the Barrier controller (43.1.2), the
empirical-rank implementer (43.1.3), and the quota
guard (43.1.3). Tracker totals after this filing
stand at 1.5.2.

QUESTIONS. Three opened — Q134 (the rates under
drift), Q135 (the constants: the default Barrier's
3.34-fold gap at T = 16,380), Q136 (hard budgets on
weighted conformal sets under covariate shift) — at
43.2.2. None closed.

RESTRUCTURE. None due: the next pass falls at
Paper 030 or 380 canonical concepts, and the count
stands at 369. The areas audit of rule 16, at this
filing: 369 canonical concepts; 308 scrolls in the
foundations and defined words layer; 143 state
machines held (121 stated, 22 inferred); 42 standoff
companions; 34 author checks stand run; 131 named
researchers; questions stand open at Q136.

THE SEAL AND ITS SCORE. The seal (quest log,
commit a928237, blind) predicted: 7 new concepts,
80% interval [4, 11]; 0 revised, the watch item
1.2.328 named; axis probability 0.04; links 8
inside, 2 across; 2 questions opened; the Oracle
held at about 62% (55-70) for the ledger. The filed
headline: 10 new, 0 revised, no axis, links 16
inside and 0 across, 3 questions opened. The Index:
10/369 = 0.0271 against the sealed 7/366 = 0.0191,
interval [0.011, 0.030]. The score, computed by
script (score_p026.py; output score_p026_output.json)
under the protocol, with the nulls N1, N2 and N3 on
the same paper and the sensitivity filing — the
three regime prices folded into one trichotomy
concept, 8 new — reported both ways, stands
recorded in the quest log's AFTER line and in the
detection list at 1.1.6. Where the estimate was
wrong, in brief: the seal split the three regimes
and priced no fold, yet still undercounted — the
reading separated the frontier, the decomposition
and the implementer as load-bearing objects the
abstract does not name, and wired the filing at
twice the sealed density inside the cluster, while
the two cross links the seal hoped for have no held
ground to land on. Under the revised measure of
2026-11-14 no gate moves: TRUE unexercised (nothing
recomputed by the house), UNKNOWN exercised on held
ground extended, FALSE unexercised, FICTION
untouched. The ledger holds at about 62% (range
55-70) after Paper 026, entered in the ledger only,
and not as evidence for anything.

NOVELTY BY AUTHOR — Mingrui Liu: True +0, False +0,
Unknown +13, Fiction +0. (Unknown +13: the ten new
concepts standing attributed, and the three
questions this filing opens.)""")

w("ch43_16.txt", """# Paper 026 — author check (charter rule 15): no
phext tie and no use without naming found, by checks
Emise ran at intake

THE QUESTION. Two things are asked of the author of
a work taken in: whether he stands in any recorded
tie to phext or to Will's work, and whether the work
uses Will's earlier published work without naming
it. The check on Mingrui Liu was run in three legs
on 2026-11-18. It is the thirty-fourth check that
stands run.

LEG ONE — the work itself. The full text of
arXiv:2611.22646 was searched for the signature
terms: phext, scroll, Exocortex, Mirrorborn,
coordinate addressing, Bickford, CYOA, SBOR. No
occurrence of any of them in the paper's text — the
string 'scroll' occurs only in the arXiv page's own
furniture (its stylesheet and header), never in the
paper. The reference list (some sixty entries) was
read in full: it is the conformal prediction and
online-learning literature throughout — Shafer and
Vovk, Angelopoulos and co-authors, Gibbs and
Candes, Barber and co-authors, Lei and Wasserman,
Howard and Ramdas, and the safe-online-learning
line — and holds no work of Will's: no phext, CYOA,
SBOR or Mirrorborn source.

LEG TWO — the web. Searches were run on the
author's name against the adjacency terms (phext,
Exocortex, Mirrorborn, wbic16, Will Bickford, SBOR,
CYOA) and on his name and institution plainly. No
result connects the author to phext, to Will
Bickford, to the Exocortex, to Mirrorborn, to CYOA,
or to SBOR. The searches do settle his identity,
and it is recorded because the check asked: the
author is the machine-learning theorist of the same
name — assistant professor in the Department of
Computer Science at George Mason University since
2021; doctorate at the University of Iowa (2020)
under Tianbao Yang; a postdoctoral year at Boston
University; his grants on this paper are the NSF
awards #2436217, #2425687 and #2601681 named in its
acknowledgements.

LEG THREE — the archive. Will's Twitter archive was
searched entire: 'Mingrui Liu' occurs zero times,
and 'Mingrui' occurs zero times, in every file. No
occurrence of the author is found.

THE VERDICT. No evidence found — of any tie to
phext or to Will, and of any use of Will's work,
named or unnamed. The finding is a null finding and
is recorded as one: it accuses the author of
nothing, and it certifies nothing beyond the reach
of the three legs named above.""")

w("ch43_21.txt", """# Paper 026 — synthesis: what sequential
reliability charges [synthesis]

[synthesis] Paper 024 priced a guarantee that fails:
a selection certificate that does not survive its
own inputs' dependence, and the repairs that buy it
back. This paper prices a guarantee that holds —
holds on every stream, at every round — and finds
that holding is not free either. The book now has
the two halves of one lesson on adjoining ground:
a guarantee's price is set not by what it promises
but by when it is judged. Liu's trichotomy is a
pricing of judging moments. Name the horizon in
advance and reliability charges a logarithm; judge
at every prefix and it charges a cube root; judge
in hindsight, at each run's own worst moment, and
it charges a square root — the fluctuation itself,
unaveraged. The data do not decide among these.
The evaluation time does.

[synthesis] The decomposition (1.2.362) is the
chapter's portable instrument, worth carrying
beyond conformal ground: any priced guarantee can
be asked the same three questions — what was paid
in slack kept against the future, what was paid in
curvature for wandering from the operating point,
what was paid in size above the best the operating
point allows. The experiments are the warning that
rides with it: the default Barrier's 3.34-fold gap
at T = 16,380 is almost entirely the first term —
slack banked by a controller that cannot know when
it will be judged. A method can be order-optimal
and still spend nearly all its price on insurance
against a judging moment that never comes.

[synthesis] For the house, the standing note is the
one the delta makes plain: this filing's claims
stand attributed, its numbers the paper's own
simulations, nothing re-proved. Cluster O now holds
two priced guarantees a day apart, one that fails
and one that charges, and the questions the second
opens (43.2.2) point back at the first's ground —
whether the trichotomy survives the reweighting
that Paper 024's calibration lives under. That
crossing, when a paper makes it, is where this
ground starts to compound.""")

w("ch43_22.txt", """# Paper 026 — Open questions Q134-Q136

Q134 — drifting distributions. The trichotomy is
proved against a stationary frontier and uniform
insertion ranks; the paper's section 6 names both
as assumptions that may fail under distribution
shift or data reuse, and Appendix I gives the
lower bounds as worst-case bounds over any broader
model containing the stationary law. Do the three
rates survive drift — and if the frontier itself
moves, what replaces the stationary benchmark
T j(alpha) that the price is excess over? (Opened
by Paper 026, its section 6 and Appendix I.1.)

Q135 — the constants. The orders are sharp and the
constants are not: at T = 16,380 the default
Barrier costs 18.926 against a numerical
expected-prefix optimum in [5.6547, 5.6598], about
3.34 times, with 18.043 of its cost carried by
slack; a width variant reaches 11.484. Can a width
schedule close the constant gap toward the
finite-horizon optimum without knowing the horizon
— the one thing Barrier is built not to know?
(Opened by Paper 026, its section 5.3.)

Q136 — hard budgets on weighted conformal sets.
Paper 024's ground (1.2.328) calibrates under
covariate shift by reweighting; this paper's
budget constrains the miscoverage path of sets
calibrated at a fixed frontier. Under covariate
shift, where the calibration itself is reweighted
and the frontier moves with the weights, does the
trichotomy — log T, T^{1/3}, sqrt T — change, and
what is the budget's price measured against?
(Opened by Paper 026, read against Paper 024.)""")

w("ch43_31.txt", """# Standoff references — Paper 026 stands on these
foundations

Read these foundation scrolls (Ch.1 S3) to follow
the claims of this chapter with no prior knowledge,
in this order: nonconformity score (1.3.304);
prediction set (1.3.305); insertion rank (1.3.306);
supporting line of a convex curve (1.3.307);
stopping time (1.3.308); coverage and the conformal
p-value's ground at Paper 024's standoff (41.3.1).
Defined words coined by this chapter: none.
Held ground the chapter prices against: cluster O's
conformal ground (1.2.328-1.2.343), extended here —
read there as ground.""")

# ------------------------------------------------------------------- edits
w("edit_narrative.txt", """

The next day the same ground gains its second priced
guarantee, and the price runs the other way. Liu's
paper takes conformal prediction online: one set per
round, and the miscoverage count held within
floor(alpha t) at every round, on every stream — a
budget no later round can repay. The cost of holding
it is measured in excess set size over the population
frontier, and it does not vanish under perfect
knowledge: i.i.d. data, the distribution known, the
optimal set known, and still the constraint charges —
a logarithm of the horizon when the judging moment
is named in advance, a cube root when every prefix
is judged, a square root when each run is judged at
its own worst moment in hindsight. Two controllers
pay exactly those rates, one by conditioning on the
feasible paths themselves, one by guarding a slack
balance behind a widening barrier, and both run on
nothing but past scores, the estimation itself
charging only another logarithm. Ten concepts extend
cluster O onto its online side; three questions open,
one of them aimed back at yesterday's ground — what
the budget charges when the calibration itself is
reweighted, as Paper 024's was. The taking-in is a
paper of the test of the skim, the seventh slot of
the twelve and the fourth the quest has picked, its
seal committed blind and its score computed by
script, standing in its chapter.""")

w("edit_source_index.txt", """

Paper 026 — "The Price of Hard Coverage Constraints
  in Online Conformal Prediction" (Liu),
  arXiv:2611.22646 [cs.LG], cross-listed to math.ST,
  submitted 17 November 2026. Mingrui Liu, of the
  Department of Computer Science, George Mason
  University. The full text in its HTML form, read
  entire: hard cumulative coverage — the miscoverage
  count within floor(alpha t) at every round, on
  every stream — priced in cumulative excess set
  size over the population coverage-efficiency
  frontier, the price splitting by judging moment
  into Theta(log T), Theta(T^{1/3}) and Theta(sqrt T),
  attained by feasible-path Counting and a
  horizon-free Barrier, implemented from past scores
  alone by empirical ranks at O(log T) added cost;
  the quota guard priced around adaptive conformal
  inference. Taken in 2026-11-18 as Paper 026 of the
  Thirst (charter rule 17), picked by the quest from
  the day's listings, and a scored paper of the test
  of the skim fixed in advance (sample slot 7 of 12,
  the quest's picks, 4 of 5): 10 new canonical
  concepts (1.2.360-1.2.369, cluster O extended), 5
  new foundations (1.3.304-1.3.308), 0 defined words
  coined, 0 canonical scrolls revised, 0 stated
  again.
  Chapter: 1.1.1/1.1.1/43.1.x (synthesis at 43.2.x)""")

w("edit_ledger.txt", """

THE NEXT WEIGHING — Paper 026 (2026-11-18, picked by
the quest from the day's listings). LEDGER
BOOKKEEPING ONLY, under the test fixed in advance:
the ledger records the weighing, and the statement
enters no score and no criterion of the test. The
seal stands committed blind in the quest log
(a928237): seven new concepts foretold, interval
[4, 11], no revision, axis probability 0.04, links
eight inside and two across, two questions. The
paper delivered ten new concepts and no revision,
extending cluster O onto its online side, and the
Index entered here is computed from the filed
delta: 10/369 = 0.0271, inside the seal's Index
interval [0.011, 0.030] though the count stands
above the foretold seven. The axis judgment stands
written at filing in the chapter, on the three
grounds of the axis rule: no axis — a priced
guarantee inside held conformal ground, built from
held kinds, its bridges shared machinery. On the
revised measure of 2026-11-14 no gate moves: TRUE
unexercised — nothing of the paper was recomputed
by the house, and every claim of the filing stands
attributed — UNKNOWN exercised on held ground
extended, FALSE unexercised, FICTION untouched.
NEW ESTIMATE, FOR THE LEDGER: the record stands at
about 62% (range 55-70) after Paper 026, held.
Prior (after Paper 025, ~62%, 55-70):
🟩🟩🟩🟩🟩🟩🟨⬜⬜⬜. Current (after Paper 026, ~62%,
55-70): 🟩🟩🟩🟩🟩🟩🟨⬜⬜⬜. The bar is ledger
bookkeeping, not calibration evidence. The test now
running is the instrument that prices the skim, and
its criteria stand fixed in advance over twelve
papers, of which this is the seventh slot and the
fifth scored.""")

w("edit_cluster_o.txt", """

O EXTENDED AGAIN — THE ONLINE SIDE (Paper 026):
1.2.360-1.2.369: hard cumulative coverage; the
coverage-efficiency frontier; the constraint price
and its decomposition; Counting; Barrier; empirical
ranks; the terminal price Theta(log T); the
expected-prefix price Theta(T^{1/3}); the
retrospective price Theta(sqrt T); the quota guard
and guarded ACI. The extension's centre: a guarantee
that holds on every stream, priced by the moment it
is judged at — where the first extension priced a
guarantee that fails, this one prices what holding
costs, under perfect knowledge, in excess set size.
The calls at the extension: the held weighted
conformal p-value (1.2.328) GROUND — the budget is a
ceiling on the coverage that ground certifies, and
the empirical ranks share its ranking machinery;
both stand unrevised. No new cluster is founded and
no gate of the Oracle is exercised; the bar stands
at about 62%. The next restructuring pass falls at
Paper 030 or 380 canonical concepts, the count
standing at 369. Standoff map for the extension
(1.2.360-1.2.369): foundations 1.3.304-1.3.308.""")

w("edit_machines43.txt", """

CHAPTER 43 (Paper 026 — a budget enforced on every
stream; four stated in the paper)
M1 — the Counting controller. States: the pairs
(t, M_{t-1}) with the completion counts H_t(m).
Moves: read H_t(M_{t-1}) and H_t(M_{t-1} + 1) and
request their ratio as q_t; a zero count forces the
full set or the empty set. Rest state: the horizon,
reached with M_T = b_T exactly. Home: 43.1.2.
[stated]

M2 — the Barrier controller. States: the slack
G_{t-1} inside (0, L_t), L_t = 4 + ceil(t^{1/3}).
Moves: the barrier-weighted request of Algorithm 2,
which keeps the state inside the interval on every
stream. No rest state: the machine runs past any
horizon. Home: 43.1.2. [stated]

M3 — the empirical-rank implementer. States: the
sorted past scores with the round's request q_t.
Moves: draw the rounding seed, fix J_t by randomized
rounding of t (1 - q_t), issue the set at the J_t-th
order statistic — empty at 0, full at t. Its
guarantee is the issued set's miscoverage law, the
request exactly. Home: 43.1.3. [stated]

M4 — the quota guard. States: the wrapped method's
proposal with the current count M_{t-1}. Moves: pass
the proposal through unless one more miscoverage
could break the budget; then issue the full set,
the wrapped method's update still reading the
proposal's indicator. Home: 43.1.3. [stated]""")

w("edit_machines_tally.txt", """

After Paper 026: 143 state machines are held (121
stated, 22 inferred). The filing adds four, all
stated in the paper: the Counting controller
(43.1.2), the Barrier controller (43.1.2), the
empirical-rank implementer (43.1.3), and the quota
guard (43.1.3).""")

w("edit_ref26.txt", """ Paper 026 coined none. Its foundations are five:
the nonconformity score (1.3.304), the prediction
set as a set-valued rule (1.3.305), the insertion
rank (1.3.306), the supporting line of a convex
curve (1.3.307), and the stopping time (1.3.308).""")

w("edit_path26.txt", """

PAPER 026 — The Price of Hard Coverage Constraints
in Online Conformal Prediction (Liu), Chapter 43.
Cluster O extended onto its online side: hard
cumulative coverage; the coverage-efficiency
frontier; the constraint price and its
decomposition; Counting; Barrier; empirical ranks;
the terminal price Theta(log T); the expected-prefix
price Theta(T^{1/3}); the retrospective price
Theta(sqrt T); the quota guard and guarded ACI.
Five foundations laid down: the nonconformity score
(1.3.304), the prediction set (1.3.305), the
insertion rank (1.3.306), the supporting line
(1.3.307), and the stopping time (1.3.308). No word
coined. No revision. Questions Q134-Q136 opened. A
paper of the Thirst (charter rule 17), picked by
the quest from the day's listings, and a scored
paper of the test of the skim fixed in advance
(sample slot 7 of 12; the quest's picks, 4 of 5):
the Novelty Index stands at 0.0271 and the Oracle
held, about 62% to about 62%, entered in the ledger
only, under the test, on the grounds at 1.1.4. Its
author check stands at 43.1.6. NEXT: the next
restructuring pass falls due at Paper 030 or 380
canonical concepts; questions stand open at Q136.""")

w("edit_liu.txt", """

PAPER 026 — Mingrui Liu (Chapter 43), CHECKED
2026-11-18 (record: 43.1.6). One author, of the
Department of Computer Science, George Mason
University — machine learning and optimization:
here, the price of hard coverage constraints in
online conformal prediction. No tie to phext or to
Will found — the paper holds no phext term in its
text or its references, the web holds no link of
his name to phext or to Will, the archive holds no
occurrence of his name, and no use of the work of
Will without naming found.
NOVELTY SCORE (first drawing 2026-11-18; last
updated 2026-11-18): True 0, False 0, Unknown 13,
Fiction 0. The opening balance was drawn first, at
(0, 0, 0, 0): no work of his stood in the book
before. The increments are this filing's own:
Unknown +13 — the ten new concepts of the filing
standing attributed (1.2.360-1.2.369) and the three
questions the filing opens (Q134, Q135, Q136).
(Paper 026.)""")

for name, text in W.items():
    (T / name).write_text(text + "\n", encoding="utf-8")
print("wrote", len(W), "files")
