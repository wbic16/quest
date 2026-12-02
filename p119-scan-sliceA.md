# Thirst for Knowledge — Paper 119 scan, Slice A (2026-12-02)

Scope: math.PR, math.ST, math.OC, math.DS, math.AP, math.NA — NEW submissions only
(cross-lists and replacements skipped). Title + abstract only. No full text downloaded,
nothing sealed, no tracker files edited.

## Access note / evidence gap (recorded, not smoothed over)

- The prescribed arXiv API route failed this run: `curl` to
  `export.arxiv.org/api/query` (cat + submittedDate:[202612010000 TO 202612022359],
  max_results=200) returned **403 Forbidden** for all six categories, and the same
  API URL via `browser.open` also returned 403. That endpoint was NOT retried further.
- Fallback used (quest body's primary source): the per-category listing pages
  `https://arxiv.org/list/<cat>/new` fetched via curl — the raw HTML carries titles,
  authors, subjects and comments (the browser render drops titles, as in prior scans).
  Abstracts for the plausible subset (27 papers) were then read via curl from the
  individual `https://arxiv.org/abs/<id>` pages. This yields the same title+abstract
  evidence the API would, but NOT an API submittedDate query: coverage below is the
  **Wednesday 2 December 2026 new-listings batch**. Abs-page submission stamps in this
  batch read 30 Nov – 1 Dec 2026 (arXiv batching), i.e. IDs 2612.00057–2612.02435 in
  these categories. The parent should note this when reconciling the Dec 1–2 window.

## (1) Coverage counts — new submissions, Wed 2 Dec 2026 listings

| Category | New submissions retrieved | In-depth abstracts read (this slice) |
|---|---|---|
| math.PR | 35 | 6 |
| math.ST | 16 | 6 (+3 Lean-flagged, see below) |
| math.OC | 31 | 4 |
| math.DS | 21 | 3 |
| math.AP | 54 | 3 |
| math.NA | 30 | 3 |
| **Total** | **187** | **27 abstracts** |

All 187 titles triaged by title/category. Surveys/reviews in the batch, excluded by
crispness rule: 2612.02161 (DS, "A Comprehensive Survey" — Federated Learning /
Non-Terrestrial Networks), 2612.01205 (AP, review on drift-diffusion for memristors).

## Held-cluster touch counts (grep of ~/workspace/research-tracker/build_research_phext.py, this run)

Broad clusters: Gaussian ×248, entropy ×231, estimator ×240, control ×247, convex ×186,
sampling ×181, diffusion ×127, statistics ×114, stability ×111, testing ×108.
Candidate-specific: Benjamini ×57, "false discovery" ×17, ellipsoid ×19, minimax ×16,
concentration ×38, diffeomorphism ×35, Hermite ×40, Euler ×41, CIR ×89, Slepian ×7,
Palm ×4, "central limit" ×8, excursion ×2, perimeter ×2, "metric graph" ×1.
Zero-hit named objects (new-concept ground): knockoff ×0, Berry–Esseen ×0 (Berry ×4),
Wasserstein ×0, Kantorovich ×0, Kac–Rice ×0, "optimal transport" ×0,
"distributional regression" ×0, "Hamilton-Jacobi" ×0 (Hamilton ×46), homogenization ×0,
"double bubble" ×0, quasimorphism ×0, "self-affine" ×0, "overlaps conjecture" ×0.
**Every shortlisted arXiv ID below: 0 hits in the builder — none already in the tracker.**

## (2) Shortlist — top 8

| # | arXiv ID | Title / Authors / Cat | Crisp result (from abstract) + summary | Held-cluster touches | Verdict |
|---|---|---|---|---|---|
| 1 | 2612.00666 | A local knockoff filter for controlling the boundary false discovery rate — Jake A. Soloff (math.ST; submitted 1 Dec) | Introduces the **boundary FDR (bFDR)** — the probability that the least extreme selected variable is null — and a local knockoff filter that controls it, in both fixed-X and model-X settings, using only symmetry of null W-statistics. Directly extends the held FDR cluster with a new controlled quantity, not a re-proof of BH. | Benjamini ×57, "false discovery" ×17, testing ×108; knockoff ×0 | **Top pick-worthy.** Highest *specific* proximity (the BH/FDR line was Paper 113 yesterday, concepts held as named scrolls). Caution for parent: thematic adjacency to P113 one day later — delta is measurable (new quantity bFDR + knockoff machinery), but diversity may argue for #2 instead. Not a near-duplicate in result or method. |
| 2 | 2612.00195 | Sharp Berry–Esseen inequalities over ellipsoids — Mayya Zhilova (math.PR; 30 Nov) | Explicit Berry–Esseen bounds, rate n^{-1/2}, for sums of independent random vectors with p-th moments (p≥3), uniform over ellipsoids, via a new aggregated ellipsoidal moment factor; **threshold at moment order four** giving sharp dimension dependence, with **matching lower bounds** over Euclidean balls. | Gaussian ×248, ellipsoid ×19, concentration ×38, "central limit" ×8; Berry–Esseen ×0 | **Strong pick / runner-up.** Maximally crisp (upper + matching lower bounds, sharp threshold), lands on the large held Gaussian/concentration ground with all named objects new. |
| 3 | 2612.00704 | Distributions for the extent and mass of high excursion clusters of smooth Gaussian random fields — Dan Cheng, Zhibing He, Haoran Shi (math.PR; 1 Dec) | Peak-conditional (Palm) Kac–Rice laws for excursion-cluster extent/mass are the true asymptotic distributions to relative order u^{-2}, error O(u^{-2+δ}), converging to **Weibull limits**; second-order expansions O(u^{-3+δ}); gives a rigorous rate for the heuristic Friston et al. approximation. | Gaussian ×248, Slepian ×7, Palm ×4, excursion ×2; Kac–Rice ×0, Weibull ×0 | Strong. Very crisp, multi-result abstract; Gaussian-field ground is held generically, named machinery (Kac–Rice/Palm/Weibull) is new. Longer/heavier filing likely. |
| 4 | 2612.01230 | Sharp error asymptotics for expected batch optimal transport plans: the semidiscrete case — Jongha Jeon (math.ST; 1 Dec) | **Exact asymptotic**: k^{3/2}·W_2^2(expected batch plan, optimal plan) → 4Λ/(3√π), Λ an explicit functional of the Laguerre cells of the optimal plan; dimension enters only through Λ; stratification of batch labels multiplies the constant by exactly 2^{-3/2}. | Gaussian ×248 (source class includes Gaussians); Wasserstein ×0, Kantorovich ×0, Laguerre ×0, "optimal transport" ×0 | Strong, far-leaning within statistics: an exact constant on ground the tracker does not yet hold by name — good measurable-delta candidate if the parent wants distance from yesterday's FDR pick. |
| 5 | 2612.00385 | Minimax theory for distributional regression under a general class of multivariate scoring rules — Lea Kunkel, Mathias Trabs, Tilmann Gneiting (math.ST; 30 Nov) | Proves **minimax rates** for conditional distribution estimation under the new Fourier scores (strictly proper, generalising the energy score); headline structural result: under the energy score the task is only as hard as mean regression, while Fourier scores open a density-sensitive regime. | minimax ×16, estimator ×240, regression ×49, "scoring rule" ×2; "distributional regression" ×0, "Fourier score" ×0 | Solid. Crisp rate + a clean hardness-equivalence claim; proximity rides on the held minimax/estimation cluster. |
| 6 | 2612.00317 | Bounded classes, entropy and L^p-geometry of area-preserving diffeomorphism groups — Michael Brandenbursky (math.DS; 30 Nov) | Constructs a **degree-three analogue** of Gambaudo–Ghys quasimorphisms: transfer map e ↦ [δe] into third reduced exact bounded cohomology is injective on a 2^{ℵ_0}-dimensional space; resulting λ_e bounds both stable L^p-norm and topological entropy; detects positive entropy / L^p-undistortion where every homogeneous quasimorphism vanishes. | entropy ×231, diffeomorphism ×35; quasimorphism ×0, "bounded cohomology" ×0 | Solid DS entry — the only DS paper with both a big held cluster (entropy) and a stated injectivity theorem. Filing cost moderate-high (bounded cohomology is new ground). |
| 7 | 2612.00655 | Sharp quantitative stability of Euclidean double bubbles in all dimensions — Yi'an Zhang (math.AP; 1 Dec) | **Quadratic stability inequality** δ ≥ c(d,τ)·α^2 for the standard double bubble in every d≥2 and every volume pair, with **exponent 2 optimal** for each fixed d, τ; equal-volume separated-balls deficit asymptotic ~ √(3/(2π)) d^{-3/2} (3/4)^{d/2}. | perimeter ×2; "double bubble" ×0, isoperimetric ×0 | Crisp and self-contained (optimal exponent, all dimensions) but held-cluster proximity is thin/generic — a proximity-weak, crispness-strong candidate. |
| 8 | 2612.01450 | Adding viscosity can destroy stochastic homogenization of quasiconvex Hamilton–Jacobi equations — Guyu Jin (math.AP; 1 Dec) | Counterexample result: in every d≥2, a superlinear quasiconvex Hamiltonian whose **inviscid equation homogenizes but adding constant positive diffusion destroys homogenization**; plus a positive 1-D homogenization theorem for possibly nonconvex superlinear Hamiltonians with vanishing diffusion. | Hamilton ×46, ergodic ×21, stochastic ×23; "Hamilton-Jacobi" ×0, homogenization ×0 | Axis-flavoured / far candidate from this slice: a named-phenomenon reversal (viscosity destroys homogenization) on adjacent-but-unheld ground. Crisp as a counterexample construction. |

### Also weighed (not in top 8)

- **2612.02228** (DS) — Norm convergence of generalized polynomial ergodic averages:
  proves L^2 convergence for virtually nilpotent groups, generalising Walsh, with an
  iff characterisation (virtually solvable ⇒ convergence iff virtually nilpotent).
  ergodic ×21. Very crisp; held ground thinner than #6.
- **2612.01913** (OC) — The Unbalanced Procrustes Problem Is NP-hard (Kevin Shu):
  one-line crisp complexity result, even for m = n−1; held touches near zero
  (Procrustes ×0) — far/mechanical-far flavour.
- **2612.02048** (DS) — The exact overlaps conjecture for diagonal self-affine sets:
  expected dimension formula under essentially necessary assumptions; abstract is
  483 chars and states the proof *extends a recent argument of OpenAI* — author-check /
  provenance flag for the parent (cf. yesterday's Granville exclusion), and the
  abstract alone is thin for a blind seal.
- **2612.00355** (OC) — Optimal Gauss–Newton methods: sharp-up-to-constants complexity
  bounds for five classes, matching algorithms (66 pp). Crisp but filing-heavy.
- **2612.00083 / 2612.01245 / 2612.01961** (NA) — stochastic Euler strong convergence;
  barrier-balanced invariant-domain SDE schemes (orders 1/2 and 1; CIR ×89 held);
  discontinuous least-squares FEM for Fokker–Planck (O(h^{k−1})). All crisp;
  NA named ground in the builder is near-zero (finite element ×0, Fokker–Planck ×0),
  so these are distance picks, not proximity picks.

## LEAN ban — flagged and EXCLUDED

- **2612.00203** (ST) — "Stochastic order symbols form a ring that **Lean verifies**"
  (Carlos García Meixide): the paper's stated content is a Lean 4 verification
  (~1,700 lines). **Excluded under the LEAN ban.**
- **2612.00869** (ST) — Sampling complexity of full-jet recovery: comments state it
  "Includes ancillary **Lean 4 proof sources** for the main minimax [result]".
  **Excluded / flagged.**
- **2612.00492** (PR) — Seed barriers for bootstrap percolation: comments state a
  "Companion **Lean 4 development** available". The theorem itself is analytic, but
  flagged Lean-adjacent and **not shortlisted**, per the ban's caution and yesterday's
  precedent (2611.40190/41176 excluded for Lean ancillary).

## Slice recommendation

Pick-worthy in order: **2612.00666** (specific FDR-cluster proximity, new quantity
bFDR) — with the P113-adjacency caution — then **2612.00195** (sharp Berry–Esseen,
Gaussian ground, no thematic repeat), then **2612.01230** (exact-constant batch OT,
farthest of the three). No seal written by this slice; decision is the parent's.
