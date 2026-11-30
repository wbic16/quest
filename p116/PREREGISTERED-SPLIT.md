# Paper 111 — pre-registered registry split (written before drafting, from the paper's bytes)

Run: THIRST FOR KNOWLEDGE daily quest, 2026-11-30, listings pick —
arXiv:2611.36890v1 — Do Ngoc Tuan & Dao Quang Hiep, "Optimal recovery
from moments and polynomial-time density estimation for Gaussian
location mixtures" (math.ST, submitted 2026-11-27). Blind seal
committed before download: thirst-quest commit 5a5b808 (NI 0.0090
[0.006, 0.013], new 11 [7, 16], rev 0, axis p=0.05, links 10 internal /
3 cross-cluster, 3 questions, Oracle 62 [55, 70] hold — ledger
bookkeeping only). Files as Paper 111, Chapter 127 — the blocked
ePrint ingestion (Liu, Zhang & Ren) re-slots to Paper 112 / Chapter
128 (see p112/BLOCKED.md, updated by this pass). Post-sample paper:
the pre-registered sample closed 12/12 on 2026-11-24 (verdict FALSE);
the protocol's §3 filing rules and §4 script scoring are kept
voluntarily, as in Papers 105–109. LEAN IS BANNED (Will, 2026-11-29):
no Lean leg runs in this pass; the registry is regenerated as data
only, and no re-proof is attempted or claimed.

Entering state (verified first-hand on before.phext, sha256
01d73e96242eac450eb37f06aa3cf40b725e60b46603544f4b6daa793015f3eb;
2,676 scrolls): registry by this pass's own extraction (p115
extractor run on the live bytes) 2,676 — True 692 (454 stipulated /
238 verified); Unknown 1,975 (attributed 1,788 / open 97 / synthesis
88 / estimate 2); False 2; Fiction 7. NOTE, recorded not smoothed:
the book's printed drawing at 1.5.3 (drawn at the p115 filing from
its candidate bytes, sha 662e5a42…) reads True 693 (455/238) and
Unknown 1,974 (1,785/98/89/2) — the live book was rebuilt after that
drawing (research-tracker commit 68fc62c, 2,676 scrolls, sha
01d73e96…), and extraction on the live bytes reclassifies three
scrolls (one stipulation, one synthesis, one open → attributed).
This filing's counts are drawn from the live bytes, and its §4
drawing supersedes. Concepts 1,214 (1.2.1–1.2.1214). Questions
through Q491. Author checks through #116. Machines 381 (343 stated /
38 inferred). Papers 109 filed (Paper 110's slot held by the blocked
ePrint ingestion). Frontier pool 1,191.

## New concepts: 17 (1.2.1215–1.2.1231), all Unknown/attributed

- 1.2.1215 the tail-budget recovery problem — the class
  C_{s,d}(B) (∫ e^{|u|²/(2s)} dν ≤ B) and the minimax TV recovery
  error E_{N,d}(s,B) from moments through degree N (§§1.1, 4.2) —
  the problem both halves of the paper price
- 1.2.1216 the criticality barrier — Theorem 3.1: Hermite
  truncation's worst-case L¹ error is of exact order
  s^{N/2}/√N over the tail-budget class, diverging uniformly for
  s>1; part (a)'s translate bound is the leak floor every
  selection rule obeys (§3)
- 1.2.1217 the conformal taper — Definition 4.1 + Theorem 4.2:
  the negative-binomial weights Λ_n on the original Hermite
  levels, from the conformal change of variable s(z); pointwise
  error 4(v′+1)kK·exp((R+2v′τ)²/v′ − (A+1)/(4(v′+1))) under a
  profile (§4.1) — instrument rule: the taper is used at every
  distinct point of the argument (cells, anchored reduction,
  the learner), so it stands alone
- 1.2.1218 the rational taper — Proposition 4.4: the
  (an/2)_j weights at p the least odd integer with
  2^p ≥ 8v′+1; error 2^{p+1}kK·exp(R²/(2v′) + pτ²/2 −
  (A+1)/2^{p+1}) (§4.1) — split from 1.2.1217 under the split
  rule: the paper uses the two tapers apart (the learner uses
  only the rational taper; §12.1 prices them against each other)
- 1.2.1219 the sharp Mehler rate — Theorem 4.5: E_{N,d}(s,B)
  has exponential base q = √(s/(s+2)) whenever d = o(N), by the
  diagonal Mehler expansion of the Gaussian channel between
  variances s/2 and 1+s/2 above and the moment-annihilating
  derivative g_v^{(m)} below; least sufficient degree
  ~ 2 log(1/ε)/log(1+2/s) (§4.2). Corollary 4.6 (moments
  through 2k−1 identify k-atomic laws) and Example 4.7 fold in
- 1.2.1220 dimension-uniform recovery — Proposition 4.9: a
  single polynomial reconstruction with E ≤ B·R^{−(N+1)},
  R² = (√((2+v)²+4) − 2)/v, v = s/2, in every dimension;
  Propositions 4.11 (the proportional-dimension envelope) and
  4.12 (radial witnesses, best base strictly below q) fold in —
  one question (the base when d grows with N) priced three ways
  in one section-passage, the envelope and the witnesses never
  spent apart from the uniform bound's gap
