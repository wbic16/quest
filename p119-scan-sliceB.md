# Thirst for Knowledge — scan slice B, Wednesday 2 December 2026

Scope: math.CO, math.NT, math.AG, math.RT, math.GT, math.AT, math.QA, math.GR, math.LO.
Title + abstract ONLY. No full text downloaded, nothing sealed, no tracker files edited.

## Method / source note (evidence gap, stated plainly)

- The prescribed arXiv API route failed at the transport level: `export.arxiv.org/api/query`
  returned **403 Forbidden (134-byte body) on every category via curl**, and the same API URL
  via `browser.open` also returned 403. Not retried through other API endpoints after the denial.
- Fallback used (same publisher, same content class): `https://arxiv.org/list/math.<CAT>/new`
  via curl (works; "new listings for Wednesday, 2 December 2026") for titles/authors/subjects/
  comments and coverage counts, plus `https://arxiv.org/abs/<id>` pages for abstracts of the
  plausible subset (24 abstracts read in full). The arXiv RSS feeds for these categories were
  empty (0 items, lastBuild 2026-12-02 05:00 UTC) at scan time.
- Window: the 2 Dec /new listings are the batch submitted 2026-12-01 (IDs 2612.xxxxx);
  submissions dated 2026-12-02 announce on 3 Dec, so no additional in-window batch exists yet.
- Replacements skipped per quest body. All shortlist IDs/titles checked against
  `~/workspace/research-tracker/build_research_phext.py`: **0 hits for every shortlist arXiv ID**
  (not already in tracker). Tracker state at scan: through Paper 114, concepts through 1.2.1261.

## Coverage counts (header counts from each category's /new page)

| Category | New submissions | Cross-lists | Replacements (skipped) |
|---|---|---|---|
| math.CO | 56 | 35 | 52 |
| math.NT | 41 | 16 | 31 |
| math.AG | 27 | 16 | 26 |
| math.RT | 19 | 10 | 18 |
| math.GT | 20 | 11 | 14 |
| math.AT | 9 | 4 | 8 |
| math.QA | 5 | 6 | 11 |
| math.GR | 12 | 9 | 4 |
| math.LO | 10 | 3 | 14 |
| **Total (category records)** | **199** | **110** | 178 |

246 unique papers across new+cross after cross-category de-duplication; all 246 triaged by
title/category/subjects, 24 abstracts read in depth.

## Held-cluster touch counts (grep of build_research_phext.py, this run)

graph ×1001 · partition ×150 · spherical ×72 · fundamental group ×33 · L-function ×30 ·
homotopy ×29 · aspherical ×26 · hyperbolic ×14 · Sudakov ×10 · Schoen ×9 · Brauer ×4 ·
resolvent ×4 · quadratic form ×3 · derived categor(y) ×1 · Whitehead ×1.
Zero hits: Ramsey, spanning tree, Nash-Williams, essential dimension, division algebra,
defect group, abelian surface, abc conjecture, Graham, rearrangement, DK conjecture,
simple homotopy, Nil-group, random group, hyperbolic group, sofic, tight cycle,
Turán density, codegree, finite simple, Suzuki, hyperelliptic, modularity lifting, nilcone.
Cautions: "Wall" ×435 is Casselman–Wallach + generic "wall", **not** Wall's D(2) problem;
"resolvent" ×4 is the operator resolvent *set*, not resolvent degree; "Whitehead" ×1 is a
prize name, not Whitehead's asphericity question. The genuine held ground for the AT/GT
candidates is the *aspherical* concept line (Paper 005: "Aspherical sums…", aspherical ×26).

## Shortlist — top 8 (abstracts read; all 0 hits for ID in tracker)

