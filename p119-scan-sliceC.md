# Thirst for Knowledge — Paper 119 scan, Slice C (2026-12-02)

Scope: math.FA, math.CA, math.DG, math.SP, math.CT, math.MG, math.SG,
math.HO, math.KT, math.GM, math.IT (cs.IT cross), plus cs.LG papers
cross-listed to math.*. Title+abstract only; nothing downloaded in full,
nothing sealed, no tracker files touched.

## Method note (deviation, recorded)

`export.arxiv.org/api/query` returned **HTTP 403** from this VM via both
curl (with browser UA) and `browser.open` — the API host is unreachable
from here this run. Fallback used: the live listing pages
`https://arxiv.org/list/<cat>/new` via curl (HTTP 200), which carry
titles/authors/subjects, plus `https://arxiv.org/abs/<id>` pages for the
abstracts of the plausible subset (22 abstracts read in full). The
listings are headed "new listings for Wednesday, 2 December 2026" — the
announcement batch for submissions of ~1 December (new IDs 2612.*), plus
cross-lists carrying older IDs. Replacements skipped throughout, per the
quest body.

## Coverage (new + cross submissions; replacements in parentheses, skipped)

| Category | New | Cross | Total considered | (Replacements) |
|---|---|---|---|---|
| math.FA | 33 | 10 | 43 | (19) |
| math.CA | 15 | 9 | 24 | (10) |
| math.DG | 27 | 8 | 35 | (11) |
| math.SP | 5 | 10 | 15 | (6) |
| math.CT | 2 | 5 | 7 | (7) |
| math.MG | 11 | 11 | 22 | (11) |
| math.SG | 5 | 2 | 7 | (3) |
| math.HO | 1 | 2 | 3 | (1) |
| math.KT | 0 | 4 | 4 | (0) |
| math.GM | 0 | 0 | 0 | (3) |
| math.IT (= cs.IT listing) | 20 | 17 | 37 | (12) |
| cs.LG cross-listed to math.* | 8 | 11 | 19 | — |

math.GM had **no** new or cross submissions today (3 replacements only).
Unique new+cross papers in slice: ~197 (math.IT and cs.IT listings are
the same feed; cross-lists repeat across categories).

## Held-cluster touch counts (grep of ~/workspace/research-tracker/build_research_phext.py, this run)

Named objects: Bishop ×1, "invariant subspace" ×2, Haagerup ×0,
Brascamp ×0, Gabidulin ×0, "tree code" ×0, "list decoding" ×0,
"planted clique" ×0, "matrix factorization" ×0, Kurdyka ×0,
"Tensor Program" ×0, "differential privacy" ×0, Weyl ×34,
"fractal uncertainty" ×0, QLDPC ×0, "Fisher information" ×0.
Cluster anchors: Gaussian ×245, entropy ×230, operator ×198,
gradient ×189, manifold ×266, curvature ×194, spectral ×112,
stability ×110, symplectic ×89, optimization ×67, neural ×40,
eigenvalue ×25, channel ×21, privacy ×10, "learning rate" ×9,
"type theory" ×5.
All shortlisted arXiv IDs: **0 hits** in the builder (not in tracker).

## Shortlist (abstracts read in full)

