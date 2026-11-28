# Independent audit of 1337isnot1337/solved-conjectures

**Auditor:** external evaluator (Emise), at the repository owner's invitation-by-posting, 2026-11-26.
**Object:** the catalogue of `1337isnot1337/solved-conjectures` (Cinna Davis & GPT-6.2 Astra) — 180 catalogue items: 163 Results-table rows, 15 Partial-results entries, 2 "Major theorem consequences."
**Method (three columns per result):** (a) the primary source's statement, (b) the Lean declaration as formalized (read from the .lean file where the family was fetched; otherwise the repo's own docs/lean-status.md scope statement), (c) the evaluator's findings — statement-fidelity reading, hygiene scan, and independent recomputation wherever the claim is finite or computational. A result is clean only where all three agree. The repo's Lean layer is admitted provisionally, as declarations to compare — never as evidence in itself. Read-only audit; nothing was posted anywhere.

Per-result records: `results/<slug>.md` in this audit directory (one per catalogue item).

## Headline results

- **Hygiene is clean repo-wide** (details below): no `sorry`, no `native_decide`, no custom axioms found in any Lean file, by two independent instruments.
- **Batch one (10 results, full three-column depth, incl. independent recomputation of every finite claim): 8 fully clean; Johnson clean on the mathematics with one stale documentation paragraph (F2); Graffiti.pc 318 diverges from its source (F1).**
- **The catalogue's only ★ is genuine**: Németh–Seberry–Shu (🟡) carries an external audit by Yair Lavi, verified at its linked page, which confirms the written disproof with correct scope caveats. (The audit brief's premise that the rank-1 Steinke thresholds result is ★-marked is false on current main; that package states it is "externally unrefereed," and no ★ appears for it anywhere.)
- **Scope discipline is the repo's norm**: nearly every package states its own boundary, and the two stale-text findings below are places where package prose lagged the packages' own Lean artifacts — not overclaims.

## Findings

### F1 (serious, source↔repo): Graffiti.pc Conjecture 318 — the hypothesis was changed
Written on the Wall II #318 as maintained by DeLaViña reads: max disteven(v) ≥ **|E(G)|** (edges of G). The repo proves and formalizes max dist_even(v) ≥ **|E(Ḡ)|** (edges of the complement) — a different, far more restrictive hypothesis (near-complete graphs only), nowhere disclosed as a change. Locations: results/graffiti-pc-318/PROOF.md (statement display), README.md, CONTENTS.md entry, lean/Conjectures/Graffiti318.lean (`missingEdgeCount`). The proof is correct for the altered statement (verified by hand in full; sharpness example checks). The repo's cited source PDF link is dead (404, 2026-11-26); the author's maintained listing is the retrievable source. Smallest fix: prove the stated conjecture, or retitle/relabel as the complement-threshold variant with a scope note. Record: results/graffiti-pc-318.md.

### F2 (documentation, repo↔repo): Johnson — verification guide contradicts the catalogue
docs/verification.md, "Johnson's analytic proof and supplementary checks," states "No Lean formalization is claimed" — contradicting the README table's ✅, the result README, and the guide's own Johnson receipt section (30 strict module compilations, 1,195 declarations audited). Stale text. Smallest fix: delete/correct the paragraph. Record: results/johnson-pfaffian.md.

### F3 (documentation, stale scope sentence): Graffiti PROOF.md
results/graffiti-pc-318/PROOF.md, "Verification and scope": "no Lean formalization or peer review is claimed" — stale; the package has a complete formalization and a ✅ label. Smallest fix: update the sentence.

### F4 (provenance remark, not an overstatement): Erdős 607 headline
The solved conjecture is Kotesovec's 2026 sharp-asymptotic refinement of Erdős Problem 607, whose original question Szemerédi–Trotter already settled. The repo discloses this in its README and PROOF; the README table's result column names Kotesovec. No fix required.

## Hygiene scan (repo-wide)

