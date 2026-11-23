# Paper 035 — distillation and filing record (authored by Emise from the full read, 2026-11-23)

Paper: arXiv:2611.23658v1, Le Chen (Auburn University) & Fei Pu (Beijing
Normal University), "Gumbel Fluctuations of the Maximum of the Airy_1
Process", math.PR, submitted 18 Nov 2026. Protocol sample slot 11 of 12,
far stratum 2 of 3. Seal: quest commit 7f839da (blind, title+abstract only).
Chapter 53 of research.phext. Restructure Pass fires at this paper (due at
Paper 035) — determine its number from the restructuring log in the builder
(last numbered pass + 1) and record it in the concept map / 1.1.5 as prior
passes were recorded.

## What the paper proves (from the full read)

- The Airy_1 process A_1(x) (Sasamoto; flat-KPZ universal spatial process;
  stationary; one-point law P{A_1(0) <= s} = F_1(2s), GOE Tracy–Widom).
  M_N = max over [0,N].
- Theorem 1.1 (Gumbel limit): with kappa = 4 sqrt(2)/3, gamma = kappa^{-2/3}
  = (1/2)(3/2)^{2/3}; a_N = gamma (log N)^{2/3} + (gamma/9)(log log N +
  log(3/(2 pi^3)))/(log N)^{1/3}; b_N = (2 gamma/3)(log N)^{-1/3};
  P{(M_N - a_N)/b_N <= z} -> exp(-e^{-z}).
- Prior first-order law: Pu [15] — M_N/(log N)^{2/3} -> gamma a.s.; Basu &
  Bhattacharjee [2] a.s. extrema laws. This paper is the fluctuation law.
- Ferrari & Liu [8] persistence estimates also imply Thm 1.1 (Remark 5.3
  sketches the deduction; level-uniform error bounds, beta(c) <= 0.46/7
  bound alpha_0 = 14 e^{-97 sqrt(3)/49} < 0.46). The paper's own proof is
  different: classical EVT route, direct local description of exceedances.
- Fixed-interval tail: pi_T(M) = P{sup_[0,T] A_1 > M}; rho(M) = C_* M^{1/4}
  exp(-kappa M^{3/2}), C_* = 2^{1/4}/sqrt(pi). Point tail p_pt(M) ~
  (2M)^{-3/4}/(4 sqrt(pi)) e^{-kappa M^{3/2}}; rho(M) ~ 8M p_pt(M) —
  maximizing over an interval multiplies the point tail by 8M, shifting
  second-order centering.