| # | arXiv ID | Title — authors (category) | Crisp result (from abstract) | Held-cluster touches | Verdict |
|---|---|---|---|---|---|
| 1 | 2612.00660 | A six-cell counterexample to Wall's D(2) problem and its covers — S. V. Ivanov (AT; also GR, GT), 26 pp | Constructs a 6-cell CW complex X with the integral homology of a circle, satisfying Wall's D(2) condition, not homotopy equivalent to any 2-complex (finite or infinite); attaching one 2-cell gives a contractible complex; finite cyclic covers are further D(2) counterexamples; no counterexample has fewer than six cells. | aspherical ×26, fundamental group ×33, homotopy ×29 (Wall ×435 discounted — see caution) | **Strongest slice-B pick candidate.** Minimal-counterexample crispness, lands on a real held concept line (aspherical, Paper 005). |
| 2 | 2612.00596 | Three-manifold groups, perfect kernels and Whitehead's asphericity question — S. V. Ivanov (GT; also AT, GR), 47 pp | A connected subcomplex of an aspherical 2-complex is aspherical whenever its π₁ is a compact 3-manifold group; settles the Brieskorn homology sphere group G(2,3,7), the one case left open by Brandenburg–Dyer–Strebel (1983); characterises embeddability via acyclic regular covers + "annihilable" groups. | aspherical ×26, fundamental group ×33, homotopy ×29 | Very strong, but same author + same asphericity cluster as #1 — treat as alternatives, not two picks. Longer (47 pp) and broader than #1. |
| 3 | 2612.02430 | Ramsey Numbers of Sparse Graphs: The Power of Many Cliques — Nemanja Draganić, Benny Sudakov (CO), 16 pp | k-colour Ramsey number of every n-vertex graph of max degree Δ is ≤ 2^{c_k Δ}·n — confirms the Conlon–Fox–Sudakov conjecture and completes the Burr–Erdős line from the 1970s; also multicolour Erdős conjecture: ≤ 2^{c_k √m} for m-edge graphs; both best possible up to constants in the exponents. | graph ×1001, Sudakov ×10 (author held); "Ramsey" ×0 as a named term | Top CO candidate. Named-conjecture resolution, best-possible bounds, held author. |
| 4 | 2612.02321 | Removing Spanning Trees Better Than Nash-Williams — Nathan Klein, Neil Olver, Zi Song Yeoh (CO; cross from cs.DS) | Constructive proof of Pritchard's conjecture: every k-edge-connected graph has a spanning tree whose deletion drops edge-connectivity by only O(k/√log k), vs the previously published ⌈k/2⌉+1. Elementary techniques, distinct from the recent OpenAI thin-tree manuscript. | graph ×1001; spanning tree ×0, Nash-Williams ×0 | Crisp conjecture proof on the huge held graph cluster; named objects themselves new to the book. |
| 5 | 2612.02193 | L-functions from nothing — Andrew R. Booker, Andrew V. Sutherland (NT), 51 pp | Improves Farmer–Koutsoliotas–Lemurell enumeration of L-functions of abelian surfaces over ℚ: subject to standard conjectures, complete for all conductors N ≤ 1500 (partial to 3125); proves exactly two isogeny classes of modular abelian surfaces with good reduction outside {7}. | L-function ×30; abelian surface ×0 | Strong NT candidate; note the completeness is conditional on standard conjectures (stated in the abstract). |
| 6 | 2612.02126 | Brauer's problem 21 — Xiang Fan (GR; also RT), 13 pp | Bounds the order of a block's defect groups explicitly in terms of its number of ordinary irreducible characters, answering Brauer's Problem 21; also proves the Héthelyi–Külshammer conjecture for p ≥ 14401 (≥ 2√(p−1) ordinary irreducible characters in every p-block of positive defect). | Brauer ×4; defect group ×0 | Named-problem answer, short, explicit bound. Thin but real held ground. |
| 7 | 2612.01424 | The resolvent degree of the general polynomial of degree n is at most n−√n — Zinovy Reichstein, Federico Scavia (AG), 6 pp | Abstract proves the stronger RD(n) ≤ n−2−⌊√(n−2)⌋ for every n ≥ 5 (title states the weaker form). One-line abstract, maximally crisp, very cheap filing. | resolvent ×4 — but in the operator sense, so proximity is lexical only; essential dimension ×0 | Crispness pick / cheap filing; cluster proximity weak — flag honestly. |
| 8 | 2612.01502 | Counterexamples to the inequality part of the DK conjecture in every dimension at least three — Nantao Zhang, Shizhuo Zhang (AG), 12 pp | For every n ≥ 3, smooth projective n-folds Xₙ <_K Yₙ with no fully faithful exact functor D^b(Xₙ) → D^b(Yₙ); in dim ≥ 4 the obstruction is absence of exceptional objects on Yₙ; threefolds via a mod-3 Euler-pairing congruence. Disproves the inequality part of the DK conjecture. | derived categor(y) ×1; DK conjecture ×0 | Clean conjecture-killing counterexample; held ground thin (single derived-category touch). |

