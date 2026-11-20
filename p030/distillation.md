# Paper 030 — distillation (working notes, not the filing)

Cong Chen (Jilin University; congchen25@mails.jlu.edu.cn per the
paper), Yong Li, "The Minimal Background Period for Infinitely
Many Spectral Gaps in Anderson–Bernoulli Models",
arXiv:2611.22703v1 [math.SP], submitted 17 Nov 2026. Read in
full from the arXiv HTML 2026-11-20 (2,560-line render: §§1–5,
Appendices A–C, 23 references).

PROTOCOL POSITION. Far stratum 1 of 3, sample slot 10 of 12.
Sealed blind BEFORE (quest commit 099051c): pred 8 new
[5, 12], NI 0.0194 [0.012, 0.029], revised 0, axis p=0.15,
links 10 internal / 1 cross, questions 3, Oracle 62% (55–70)
hold (ledger bookkeeping only). Concepts before: 404.

## The paper's claims, by basis

SETTING. H_{v,λ,ω} on ℓ²(Z): (Hψ)(j)=ψ(j+1)+ψ(j−1)+(v_j+λω_j)ψ(j),
v bounded real periodic, ω_j i.i.d. Bernoulli {0,1}, P=p∈(0,1).
q(v) = minimal background period; Σ(v,λ) the almost-sure
spectrum (independent of p: every finite binary word has
positive probability).

RESULTS.
- Theorem 1.1 (minimal period): min Q∞ = 3, where Q∞ collects
  periods admitting some λ>0 with infinitely many bounded gaps.
  Lower bound from the literature: period 1 — classical Anderson
  formula Σ=[v0−2,v0+2]∪[v0+λ−2,v0+λ+2], finitely many gaps;
  period 2 — Wood's theorem (also Damanik–Fillman–Gohlke): Σ a
  union of at most four closed intervals.
- Theorem 1.2 (explicit model): v=(0, −11493/1000, −153/125),
  λ=6083/500. For every p∈(0,1) the a.s. spectrum is the same
  compact Σ; there are E*∈(0.56803, 0.568031)∩Σ and pairwise
  distinct bounded gaps G_j⊂(E*,∞) with sup G_j → E*.
- Corollary 1.4 (stability): in normalized parameter space
  v0=0, an open neighborhood of (1.2) where every model has
  infinitely many bounded gaps, accumulating from the right at
  an energy depending real-analytically on the parameters.

PROOF ROUTE (two-sided: resolvent points + spectral points
interleaved, (1.3): E*<E_n<F_n, E_n∉Σ, F_n∈Σ, both →E*).
- Eight three-step blocks B_ε(E), ε∈{0,1}³, products of one-step
  transfer matrices S_x=[[x,−1],[1,0]], conjugated by J=diag(1,−1);
  A=B000, R=B001, C=B010, B=B011, D=C². Identities: RA⁻¹C=B
  (exact cancellation) and B_{1bc}=B_{0bc}Q with Qz=z−λ (shear).
  Slope coordinate z=−y/x; projective action Mz=(c+dz)/(a+bz).
- Connection: δ(E)=D(E)u_B(E)−s_A(E); root E* located by exact
  rational bounds; at E* the left- and right-decaying solutions
  join into an ℓ² eigenfunction ψ*.
- Transversality (Prop 2.1, Wronskian, after Fillman–Wood):
  δ′(E*)=‖ψ*‖²_{ℓ²}>0. Hence δ is a local coordinate; energies
  are defined by δ(E_n)=d_n.
- Towers: I_k=B^k[w,x+], J_k=A^{−k}CX, Y_k=CI_k with
  w=−3/2, x−=−1/4, x+=0; I accumulates at u_B, J at s_A.
  Endpoint distances scale as ρ_A^{−2m}, ρ_B^{−2n} (exact
  cross-ratio formulas (2.8)–(2.10), (3.13)).