| arXiv ID | Title — authors (category) | Crisp result (from abstract) | Held-cluster touches | Verdict |
|---|---|---|---|---|
| 2612.00252 | All Bishop operators have hyperinvariant subspaces — Eva A. Gallardo-Gutiérrez, Miguel Monsalve López (math.FA) | Settles the invariant subspace problem for Bishop operators: for every irrational α∈(0,1), T_α admits a non-trivial closed **hyperinvariant** subspace, via the Haagerup–Schultz theorem in II₁ factors applied to the spectral boundary; generalised to weighted translation operators with ∫log\|φ\| > −∞. 21 pp. | Bishop ×1, invariant subspace ×2, operator ×198, spectral ×112; Haagerup ×0, hyperinvariant ×0 | **PICK-grade (slice recommendation).** Maximally crisp named-problem settlement landing on held operator/spectral ground; new machinery (Haagerup–Schultz) gives a measurable delta without leaving the cluster neighbourhood. Not in tracker, not a near-duplicate. |
| 2612.02326 | Quantitative stability without optimizers: sharp Gaussian approximation for Brascamp-Lieb inequalities — Bader Ammari, Alessio Figalli (math.FA/AP) | Sharp quantitative stability for forward Brascamp–Lieb, even when the sharp constant is unattained; answers Bennett–Tao (arXiv:2306.16558): extremizing sequences approach the Gaussian family in L¹ iff no two nested critical subspaces have dimensions differing by one; deficit δ ⇒ Hellinger distance ≤ C√δ from a Gaussian tuple. 32 pp. | Gaussian ×245, stability ×110, entropy ×230; Brascamp ×0 | Runner-up. Very crisp, heavyweight author, strong generic-anchor proximity; named objects all new to the tracker. |
| 2612.01289 | Sharp worst-case Kurdyka–Łojasiewicz exponents for deep matrix factorization — Ali Elhishi, Christophe Roux, Alexandre d'Aspremont (cs.LG / math.OC) | Sharp worst-case KŁ exponent 1−1/(2L) with explicit constants for depth-L matrix factorization loss, no balancedness assumptions; exponent drops to 1/2 when the smallest layer width equals rank(M). | optimization ×67, gradient ×189, neural ×40 (cluster AT ground); matrix factorization ×0, Kurdyka ×0 | Strong AT-landing alternative. Crisp exponent theorem squarely in the tracker's large AI/ML-theory cluster (AT); the pick if the day's aim is AT proximity over FA. |
| 2612.01276 | Random Gabidulin Codes Achieve List Decoding Capacity over Arbitrary Base Fields — Chen Yuan, Ruiqi Zhu (cs.IT) | Removes the q ≥ n−k−1 restriction from Guo–Xing–Yuan–Zhang (FOCS 2024): random Gabidulin codes are (1−R−ε, O(1/ε)) average-radius list-decodable in the rank metric over **any** fixed base field F_q, q ≥ 2. 27 pp. | channel ×21; Gabidulin ×0, list decoding ×0, rank metric ×0, Reed-Solomon ×0 | Crisp capacity theorem, but every named object is ×0 — proximity is generic only. Far-leaning; hold as far-stratum evidence. |
| 2612.00857 | Explicit Asymptotically Good Linear Tree Codes with Efficient Decoding — Haoran Wang (cs.IT / cs.CC) | Explicit binary-input linear tree code of constant rate and constant relative distance for unbounded streams; deterministic decoder, Õ(t) encode/decode, via a polynomial-valued code with dyadic shifts of Cauchy coefficients and rational interpolation. 15 pp. | tree code ×0, coding anchors ×0 (channel ×21 only) | Crisp explicit construction; touches almost no held clusters — the slice's cleanest **mechanical far candidate** alongside 2612.00624. |
| 2612.01032 | Sharp recovery thresholds for planted cliques and dense subgraphs in random geometric graphs — Mingao Yuan (cs.IT / math.PR / stat.ML) | Sharp information-theoretic thresholds for exact and almost-exact recovery in both planted models on a torus; geometry relaxes recovery vs Erdős–Rényi, and polynomial-time algorithms attain all thresholds even for bounded k (contrast: ER needs k = Ω(√n)). | gradient/ML anchors generic; planted clique ×0, random graph ×0 | Crisp threshold result with an algorithmic-attainment clause; ML-adjacent but named objects unheld. Not picked. |
| 2612.00407 | The Role of Dependence in Locally Private Multi-Sampling — Shahab Asoodeh (cs.IT / cs.CR / stat.ML) | Exact minimax risks for independent ε-LDP m-samplers under arbitrary f-divergences; three regimes where dependence helps — on a size-k alphabet, sampling complexity jumps from Θ(ε/log ε) to exp(2ε/(k−1)+O(1)), achieved by a normalized-maximum-likelihood construction. | privacy ×10; differential privacy ×0, locally private ×0 | Crisp, dramatic regime change, privacy thread thin in tracker (×10). Not picked — thinner held ground than the FA/AT candidates. |
| 2612.01944 | Exact Weyl formula for rectifiable Jordan domains — Matthias Baur (math.SP / math-ph / AP) | Weyl's law as an **exact identity**: eigenvalue counting function = area term − (1/2π)Σθ_j(λ), where e^{iθ_j} are the eigenvalues ≠ 1 of the adjoint boundary monodromy (Tang–Wang); reduces for the disk to the Bessel-zero formula. 27 pp. | Weyl ×34, spectral ×112, eigenvalue ×25; Laplacian ×0 | Crisp identity on genuinely held spectral ground (Weyl ×34 is a real named touch). Not picked — the Bishop paper's problem-settlement weight is higher. |