Also read and weighed, not shortlisted: 2612.00122 Nicholson (complete classification of
abelian groups where homotopy = simple homotopy equivalence for closed orientable manifolds,
dim ≥ 10 even; NK₁(ℤH)=0 iff |H| square-free — crisp, but simple homotopy / Nil-group ×0);
2612.01949 Dieulefait (modularity lifting theorem, multiplicity-free weight — strong NT,
long conditional machinery); 2612.01623 Chan et al. (hyperelliptic twists of rank ≥ 2 —
constructive, softer bounds); 2612.01908 Chen (classification of spherical nilcones —
spherical ×72 but nilcone ×0); 2612.00820 Dvořák et al. (codegree-squared density of tight
cycles completed, π = 0.2519408… — crisp but computer-assisted flag-algebra certificates,
all named terms ×0); 2612.02284 Pasten (abc bound log log c ≪ (log R)/log log R — improves
the exponential Stewart–Yu form toward Zhang's proposed subexponential; abc ×0);
2612.02209 Kuang & Wang (Graham's rearrangement conjecture for large subsets of arbitrary
finite groups — Graham/rearrangement ×0); 2612.02101 Polcyn–Reiher–Schoen (6A−6A contains a
subspace of codimension ≤ 180 log²(α⁻¹) — Schoen ×9 as author name only).

## FAR candidates (fewest held clusters touched, still crisp)

1. **2612.02155** — Exotic torsion-free hyperbolic groups from a new model of random groups I:
   Kaplansky's conjectures, non-soficity and non-residual finiteness — Winston Lee, Alexei
   Miasnikov (GR; also RA), 77 pp. Random groups from a labelled configuration model are,
   with probability → 1, torsion-free non-elementary hyperbolic, and yield group algebras
   with zero divisors / not directly finite in every positive characteristic, and non-sofic,
   non-residually-finite examples. random group ×0, hyperbolic group ×0, sofic ×0. The day's
   cleanest axis-flavoured far candidate in this slice; filing cost high (77 pp).
2. **2612.00899** — Four quadratic forms whose cubes sum to zero — Tathagata Basak (NT), 5 pp.
   For every even u not divisible by 3, an explicit 3-parameter family of 4-tuples of binary
   quadratic forms whose cubes sum to zero, spanning infinitely many GL₂(ℤ) orbits; first
   examples go back to Ramanujan. quadratic form ×3 only. Cheap, crisp, far.
3. **2612.00065** — Finite Simple C_{pp}-Groups for Arbitrary Primes — Wujie Shi, Yong Yang
   (GR), 18 pp. Reduces the classification to prime-power order components; determines the
   Suzuki/Ree prime-power equations and several Φₙ(q) families; excludes proper prime powers
   for E₈ factors below characteristic 300; finds two simple C₁₃,₁₃-groups omitted from the
   earlier restricted classification (via 239²+1 = 2·13⁴). finite simple ×0, Suzuki ×0.

(Also far: 2612.00253 Todorcevic & Unger, Ramsey theory for trees without amalgamation —
theorems on infinite-dimensional Ramsey theory of trees, spaces of copies of ℚ and the Rado
graph, topological characterisation behind Devlin's finite big Ramsey degrees; Ramsey ×0.)

## LEAN exclusions (LEAN is banned, Will 2026-11-29 — excluded regardless of merit)

- **2612.00040** (CO) — stepping-up lemma for hypergraph Ramsey numbers, "proofs verified in Lean", Lean 4 ancillary.
- **2612.00469** (CO) — Hales–Jewett bounds; 220-theorem pure-kernel Lean 4.35.0 formalization.
- **2612.00720** (CO) — depth-two lower bounds; Lean 4 ancillary proofs.
- **2612.01028** (CO) — proofs of eight CMPP/KRTW coloured-partition conjectures; abstract states "The main theorems have been autoformalized in Lean 4." (Would otherwise be a partition-cluster candidate: partition ×150.)
- **2612.01414** (CO) — Conway's thrackle bound 5n/4; certificates checked by Lean's kernel checker, soundness proved in Lean.
- **2612.02415** (CO) — Nikodym set problem over finite fields; "A Lean proof of the main theorem was registered on Palomar."
- **2612.00056** (CO cross) — Kneser–Poulsen volume inequalities; Lean formalization linked.
- **2612.00072** (CO) — threshold-linear networks; companion Lean 4 formalization.
- **2612.00492** (CO cross) — bootstrap percolation; companion Lean 4 development.
- **2612.00906** (RT/CO cross) — almost invariant elements; Lean 4 companion.
- **2612.02288** (GT/CO cross) — hyperelliptic surfaces; code and Lean 4 formalization.
- **2612.00541** (GT cross) — symplectic genus-2 surface in exotic ℂP²#2ℂP̄²; ancillary Lean 4 proofs of the three main results (264,110 lines).
- **2612.00547** (NT) — zeros of ζ on Gram intervals, "with formal verification in Lean 4". Also RH-adjacent (RH ingestion banned).
- **2612.00887** (NT) — "The Alpöge–Claude Lean proof of the Riemann hypothesis". Doubly excluded: Lean + RH/SOTA-proof ingestion ban.
- **2612.00354** (LO) — Boolean algebras are faithfully Borel complete; comments flag an accompanying Lean verification — Lean-adjacent, excluded on caution.

## Provenance flags (not Lean; author-check fraught for this loop, per the Granville precedent)

- **2612.02169** (AG) — "Nagata's Conjecture: Proof and Formalization by Open AI" (Thomas Eckl).
- **2612.02393** (CO) — planar Gates of Hell; comments state "Original proof by ChatGPT (GPT-6.2)".
- **2612.01921** (AG cross) — K-semistable manifolds (Tian & Zhang); comments state "AI-assisted".
- **2612.00194** (QA/NT cross) — Connes & Khalkhali, "Spectral Frontiers", 591 pp preliminary — survey-scale, not crisp; skipped on crispness, not provenance.

## Slice verdict

Best proximity+crispness pick in slice B: **2612.00660 (Ivanov, Wall's D(2), six cells)**,
with 2612.00596 as its same-cluster alternative; best CO pick **2612.02430 (Draganić–Sudakov
Ramsey)**; cleanest far/axis candidate **2612.02155 (Lee–Miasnikov random groups)**.
No sealing, downloading, or tracker edits were done in this slice.