Instruments: (1) local scans of every fetched Lean family (batch-one families entire: Steinke, LineSize ×85, Johnson, Kauers–Koutschan, War, Batista, Burstein, Nathanson, Li ×45, Graffiti, Németh–Seberry–Shu ×8, plus all code-search hit files in context); (2) GitHub code search over all Lean files in the repo (2026-11-26, incomplete_results = False on every query).

- `sorry`: **0 files** (code search); 0 in all local scans.
- `native_decide`: **0 files** in code search; locally exactly two mentions, both in comments (lean/ProofAudit.lean:7, naming it as rejected by the audit gate; lean/Conjectures/War.lean:5, stating certificates are reduced "without `native_decide`"). No code use anywhere.
- `admit`: 9 files in code search — **every one is the English verb in a doc comment** ("admits a measurable…", "each admit the…"), verified in context file by file. Zero tactic uses.
- `axiom`: 130 files in code search. Every hit inside lean/Conjectures/ is prose (several are comments explicitly denying axiom use: WachsSingleColorProduct.lean:30, NovelliThibonPieriFirstMoments.lean:18, FranklShareSearch.lean:81, SobolewskiUlasException*.lean). The remainder are docs/verification/ and results/ audit artifacts whose content is axiom *auditing* (`#print axioms`) — the repo's own gate machinery. Zero axiom declarations found.

Caveat, stated plainly: code-search tokenization is not raw grep (it did not surface the two comment mentions of `native_decide` found locally), and the full 6,513-file Lean tree was not fetched file-by-file at netizen pace. The conclusion is: no hygiene violation found by either instrument, with local full-family scans as the instrument of record wherever they ran.

## Coverage

- Full three-column records (source re-fetched, Lean file read, recomputation where applicable): batch one (10) + Németh–Seberry–Shu + Steinke agnostic-VC sibling + 2 consequences + 4 docs research notes = 18.
- Doc-depth records (package documents + CONTENTS + lean-status cross-checked; label↔scope verdict on the face of each record): the remaining 162 catalogue items, in results/.
- No open evaluator legs remain: the Li CPET recount (6,842 types; 2^30 total) was completed by the evaluator's independent DP after the main pass and agrees exactly.

## Summary table