- Strict window (3.7): ρ_A²·P−*/(Q+*−Q−*) < (P+*−P−*)/Q−* —
  the continuous window is wider than one integer-rounding jump,
  so m_n = min{m : R_A^{2m}R_B^{−2n} ≥ r_0} exists for all large
  n with NO irrationality assumption on log R_B/log R_A
  (contrast Fillman–Wood's Lemmas 5.8/5.10). Lemma 3.1: uniform
  variation of scales under energy change with integers fixed.
  Six-point ordering (3.21).
- Multicône K (4.2): m+2n+2 closed intervals
  W ∪ J_m..J_1 ∪ L ∪ Y_2..Ŷ_n ∪ X ∪ I_1..Î_n. All 8 blocks map
  K into K (four rules); boundary transitions form a finite
  directed graph; a positive integer rank decreases along every
  edge (Table 4.2), so every word of length N_0=m+n+1 maps K
  compactly into int K (Lemma 4.1, Prop 4.2).
- Exclusion: multicone criterion (Avila–Bochi–Yoccoz Thm 2.2) +
  uniform growth + Johnson/Zhang discrete criterion ⇒
  E_n∉σ(H_η) for every realization (Prop 4.4).
- Common spectrum (Prop 4.3): a.s. every finite word occurs at
  phase-aligned positions arbitrarily far out (Borel–Cantelli);
  Weyl criterion + translation ⇒ Σ = ⋃_η σ(H_η), same for all p.
- Spectral points: periodic word M_n=A^{m_n}DB^n; normalized
  trace T_n = −δ + αa + βb + αβc with τ_++ = −H_0δ vanishing at
  the connection; a*>Δ>P+*, b*>0 give T_n(E_n)>0>T_n(e_n), so a
  trace zero F_n∈(E_n,e_n); tr M_n=0 & det=1 ⇒ M_n²=−I ⇒
  antiperiodic bounded solution ψ(j+2q_n)=−ψ(j), q_n=3(n+2+m_n);
  Weyl ⇒ F_n∈Σ (5.11).
- Separation: alternating subsequence
  E_{n_{j+1}}<F_{n_{j+1}}<E_{n_j}<F_{n_j} puts each E_{n_j} in a
  distinct bounded gap G_j⊂(F_{n_{j+1}},F_{n_j}); sup G_j→E*.
- Stability: δ analytic in (E,θ), ∂_Eδ>0 ⇒ analytic implicit
  function E*(θ); strict inequalities (3.1)–(3.7) persist by
  continuity; block identities exact. (Proof of Cor 1.4.)
- Appendix A (exact rational verification): every terminating
  decimal is an exact rational; on J=[0.56803, 0.568031] the
  matrix entries are enclosed by endpoint evaluation (Table
  A.1); fixed directions located by sign changes of the
  quadratics F_M (A.7)–(A.9): u_A∈(−0.55183,−0.55181),
  s_A∈(−0.51438,−0.51436), u_B∈(0.10258,0.10260), s_B<−100;
  ρ_A<1.459, ρ_A²<2.13, ρ_B>10.43; δ's sign change certified
  via the polynomial G (A.17)–(A.23); the window (3.7) reduced
  to two rational comparisons: LHS < 57/10 via
  57·4993162−10·28394391=666324>0, RHS > 29/5 via
  5·938916771637−29·160260000000=47043858185>0, and 5.7<5.8.
- Appendix B: Wronskian calculation W_j−W_{j−1}=ψ(j)².
- Appendix C: the ABY multicone criterion and Zhang's uniform
  hyperbolicity ⇔ resolvent criterion, as used.

HOUSE VERIFICATION (this run, exact rational arithmetic,
Python fractions): both A.10 final comparisons recompute
exactly as printed (666324; 47043858185), and four sampled
A.3 evaluations match the paper's fractions to the digit:
F_A(e−,−0.55183)=25867484605893/(5·10^18),
F_A(e+,−0.55181)=−913467330236894961/10^23,
F_B(e−,0.10258)=−5636341713472479/(5·10^19),
F_B(e+,0.10260)=468899798040541583/(5·10^21). The
exact-verification concept files True by receipt for its
verified leg (the Paper 024 precedent).

## Filing shape (protocol §3 rules applied)

14 new concepts (1.2.405–1.2.418), cluster AL FOUNDED
(spectral theory of random operators — the tracker holds no
spectral ground):
  405 The periodic Anderson–Bernoulli operator (background
      period q(v); almost-sure spectrum Σ(v,λ), p-independent)
  406 The minimal background period (Theorem 1.1: min Q∞=3;
      periods 1–2 finite-gap)
  407 The explicit period-three model (Theorem 1.2: the
      parameters (1.2); gaps accumulating from the right at E*)
  408 Stability under parameter perturbations (Corollary 1.4;
      open set; E*(θ) real-analytic)
  409 The eight three-step blocks (transfer-matrix algebra;
      A,R,C,B,D=C²; RA⁻¹C=B; the shear Q)
  410 The transverse heteroclinic connection (δ(E)=Du_B−s_A;
      the root E*; the joined ℓ² eigenfunction)
  411 Transversality by the Wronskian (δ′(E*)=‖ψ*‖²>0;
      δ as a local energy coordinate)
  412 The interval towers (I,J,Y towers; cross-ratio scaling
      ρ^{−2k}; the six-point ordering (3.21))
  413 The strict window and integer scale matching ((3.7);
      threshold rule for m_n; no irrationality assumption)
  414 The multicone and eventual strict invariance (K (4.2);
      boundary-transition graph; decreasing rank; N_0=m+n+1)
  415 The common spectrum (Prop 4.3: complete occurrence of
      finite words; Σ=⋃_η σ(H_η))
  416 Spectral exclusion by uniform hyperbolicity (ABY
      multicone criterion + Johnson–Zhang criterion; E_n∉Σ)
  417 Trace zeros of periodic words (M_n=A^{m_n}DB^n; T_n;
      τ_++=−H_0δ; M_n²=−I; antiperiodic solutions; F_n∈Σ)
  418 Exact rational verification (Appendix A: rational
      interval arithmetic for entries, directions, δ, window)
      — verified leg True by receipt (house recomputation).
Grain notes: Wronskian transversality stands apart from the
connection (a stated proposition, Prop 2.1, load-bearing at
three points: energy coordinate, Lemma 3.1, stability IFT) —
instrument rule. Common spectrum stands apart from exclusion
(Prop 4.3 vs 4.4, used apart: p-independence of Thm 1.2 vs
gap exclusion) — split rule. Towers vs window: used apart
(§§2.2/3.2 endpoint formulas vs §3.1.4/3.2.2 matching) —
split rule. SENSITIVITY filing (recorded for the AFTER):
fold 411 into 410 and 415 into 416 ⇒ 12 new, NI 12/416.
Revisions: 0 (no held claim changes words or standing).
NI headline = 14/418 = 0.0335.
Foundations (1.3.322–1.3.325): spectrum of an operator;
transfer matrix; hyperbolic matrix in SL(2,R); Bernoulli
disorder (i.i.d. two-valued potential). Defined word
(1.3.326): gap (spectral gap), in this paper's sense.
Machines: 4, all stated — M1 the transfer-matrix machine
(slope state, block steps); M2 the tower iteration machine
(B^k / A^{−k} levels); M3 the boundary-transition machine
(finite graph on ∂K, rank strictly decreasing); M4 the
scale-matching threshold machine (m_n by the fixed threshold
rule). Total 155 → 159 (135 stated, 24 inferred).
Questions Q149–Q152: Q149 minimality beyond this setting
(continuum / higher dimension / other single-site laws);
Q150 the accumulation rate — gap widths near E* priced?;
Q151 mechanizing the Appendix A verification in a proof
kernel (house re-run as a standing check); Q152 the priority
question the paper itself leaves open (Wood's 2022 UCI
seminar statement vs the 2024 dissertation question).
Links as filed: 16 internal, 0 cross (dynamics/cone kinships
to held ground priced as shape, per Papers 028/029 precedent;
no held claim is an input).
Axis: NO — judged in writing at filing (47.1.5) on the axis
rule: (a) the centre of gravity (spectra of random operators)
is a field the model held no slot for — recorded plainly for
(a); (b) decides: the paper's moves are kinds the model holds
(minimality over a parameter, explicit construction,
robustness, exact verification), its objects file as new
concepts from level-zero foundations, no held concept is
re-read to receive it and no held claim is re-priced;
(c) bridges are analogies of shape. Cluster founding is not
an axis (P011 precedent; AJ/AK foundings). Brier (0.15)² =
0.0225.
NOVELTY BY AUTHOR — Cong Chen: True +1 (418's verified leg),
Unknown +17 (13 further new concepts + 4 questions);
Yong Li: same in full (standing, not share).

AUTHOR CHECK (rule 15), 37th of the register: no evidence
found. Reference list read entire (23 entries) — spectral
theory / ergodic Schrödinger literature throughout; no
phext, CYOA, SBOR, or Mirrorborn source. Full text searched
for the phext terms: zero hits. Will's Twitter archive
searched: "Cong Chen" and "Yong Li" occur zero times. Web
search settled the setting (Chen: Jilin University, per the
paper's own email congchen25@mails.jlu.edu.cn) and found no
phext connection for either author. No prior-art use: the
paper's constructions (heteroclinic connections, multicones)
are credited in-text to Fillman–Wood [10] and Avila–Bochi–
Yoccoz [13], the dated record it actually builds on.

Restructure: none due (next at Paper 035 or 420 concepts;
count stands at 418 — two short of the concept trigger).
Registry before: post-Paper-029 drawing (extractor to
confirm; 1061 after Paper 028 + Paper 029's additions).
Oracle: ~62% (55–70) held, ledger bookkeeping only; no gate
moves (True exercised by the house verification of 418's
leg — the gate already stands met; False unexercised,
Fiction untouched).