- 1.2.1221 the one-dimensional exact order — Theorem 4.10:
  E_{N,1}(s,B) ≍ m^{−1/2} q^m, m = N+1, attained by a linear
  reconstruction extrapolating each missing coefficient from
  the last observed coefficient of its parity along the Hermite
  recurrence (§4.4)
- 1.2.1222 recovery from a noisier response — Corollary 4.8:
  from n draws of ν*g_t, expected TV error with estimation term
  a_t^A√(M_t D_A/n) and approximation term at base
  r = √(s/(s+1)); rate exponent
  γ = log(1+1/s)/(2 log(1+t/s)), γ = 1/2 at t = 1 (§4.2)
- 1.2.1223 thinned cells and the profile — Proposition 2.1:
  Gaussian thinning splits each observation into two independent
  views; the first assigns cells by nearest anchor, the second
  estimates; a cell law ν_m carries profile (K, R, v′) with
  leak bound π_i(m) ≤ exp(−(|μ_i−a_m|−r_i)₊²/16) (§2.3).
  Lemma 2.2 (multi-thinning) folds in
- 1.2.1224 thinned tensor trains — Theorem 7.3: the nested
  low-rank subspaces (rank ≤ k) learned level by level from
  independent parts (Algorithm 1, capped Jacobi of §5.2), giving
  every Hermite level to η₀√(n!) at cost
  poly(d,k,K,1/η₀,1/δ)·e^{O(R²+v′A)} (§7). Proposition 7.4
  (the evaluator's exact orthogonal error identity) and
  Proposition 7.6 (the minimum-variance floor for an unbiased
  response score) fold in — the train's own accounting, spent
  only inside §7's construction
- 1.2.1225 the anchored reduction — Theorem 6.1: rejection
  sampling from the anchor Gaussians with the clipped taper
  evaluator as acceptance ratio turns per-cell evaluators with
  E| r̃_m − q_m(h̄) | ≤ η into a sampler within 8η of F, at
  acceptance ≥ (1−7η−6η²)/((1+η)c) (§6). Proposition 6.3 (the
  exact loss of rejection from fixed anchors; exact sampling
  iff the anchors' convex hull holds every mean) folds in
- 1.2.1226 the clipped pair test — Lemma 8.1: the complex
  statistic |Π_{Ŝ_n} W^{⊗n}|² on a thinned difference, with the
  norm gate ρ_g, declares same-component pairs far with
  probability ≤ (32k²E₀+1)e^{−n} and separated pairs near with
  probability ≤ 5e^{−n} (§8.1). Lemma 8.2 (one tier: anchors
  within (2+1/32)S₀ of every component of weight ≥ w) folds in
- 1.2.1227 the weight-adaptive cover — Theorem 8.3 /
  Algorithm 3: tiers at w = 2^{−u} return ≤ k(U+1) anchors with
  r_i² ≤ 164 log(Q_c^{12}/w_i), Q_c = 2dk/δ_c, for every
  component of weight ≥ 2^{−U}, at cost polynomial in
  d, k, 2^U, 1/δ_c (§8.3)
- 1.2.1228 the constant leak variance — Proposition 8.4:
  w_i π_i(m) ≤ Q_c^{12} exp(−D²/180) for every anchor, so every
  positive-mass cell of the truncated mixture has profile
  (Q_c^{12}/(ZP(m)), 0, v_*) with v_* = (164+16)/2 = 90,
  independent of U, d, k, δ_c (§8.3) — split from 1.2.1227
  under the split rule: the profile is spent apart, at every
  joint of §9's fit, where the cover itself is not
- 1.2.1229 the polynomial learner — Theorem 9.1 (Theorem B,
  real-number model) + Theorem 10.1 (median amplification) +
  Theorem 10.2 (the bit model on rounded observations):
  an improper sampler within ε of F at sample and arithmetic
  cost poly(d, k, 1/ε)·log(1/δ), explicit fitting exponent
  C = 323,931,865,088 at v_* = 90 (Remark 9.2), where the best
  previous no-separation bound was quasi-polynomial (§§9–10).
  Corollary 9.3 (unknown common spherical variance, by pilot
  bracketing and holdout selection), Proposition 9.4,
  Proposition 10.3 and Corollary 10.4 fold in — the learner's
  own extensions and floors, stated inside its two sections
- 1.2.1230 posterior centroids and the observable certificate —
  Proposition 11.1: the centroid mixture of any partition is
  within φ(1)·V of F, V the dispersion, the constant sharp;
  Proposition 11.2: the certificate B̂, computed from held-out
  responses alone, upper-bounds a fitted partition's TV error
  simultaneously over a menu (§§11.1–11.2). Corollaries 11.3
  and 11.4 fold in
- 1.2.1231 positive reconstruction and the visible cumulant
  order — Proposition 11.5: from moments to order m with error
  η√(j!), a positive atomic π with W₁ and TV bounds at
  logarithmic accuracy in η; Theorem 11.7: the joint cumulants
  of orders 3…2k see exactly the mean span S under an unknown
  common covariance, and no smaller order suffices uniformly
  (§§11.3–11.4). Corollary 11.6 folds in

No foundation laid (the paper assumes its Gaussian/Hermite
machinery as standard). No revision: the held mixture / moment /
minimax scrolls stand exactly as filed — the paper prices a new
model class (common spherical covariance, exponential tail
budget) and a new learner beside the held machinery; under the
revision rule a parallel price is a new concept, never a revision
(the seal foresaw 0; the Paper 105/107/109 phantom shape).

## Chapter 127 scrolls (9 additions)

- 127.1.1 delta — Unknown/attributed
- 127.1.2 formal core — Unknown/attributed
- 127.1.3 house check — **True/verified** (override; the
  recomputations only: q = √(s/(s+2)) at s = 2 is 1/√2 = 0.7071
  inside Example 4.7's printed bracket [0.6661, 0.7294] at
  m = 64; Proposition 4.9's R at s = 2 is √((√13−2)) with
  1/R = 0.7892 against the printed 0.789 and B·R^{−64} =
  5.261×10⁻⁷ against the printed 'below 5.27×10⁻⁷'; v_* =
  (164+16)/2 = 90; the taper's p at v_* = 90 is 11; Remark
  9.2's exponent recomputes exactly — J = 194,670,592,
  G = J·lg(4368) = 2,530,717,696, C = 128G = 323,931,865,088 —
  and its v′ = 8 floor 794,787,840 against the printed
  7.9×10⁸; the diagonal Mehler identity at d = 1, b = 0.5,
  y = 0.7 closes to 1.359578 on both sides; Corollary 4.8's
  γ at (s, t) = (2, 1) is 1/2 as printed in §1.3, and at t = 2
  is 0.2925 > 1/4; Example 3.2's leaks Φ(−√N) at
  N = 4, 8, 16, 32 are 0.0228, 0.00234, 3.17×10⁻⁵, 7.71×10⁻⁹
  against the printed 2.3×10⁻², 2.3×10⁻³, 3.2×10⁻⁵, 7.7×10⁻⁹;
  §12.1's foreign-assignment probabilities at D = 4, 6, 8, 10
  recompute to 0.17139, 0.03682, 0.00505, 0.00044 against the
  printed 0.17139, 0.03682, 0.005049, 0.000437)
- 127.1.4 caveats — Unknown/attributed
- 127.1.5 open questions — Unknown/open (Q492–Q495)
- 127.1.6 author check #117 — **True/verified** (override; NO
  EVIDENCE, bounded as stated: phext-system terms at zero
  entire in the held text; both authors new by full name —
  neither name occurs anywhere in the book before this filing)
- 127.2.1 synthesis — Unknown/synthesis (cluster O extended;
  J declined 55th; infrastructure declined 39th)
- 127.2.2 cluster ruling — Unknown/attributed
- 127.3.1 references/frontier — Unknown/attributed (census:
  46 references — 0 filed, 0 in-queue (every surname hit
  adjudicated a namesake by full name and title), 46 new at
  would-be ranks 1,192–1,237; pool 1,191 → 1,237)

## Machines: +3 stated (381 → 384; 346 stated / 38 inferred)

The real-number machine (Definition 5.1) is the work's stated
model of computation, named in the delta without a new entry
(it is the frame the learner's costs are stated in, as the
Bayes filter was Paper 109's benchmark). Three machines drawn
as stated: the thinned tensor-train machine (train one level
per fresh batch; capped Jacobi; threshold and capture); the
cover-tier machine (train the pair test, draw references and
neighbours, keep eligible far-apart references, average the
held-out views); and the anchored rejection sampler (propose
from the anchor Gaussians, accept by the clipped evaluator,
cap the trials). No machine is inferred at this filing — the
delta record's machine line reads [synthesis] only in the
standing sense that the pass's own naming of the three is the
house's drawing-out; the machines themselves are the paper's,
stated. (Recorded plainly: the brief's '[synthesis] if
inferred' does not apply; all three are stated by the work.)

## Axis, judged in writing at filing time, before scoring

(a) The paper's centre of gravity is a field or kind of
quantity with no held slot — NO: Gaussian mixtures, the method
of moments, Hermite analysis and minimax recovery are held
ground (cluster O holds the statistics of judging and
estimating from data; the builder counts mixture ×82, moment
×168, Hermite ×25, minimax ×13). (b) A held concept merely
re-read to receive it — not applicable in the axis direction:
the paper is received by shared machinery. (c) Its bridges are
analogies of shape rather than shared machinery — NO: thinning,
covering and Hermite expansions are the machinery itself.
Axis actual: NO.

## Sensitivity filing (permitted alternative, scored both ways)

Fold the rational taper (1.2.1218) into the conformal taper
(1.2.1217) — one taper concept at the coarser grain — and fold
the two complement concepts (1.2.1230, 1.2.1231) into a single
complements concept: 15 new concepts, NI 15/1229 = 0.0122.
Headline stands on the first filing (17 new, NI 17/1231 =
0.0138).