| # | Result | Label | Verdict | Ground |
| --- | --- | --- | --- | --- |
| 1 | Steinke–Zakynthinou agnostic threshold problem | ✅ | clean | three-way agreement; scope restriction to the threshold prize case stated by the repo itself |
| 2 | Athanasiadis–Chapoton’s q-zeta reciprocity conjecture | ⬜ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 3 | Németh–Seberry–Shu conjecture ★ | 🟡 | clean | ★ external audit verified genuine; 🟡 matches partial Lean |
| 4 | Athanasiadis–Chapoton’s transmuted M-triangle duality conjecture | ⬜ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 5 | Nuttall's conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 6 | Gessel–Zhuang’s pinnacle-set gamma-positivity conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 7 | Brown–Mol's conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 8 | Sokal’s Apéry moment threshold | 🟡 | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 9 | Haralambis’s three-difference conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 10 | Fan–Tringali’s power-monoid length-set conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 11 | Perron root of permanental compounds | ⬜ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 12 | Rowland–Sistos Barrón conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 13 | Erdős Problem 607: line-size sets | ✅ | clean | three-way agreement; recomputed two routes + OEIS b-file identical; provenance remark F4 |
| 14 | Dilcher–Kidwai–Tomkins’s Stern-polynomial conjecture | 🟢 | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 15 | Hegyvári’s conjecture | ⬜ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 16 | Dukes’s revstack interlacing conjecture | 🟡 | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 17 | Pomerance–Sárközy’s fluctuation conjecture | 🟡 | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 18 | González D’León–Wachs’s complete-graph specialization question | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 19 | Ma–Tang’s random subset-sum threshold conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 20 | Almirón–Moyano-Fernández’s Wilf-module questions | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 21 | Féray’s conjugate-power word-measure conjectures | ⬜ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 22 | Juhnke’s arbitrary-step lattice-path log-concavity conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 23 | Shumyatsky’s conjugate prime-spectrum conjecture | 🟡 | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 24 | Gawron–Miska–Ulas’s Thue–Morse valuation conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 25 | Caiolo–Ferroni–Hoster conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 26 | Sobolewski–Ulas’s binary-partition exception regularity conjecture | 🟡 | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 27 | Ferroni–Pagaria–Vecchi’s type B real-rootedness conjecture | ⬜ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 28 | Gawron–Ulas’s partition-sign nonperiodicity conjecture | ⬜ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 29 | Johnson's conjecture | ✅ | clean* | mathematics three-way agreement; stale docs paragraph F2 |
| 30 | Gawron–Miska–Ulas’s Thue–Morse sign-density conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 31 | Chen–Khare–Sahi's conjecture | 🟡 | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 32 | Dougherty-Bliss–Galván–Polley–Shuster’s separable derangement conjecture | 🟡 | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 33 | Dospolova–Germanskov–Zaporozhets's conjecture | 🟡 | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 34 | Dougherty-Bliss–Galván–Polley–Shuster’s separable derangement asymptotic conjecture | ⬜ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 35 | Roos–Seiringer's conjecture | ⬜ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 36 | Kovalev’s square-root Taylor-section zero-free conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 37 | Han–Sabag–Kostina–Hassibi's conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 38 | Ćurgus–Mascioni’s Fréchet root-matching extremizer question | 🟡 | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 39 | McNamara–Steingrímsson’s interval rank-unimodality conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 40 | Burstein’s A218225 enumeration conjecture | ✅ | clean | three-way agreement; three independent recomputation routes agree |
| 41 | Bétermin’s FCC/BCC cold-spot conjecture | ⬜ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 42 | Burstein’s descent-top shape-Wilf conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 43 | Kovalev’s linear Lipschitz clustering questions | ⬜ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 44 | Benfield–Lippard’s stable Waring-gap symmetry conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 45 | Feldheim–Feldheim’s weighted tail conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 46 | Benfield–Lippard’s stable Waring-gap parity conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 47 | Hajdu–Sárközy’s shifted-power perturbation conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 48 | Heim–Neuhauser–Tröger’s plane-partition polynomial Turán conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 49 | Hajdu–Sárközy’s shifted-product total primitivity conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 50 | Heim–Neuhauser’s plane-partition polynomization conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 51 | Xu–Zhou’s diameter–Laplacian conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 52 | Heim–Neuhauser’s ordinary D’Arcais root conjecture | 🟢 | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 53 | Han’s simultaneous spherical-harmonic saturation question | ⬜ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 54 | Charlton et al.’s distinct D’Arcais zeros question | ⬜ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 55 | Steinerberger’s small-average eigenfunction norm question | ⬜ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 56 | Meylender–Thalmaier’s truncated-square conjecture | 🟡 | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 57 | Ulas’s disjoint-block square-product conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 58 | Rossi’s permutohedron characteristic-polynomial conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 59 | Simmons–Weiss’s Hausdorff-measure question | ⬜ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 60 | Ferroni–Higashitani’s first-three interior Ehrhart question | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 61 | The Steiner triple system sail problem | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 62 | Ferroni–Morales–Panova’s cylindric Ehrhart-positivity conjecture | 🟡 | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 63 | Revised Tan–Zhou conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 64 | Braun–Bruegge’s bicyclic facet conjectures | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 65 | Gravgaard–Lee’s mixed Lüroth sumset conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 66 | Braun–Bruegge’s minimum facet conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 67 | Gravgaard–Lee’s large-digit Lüroth sumset conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 68 | Cyrusian–Kaplan’s ordinarization quasipolynomial question | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 69 | Gravgaard–Lee’s Lüroth diameter question | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 70 | Tom–Vailaya’s weighted trace conjecture | 🟡 | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 71 | Gravgaard–Lee’s mixed upper/lower Lüroth conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 72 | Pantone–Bóna’s asymptotic conjecture | ⬜ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 73 | Natalchenko–Sagdeev nonmixed-gap packing | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 74 | Pantone–Bóna’s second-largest-terminal asymptotic conjecture | 🟡 | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 75 | Vishnyakova's conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 76 | Pantone–Bóna’s third-largest-terminal asymptotic conjecture | ⬜ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 77 | Liu–Zhu packing and Natalchenko–Sagdeev covering | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 78 | Pantone–Bóna’s second-smallest-terminal asymptotic conjecture | ⬜ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 79 | Sonntag–Teichert conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 80 | Currie's conjecture on complexity 2n+1 and critical exponent | ⬜ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 81 | Erdős–Gyárfás point-degree spectrum conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 82 | Horňák–Woźniak conjecture | 🟡 | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 83 | En Gad–Yaakobi–Jiang–Bruck constant-weight strong WOM coding problem | ⬜ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 84 | López Pouso–Segura's node conjecture | 🟡 | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 85 | Asgarli–Ghioca–Yip blocking-pencil problem | ⬜ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 86 | Kauers–Koutschan recurrence conjecture | ✅ | clean | three-way agreement; operator identical to OEIS printing; recomputation exact |
| 87 | Two-difference Motzkin density | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 88 | Ekhad–Zeilberger’s most unfair bet conjecture | 🟡 | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 89 | Pula–Song–Wanless conjecture | ⬜ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 90 | McCrea's conjecture | ⬜ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 91 | Malek's conjecture | ⬜ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 92 | Lyon's conjecture | ⬜ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 93 | Coulangeon–Lazzarini’s two-shell conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 94 | Chen–Kitaev–Zhang's record conjectures | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 95 | Kovalev's conjecture | 🟡 | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 96 | Ferreira–Simon's diagonal Mittag–Leffler conjecture | 🟡 | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 97 | Coffey–Smith conjecture | ⬜ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 98 | Generalized Bulgarian solitaire limit shapes | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 99 | Merlini–Sala–Sala conjecture | ⬜ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 100 | Distance graphs with three missing differences | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 101 | Chaudhary–Khmiri–Mazhouda conjecture | ⬜ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 102 | Li's chromatic symmetric function signs | ✅ | clean | three-way agreement on all completed legs; coefficients 29/83/−6304/−6800/−8384 and CPET count 6,842 all reproduced independently |
| 103 | Higashitani–Kummer–Michałek conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 104 | Zhu's generalized Jacobi–Stirling conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 105 | Chappelon–Ramírez Alfonsín–Stamate’s leaf-type conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 106 | Spivey's three-player War | ✅ | clean | three-way agreement; independent simulator reproduces 90/180/19320 exactly |
| 107 | Hartke–Stolee–West–Yancey matching-excess conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 108 | Batista's Egyptian fractions | ✅ | clean | three-way agreement; 86 exceptions recomputed, exactly the b-file |
| 109 | Mallik–Diwan–Kothari degree-count conjecture | ⬜ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 110 | Pham's Bulgarian solitaire denominator degree | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 111 | Gyárfás’s planar degree-repetition problem | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 112 | Graffiti.pc Conjecture 318 | ✅ | DIVERGENCE | F1: hypothesis changed from |E(G)| to |E(Ḡ)| between source and repo; stale scope sentence F3 |
| 113 | Fan’s interval Riesz capacity-ratio conjecture | ⬜ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 114 | Baricz–Pogány's asymptotic-coefficient positivity conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 115 | Steinerberger’s greedy-energy Fourier conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 116 | Alexandersson's Fuss–Catalan conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 117 | Steinerberger’s quantitative Feldheim-tail conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 118 | Johnson–Kaya–Matzke conjecture on Babai spectra of paths | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 119 | Simon's stable-infimum conjecture | ⬜ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 120 | Rectangle partition asymptotics | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 121 | Ferreira–Simon's stochastic-order conjecture | ⬜ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 122 | Alexandersson’s parking-function excedance conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 123 | Ferreira–Simon's conjecture | ⬜ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 124 | Alexandersson’s transportation polytope conjecture | ⬜ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 125 | Karp–Vishnyakova–Zhang's gamma-quotient conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 126 | Mazák–Zrubák conjecture on complete graphs minus an edge | 🟡 | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 127 | Wang–Yang's Fuss–Narayana conjecture | ⬜ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 128 | Circular chromatic index of complete graphs minus a few edges | 🟡 | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 129 | Ferreira–Simon's Wright log-concavity conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 130 | Circulants with circular chromatic index in the upper half | 🟡 | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 131 | López Pouso–Segura's conjectures | 🟡 | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 132 | Random lonely runners on a fixed hyperplane | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 133 | Wang–Yang's conjecture | ⬜ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 134 | CUT Family B: nim-sequence threshold | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 135 | Cardon–Forgács–Piotrowski–Sorensen–White conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 136 | CUT arithmetic periodicity with a preperiod | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 137 | Csordas–Vishnyakova conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 138 | Eight-speed Loneliness Spectrum Conjecture | 🟢 | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 139 | Wagner's Laguerre-operator conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 140 | Seven-speed Amended Loneliness Spectrum Conjecture | 🟢 | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 141 | Novelli–Thibon's conjecture | 🟡 | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 142 | Six-speed Loneliness Spectrum Conjecture | 🟢 | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 143 | Bernardi–Morales's delta-process conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 144 | Five-speed Loneliness Spectrum Conjecture | 🟢 | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 145 | Gilmore's crossing–nesting conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 146 | Oravcová–Soták conjecture for five to eight distances | 🟢 | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 147 | Chow's conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 148 | Zhang's Question 8.4: deletion values of the lonely runner | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 149 | Zeng’s unscaled interlacing question | ⬜ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 150 | Eleven through fourteen lonely runners, all equality cases | 🟢 | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 151 | Sagan–Swanson conjecture | ⬜ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 152 | Ten lonely runners, unique equality case | 🟢 | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 153 | Chern–Fu–Lin’s joint Eulerian equidistribution conjecture | ⬜ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 154 | Nine lonely runners, unique equality case | 🟢 | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 155 | Chern–Fu–Lin’s three-statistic equidistribution conjecture | ⬜ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 156 | Eight lonely runners, all equality cases | 🟢 | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 157 | Defant–Engen–Miller’s Lassalle refinement conjecture | 🟡 | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 158 | Tight six-speed sets and seven-coordinate critical subtori | 🟢 | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 159 | Sagan–Wilson’s plactic centralizer conjecture | ⬜ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 160 | Fiscus–Hurlbert–Myzelev–Pence grid conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 161 | Sagan–Wilson’s plactic coefficient-mode conjecture | ⬜ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 162 | Nathanson’s linear-form Sidon systems conjecture | ✅ | clean | three-way agreement; repo statement stronger than the source questions |
| 163 | Athanasiadis–Chapoton’s polar preorder duality conjecture | ✅ | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 164 | wild-number-complete-graphs | (partial section) | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 165 | circular-index-upper-half-remaining-deltas | (partial section) | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 166 | circular-index-upper-half-delta-2-mod-4 | (partial section) | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 167 | circular-index-upper-half-delta-3-mod-4 | (partial section) | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 168 | shifted-lonely-runner-counterexamples | (partial section) | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 169 | steinke-zakynthinou-agnostic-vc | (partial section) | clean | partial labelled partial; scope document exemplary |
| 170 | frankl-generator-families | (partial section) | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 171 | lonely-runner-two-insertions | (partial section) | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 172 | erdos-granville-pomerance-spiro | (partial section) | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 173 | erdos-gyarfas-abelian-covers | (partial section) | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 174 | hadamard-2396 | (partial section) | doc-depth clean | no divergence at package-document depth (label ↔ lean-status scope agree) |
| 175 | erdos-sauer-research | (partial, docs note) | clean | research note; no solved claim |
| 176 | bollobas-erdos-tuza-research | (partial, docs note) | clean | research note; maximal vs maximum versions distinguished |
| 177 | erdos-essential-component-research | (partial, docs note) | clean | research note; no solved claim |
| 178 | erdos-oler-research | (partial, docs note) | clean | research log; no solved claim |
| 179 | bss-permanent-graph | (consequence, research branch) | clean | conditional corollary, premise declared at every level |
| 180 | vp-vnp-bounded-occurrence-3cnf | (consequence, research branch) | clean | conditional corollary, premise declared |