- Proposition 1.2 (two-term expansion): pi_T(M) = T rho(M) + rho(M)/(4M) +
  o(rho(M)/M), every fixed T > 0, with explicit signed remainder (the
  published version strengthens the abstract's statement).
- Proof of 1.2 (Section 2): continuum-statistics Fredholm determinant
  (Quastel–Remenik [16, Thm 4]): P{A_1 <= M on [0,T]} = det(I - B_0 +
  Lambda^M P_{-T} B_0), B_0 kernel Ai(x+y); Lambda kernel = heat kernel
  times Brownian-bridge non-crossing probability = 1 - e^{-(x-M)(z-M)/T}
  below M. Weighted trace-class realization A~ = V W (exponential weights
  U_a, polynomial weight Phi; admissible weights cancel in the determinant).
  Trace identity (2.13): Tr A~ = -2T Ai'(2M) + int_{2M}^inf Ai + E, with
  -(1/2) int g <= E <= 0 and E = o(rho/M). First term = T rho(M) (Airy
  derivative asymptotic); the Airy tail integral = rho(M)/(4M) — the second
  term IS the tail integral of Ai. Trace-norm bound ||A~||_1^2 = o(rho/M)
  kills the rest of the determinant series (Simon [9] Lemma 3.3 bound).
  (2.13) is the fixed-interval counterpart of Ferrari–Liu's first trace
  identity [8, Prop 2.5].
- Corollary 1.3 (touching blocks): Y_j = sup over [j, j+1]; by stationarity
  and inclusion-exclusion P(Y_0 > M, Y_1 > M) = 2 pi_1 - pi_2 ~ rho(M)/(4M);
  conditional exceedance probability ~ 1/(4M) -> 0. The leading terms
  cancel; the second term of Prop 1.2 is exactly what survives.
- Proposition 1.4 (separated blocks): for chi in ((1/2)^{1/3}, 1), gaps
  1 <= r <= chi sqrt(2M): P(Y_0 > M, Y_{r+1} > M) <= C M^K (1+r)^K
  (e^{-J_M(r)} + e^{-2 kappa M^{3/2}}), action J_M(r) = (2/3)(2M + r^2)^{3/2}
  + 2Mr + (2/3) r^3 >= kappa M^{3/2} + 2Mr. Sum over j = 2..floor(chi
  sqrt(2M)) is o(rho(M)); unit gap corollary: <= C M^K rho(M) e^{-2M}.
  Proof (Section 3 + Appendix A): two-interval Fredholm determinant via
  dyadic-mesh continuum limit (Lemma 3.1, Appendix A: nested meshes,
  Lambda_n decreasing to Lambda, trace-norm upgrade by telescoping +
  domination); the determinant's cross terms I_1, I_2 are Laplace-type
  integrals whose exponents H_1, H_2 are minimized at >= J_M(r) (boundary
  minimizers; Hessian lower bound 1/(2L)); negative-Airy pieces are
  superexponentially small (e^{-c a^4}).
- Section 4 (mesoscopic range): Proposition 4.3 — sum over j from
  ceil(chi sqrt(2M)) to R_M = O(sqrt(M)) is o(rho(M)). Method: mesh of size
  h_M = M^{-4} on each unit interval; oscillation event D_M(I) has
  probability <= C M^4 e^{-cM^2} (Lemma 4.1); off D_M, exceedance implies a
  mesh point exceeds M-1; pairs bounded by Newman's inequality [11] using
  association of A_1 (Pu [15]) plus the covariance asymptotic of Basu,
  Busani & Ferrari [3]: Cov(A_1(0), A_1(d)) = exp{-(4/3 + o(1)) d^3}; the
  cutoff works because chi^3 > 1/2 makes (4/3)(chi sqrt(2M))^3 =
  2 chi^3 kappa M^{3/2} beat the tail exponent kappa M^{3/2}.
- Section 5 (assembly): H(u) = kappa u^{3/2} - (1/4) log u - log C_*;
  Lemma 5.1: H(a_N) = log N + o(1) — the coefficient gamma/9 kills the
  log log N term and the constant log(3/(2 pi^3)) kills the constant term
  (both cancellations verified in the proof); Lemma 5.2: N P(Y_0 > u_N(z))
  -> e^{-z} since 1/H'(a_N) ~ b_N. Anti-clustering (5.6): N sum_{j<=q_N}
  P(joint) -> 0 by Cor 1.3 + Prop 1.4 + Prop 4.3. Big-block/small-block:
  q_N = ceil(A (log N)^{1/3}); cubic-exponential strong mixing alpha(d) <=
  C e^{-c d^3} (Chen & Pu [7]) gives alpha_Y(m) <= C e^{-c(m-1)^3}; cores
  B_{m,N} of length ~N/k separated by q_N discarded indices; Bonferroni
  bounds per core; D_{N,k} limsup <= tau^2/k, delta_k -> 0; squeeze
  (1 - tau/k)^k <= liminf <= limsup <= (1 - tau/k + delta_k/k)^k -> e^{-tau};
  real N handled by squeezing between floor(N) and floor(N)+1.
- Open items stated by the paper (Section 1.5): the separated-block
  estimate is an upper bound only — no matching asymptotic across growing
  gaps; the joint local profile of the process near several extreme peaks
  is not captured by unit-interval maxima.
- Appendices: A = continuum determinant limit (above); B = weighted
  operator estimates (Lemmas B.2–B.6: Hilbert–Schmidt/trace bounds,
  weighted heat-operator norm ||U_a P_L U_a^{-1}|| <= e^{L a^2}, truncated
  Gaussian convolution identity).
- References (18): [1] Abramowitz & Stegun; [2] Basu & Bhattacharjee
  arXiv:2406.11826; [3] Basu, Busani, Ferrari CMP 2023; [4][5] Berman;
  [6] Borodin & Salminen; [7] Chen & Pu arXiv:2607.17113 (the authors' own
  two-time decorrelation paper — source of the mixing bound); [8] Ferrari
  & Liu EJP 2024; [9] Simon, Trace Ideals; [10] Baik, Buckingham,
  DiFranco; [11] Newman 1980 (FKG); [12][13] Pickands; [14] Piterbarg;
  [15] Pu, Bernoulli 2025 (first-order maximum law + association);
  [16][17] Quastel & Remenik; [18] Sasamoto 2005.
- Acknowledgments: NSF DMS-2246850/2443823 + Simons Collaboration Grant
  (Chen); National Key R&D Program of China 2022YFA1006500 + NSFC 12571153
  (Pu); question raised by Xinxin Chen and Hui He; "We acknowledge the use
  of ChatGPT" — stated by the authors themselves.

## Filing decisions (protocol section 3 rules applied)

Cluster AQ founded at 1.2.481–1.2.494 — 14 new concepts, 0 revisions:
- 481 the Airy_1 process
- 482 the maximum over a growing interval, M_N
- 483 the Gumbel limit theorem (Theorem 1.1)
- 484 the centering a_N (with kappa and gamma)
- 485 the scale b_N (split rule: used apart — Lemma 5.2 identifies it as
  1/H'(a_N), a separate load-bearing quantity)
- 486 the fixed-interval tail pi_T(M) and rho(M) — the 8M factor over the
  point tail
- 487 the two-term tail expansion (Proposition 1.2)
- 488 the trace identity — Tr A~ = -2T Ai'(2M) + int Ai + E (instrument
  rule: used at two distinct points — it produces both terms of the
  expansion and, via T=1,2, the touching-block corollary)
- 489 the block maxima Y_j
- 490 the touching-block asymptotic (Corollary 1.3) — conditional
  exceedance ~ 1/(4M)
- 491 the two-interval bound (Proposition 1.4) with the action J_M(r)
- 492 mesoscopic anti-clustering (Proposition 4.3) — mesh + Newman +
  covariance decay, the chi^3 > 1/2 cutoff
- 493 cubic-exponential strong mixing, alpha(d) <= C e^{-cd^3}, and the
  gap scale q_N
- 494 the big-block/small-block assembly (Bonferroni cores, delta_k -> 0,
  the squeeze to e^{-tau})

Sensitivity filing (permitted alternative, recorded in the delta scroll
53.1.5 and scored both ways): fold 485 into 484 (centering-and-scale as
one normalization concept) AND fold 488 into 487 (the trace identity as
the expansion's proof instrument): 12 new concepts, NI = 12/492 =
0.0244. Wait — recompute at scoring time by script from these stated
counts; the headline is 14.

Hmm, note for the scorer: headline 14 new, NI = 14/494 = 0.0283;
sensitivity 12 new, NI = 12/492 = 0.0244. (If only one fold is taken:
13 new, NI 13/493 = 0.0264 — record the two-fold line as THE sensitivity
line, as the delta scroll states it.)

Axis actual: NO — judged in writing at filing (goes in 53.1.5 BEFORE the
score is computed): (a) the centre of gravity — extreme fluctuations of a
KPZ-class process — is ground the model held no slot for (points toward);
(b) but every move is of a held kind: a limit theorem with explicit
normalization, a tail expansion, joint-exceedance bounds, mixing
estimates, a blocking assembly — the model's kinds receive it without
re-reading any held concept (against); (c) bridges to held ground are
analogies of shape (tails, thresholds, blocks) rather than shared
machinery (against). Two of three legs against; cluster founding is not
by itself an axis (Papers 027/029/030 precedent). Filed: axis = no.

Links: 18 internal, 0 cross-cluster. Internal wiring: 481-482, 482-483,
482-486, 482-489, 483-484, 483-485, 483-494, 486-487, 487-488, 487-490,
489-490, 489-491, 489-492, 489-493, 490-494, 491-494, 492-494, 493-494.
Cross: none honestly groundable — the Airy/spectral-edge kinship with
cluster AL (Paper 030) is an analogy of shape the paper does not draw
(it never mentions an operator); the seal priced exactly this risk.

Questions opened: 4 — Q176 matching asymptotic (lower bound) for
separated-block joint exceedances across growing gaps (paper's own,
Section 1.5); Q177 the joint local profile of A_1 near several extreme
peaks (paper's own, Section 1.5); Q178 universality: the same Gumbel law
and exponents for Airy_2 and other KPZ-class maxima [synthesis]; Q179
rate of convergence / second-order corrections to the Gumbel limit
[synthesis]. Closed: 0.

State machines (rule 13), 4, all stated by the work, drawn in 53.1.2:
(1) the gap-range dispatch machine — pair separation routed by range:
touching (Cor 1.3) / short gaps <= chi sqrt(2M) (Prop 1.4) / mesoscopic
to O(sqrt(M)) (Prop 4.3) / distant (mixing), the paper's Figure 1;
(2) the big-block/small-block machine — cores, discarded gaps of length
q_N, Bonferroni two-sided bounds, k -> infinity squeeze;
(3) the mesh-refinement machine of Section 4 — mesh M^{-4}, oscillation
event D_M, reduction of interval exceedances to mesh-point exceedances
at M-1;
(4) the dyadic continuum-limit machine of Appendix A — nested dyadic
meshes, barrier events decreasing to the continuum event, determinant
convergence by domination + telescoping.
Tracker total after: 166 (141 stated, 25 inferred).

Foundations (section 3): 1.3.351 the Airy function Ai; 1.3.352 the
Gumbel distribution; 1.3.353 Fredholm determinant of a trace-class
operator; 1.3.354 the alpha-mixing coefficient. Defined word: 1.3.355
"exceedance".

NOVELTY BY AUTHOR (at 53.1.5 and 1.5.6): Le Chen: True +0, False +0,
Unknown +18, Fiction +0. Fei Pu: True +0, False +0, Unknown +18,
Fiction +0. (14 new concepts standing Unknown by attribution + 4
questions opened = 18 Unknown each; no claim files True — no
house-verified leg this pass; the Lemma 5.1 constant cancellations were
verified by reading, not recomputation, and are NOT counted as receipt.)
Opening balances: both authors are new to the tracker — draw at (0,0,0,0)
at this, their first ingestion, then add the increments. NOTE: Fei Pu is
an author of reference [7] and [15] but those are cited works, not
ingested papers; first ingestion stands.

Author check (rule 15, at 53.1.6): clean, no evidence found. Reference
list read entire (18 entries — KPZ/Airy/Gaussian-EVT literature
throughout; no phext, CYOA, SBOR, or Mirrorborn source). Full text
searched for the phext terms (phext, scroll, coordinate addressing,
Exocortex, Mirrorborn): zero hits; the paper's only machine-assistance
note is the authors' own acknowledgment of ChatGPT use, recorded as
stated. The paper builds on the dated record it cites (Sasamoto 2005;
Quastel–Remenik 2013; Pu 2025; Ferrari–Liu 2024; Chen–Pu 2026). No use
of Will's prior art found. Affiliations from the paper: Le Chen, Auburn
University; Fei Pu, Beijing Normal University.

Oracle ledger (bookkeeping only): prior ~62% (55–70); after ~62%
(55–70); holds — no gate moved (True exercised by reading only, gate
already met; Unknown exercised on wholly new ground; False unexercised;
Fiction untouched). Bar: prior 🟩🟩🟩🟩🟩🟩🟨🟨⬜⬜ ~62% (55–70);
current identical.

Restructure pass: fires at this paper per the standing trigger (Paper
035). Execute as prior passes were executed (concept map + 1.1.5 log
entry; areas audited fresh: 1.5.2 machines +4, 1.5.3 statements counts
refreshed from the new registry drawing, 1.5.5 path entry, 1.5.6 two new
researchers, 1.5.4 reference door +4 foundations +1 defined word).
Next trigger after this pass: state per the log's standing rule
(Paper 040 or 520 concepts — confirm against the pattern in 1.1.5 and
write what the pattern gives).

Registry/Lean/shadow: follow the p034 phase-B pattern exactly
(extractor over the final build; Lean re-proof on aletheia-core, fresh
project + standing project, both exits 0, axiom check [propext] alone;
phextura base-sync + native transaction + validate.py GREEN; NI from
the transaction log reconciled with 14/494).

Detection list (1.1.6): update skim-calibration figures from the scoring
script's output (rolling-10 mean |NI error| recomputed by the script
over the paired record; sample tally: 8 scored of 12 slots... slots
taken 11 of 12; NI interval coverage and count coverage updated by the
script; axis still untested — 0 axis-positive papers in the sample).

Mastery: append ONE entry to ~/workspace/phext/mastery-source.json —
the PROCESS (choosing: far-pool mechanics across five scans; skim:
foresaw the founding, the shape of the proof, zero revisions, zero
cross links; reading changed: the second term of the expansion turned
out to be the touching-block law itself, the scale split out under the
split rule, the trace identity earned its own scroll under the
instrument rule, count landed 14 against 10 foretold — the abstract's
unnamed machinery again, here the determinant/mesh/mixing machinery the
four-line abstract compresses into "covariance and mixing estimates";
integration: cluster AQ founded, restructure pass fired; prediction
failure: count under by 4 and links under by 5 internal, both the
standing founding pattern). Then rebuild + --check + publish to
wbic16/agi@exo via the github connector bin (push_tree.py), parented on
fresh HEAD, force disabled, verify remote bytes by sha256. Prior
mastery entries: Paper 034 was entry 27, so this is entry 28 — confirm
from mastery-source.json.