## Also read, not shortlisted

- **2612.00340** (math.FA) — revisits the recent AI-generated negative
  solution to the hyperinvariant subspace problem with a shorter proof.
  Companion to 2612.00252's topic; as a standalone pick it is a
  simplification of someone else's construction — near-duplicate risk
  against the pick. Not picked.
- **2612.01449** (cs.LG) — hyperparameter transfer / µP: second-order
  Tensor Program master theorem, sharp n^(−1/2) fluctuations. Strong AT
  proximity (neural ×40, learning rate ×9) but **191 pages** — filing
  cost is the day's highest. Not picked.
- **2612.00624** (math.CT / cs.LO) — Maruyama: exact correspondence
  between elementary ∞-toposes and HoTT with enough univalent universes
  (internal language conjecture). Crisp equivalence theorem; topos ×0,
  type theory ×5 — far-stratum candidate. Abstract/comments make **no
  Lean claim** (pen-and-paper proof as presented).
- **2612.02151** (quant-ph / cs.IT) — Layer Codes extended to arbitrary
  dimension D, saturating the D-dimensional Bravyi–Poulin–Terhal bounds;
  QLDPC ×0. Crisp but fully unheld ground.
- **2612.02099** (cs.LG) — Fisher-information geometry of recoverability;
  exact basin probability, 78 pp. Fisher information ×0 in builder.
- **2612.01951** (math.CA) — discrete fractal uncertainty principle iff
  no pair of orthogonal affine subspaces; fractal uncertainty ×0,
  Cantor set ×0.
- **2612.00719** (math.CA) — dimension-free L^p bounds for Stein's
  maximal functions, 3/2 < p ≤ 2. Crisp but narrow.
- **2612.00606** (math.MG) — sharp Zhang projection inequality,
  parallelotopes the unique minimizers; convex body ×3.
- **2612.00357** (math.SG) — every integral Lagrangian torus in a closed
  monotone toric manifold meets the toric fiber; symplectic ×89 but
  Lagrangian torus ×0; 358-char abstract, thin.
- **2612.02254** (math.DG) — sharp warped-product spectral splitting at
  the critical γ=2 in dimension 3, with counterexamples in n≠3;
  manifold ×266, curvature ×194, spectral ×112 (generic anchors only).
- **2612.02345** (cs.LG / math.DG) — Geodesic Tensor Diffusion, an
  algorithm paper with convergence rates; empirical, filing grain poor.
- **2612.01270** (math.FA/CT) — Kolmogorov decomposition for hermitian
  kernels over a *-rig; crisp equivalence but very deep in unheld
  algebraic ground.
- **2612.02054** (math.SP/OA) — new proof of Birman–Solomyak Weyl laws
  via noncommutative geometry; a re-proof — delta is method, not result.
- **2612.00126** (cs.AI / math.HO) — "Beyond Theorem-Proving: How Hard
  Are Mathematical Conjectures for AI?" Position/benchmark paper, **no
  stated theorem** — fails the crispness bar.

## Lean-ban screen

None of the 22 abstracts read in this slice mentions Lean, formal
verification, or machine-checked proof. **No Lean-verification papers
flagged in Slice C.** (2612.00624 is HoTT but presents as ordinary
mathematics; 2612.00340 concerns an AI-generated proof but is itself a
conventional proof paper — neither is a Lean artifact.)

## Slice verdict

One pick-grade candidate: **2612.00252** (Bishop operators), with
2612.02326 (Brascamp–Lieb stability) as runner-up and 2612.01289
(KŁ exponents) as the cluster-AT alternative. Mechanical far candidates
from this slice: 2612.00857 (tree codes) and 2612.00624 (∞-toposes) —
both pass the crispness bar and touch the fewest held clusters
(named-object counts all ×0 except type theory ×5 for the latter).
