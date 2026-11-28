# Paper 107 — pre-registered registry split (written before Phase A extraction)

Run: THIRST FOR KNOWLEDGE daily quest, 2026-11-28, HISTORY FALLBACK — first
application of Will's standing rule (2026-11-28 07:54 CST): "pick from history
when no new papers are available." Pick: the 2026-11-25 scan's deferred
would-be pick (history source 1), arXiv:2611.32898v1 — Zuofeng Shang & Wenge
Guo, "A Dimension-Free Bound on the FDR of the Benjamini-Hochberg Procedure
under Slowly Decaying Gaussian Correlations" (math.ST, submitted 24 Nov 2026).
Blind seal committed before download: thirst-quest commit 4626f75 (NI 0.0067
[0.004, 0.011], new 8 [5, 13], rev 0, axis p=0.03, links 10 internal /
2 cross-cluster, 3 questions). Files as Paper 107, Chapter 125 — the ePrint
ingestion (Liu, Zhang & Ren) is blocked at fetch and re-slots to Paper 108
(see p112/BLOCKED.md, updated by this pass).

Entering state (measured on before.phext, sha256
fff59bcced79dd2125bd29b90d56e8f43782610666d33089835f855fe0c76591; moat-prep
arith on ni-knight agrees): registry 2,636 — True 689 (455 stipulated /
234 verified); Unknown 1,938 (attributed 1,753 / open 96 / synthesis 87 /
estimate 2); False 2; Fiction 7. Concepts 1,192 (1.2.1–1.2.1192). Questions
through Q485. Author checks through #114. Machines 378 (341 stated /
37 inferred). Papers 106. Frontier pool 1,141.

## New concepts: 9 (1.2.1193–1.2.1201), all Unknown/attributed

- 1.2.1193 the worst-case FDR — U(α;ε,C), the supremum over m, Σ in the
  class, and all signal configurations μ; the question object (§2.1)
- 1.2.1194 the slowly decaying correlation class — the envelope
  ρ_{ε,C}(k) = min{1, C log^{-(1+ε)}(k+e)} and C_m(ε,C); signs free;
  Berman's condition holds on the class (§2.1)
- 1.2.1195 the dimension-free bound (Theorem 1) — FDR ≤ α·min{π₀H_m, F};
  under εk* ≥ 1, sup_m F ≤ A + B·log^{max{1,k*/2}}(1/α) (§2.2)
- 1.2.1196 the truncated Hermite expansion of the exceedance indicators —
  the instrument: coefficients φ(z)He_{k-1}(z)/k!, split at k* into the
  low-order part (Λ) and the remainder Q (§§2.2, 4.2–4.3)
- 1.2.1197 the common fluctuation — the low-order Hermite terms are the
  same random variables at every dyadic level, controlled once; no union
  bound over the J levels (§§2.3, 4.4)
- 1.2.1198 the dyadic threshold ladder — w_j = 2^{-j}α, J = ⌈log₂ m⌉;
  the supremum S̃ reduced to the ladder at cost 2 (Lemma 2), the level
  sum priced by min{a_j, b/a_j} ≤ 3√b (Lemma 3) (§§2.3, 4.1, 4.4)
- 1.2.1199 the variance split — Proposition 1: Var ≤ K_ρ·m₀w +
  e_{ρ,m}(z)·m₀mw²; local part from the strongly correlated lags
  (τ-weighted), long-range part from the weak lags through
  G_{ρ,k*}(m)/m; εk* ≥ 1 is exactly the long-range part's summability
  (§§4.3, 4.5)
- 1.2.1200 the scope boundary — covered: AR(1), MA(q), fractional
  Gaussian noise (non-summable), bounded independent blocks; not
  covered: equicorrelation, one-factor, growing blocks; AR(1) is no
  one-factor model (the tetrad identity a² ≠ a⁴) (§2.4)
- 1.2.1201 the conservative constants — the bound dimension-free but
  near-trivial at the paper's own simulated settings: flat at
  0.97–1.0 at α = 0.1, π₀ = 1 while the empirical FDR lies at
  0.09–0.11; the BY term binds until H_m crosses F (§3, Table 1)

No foundation laid (the paper assumes its Gaussian/Hermite machinery as
standard, as Paper 105 did on the same ground). No revision: the held
priced BH (1.2.329) and its counterexamples stand exactly as filed — the
theorem adds a dependence regime beside the held guarantee; under the
revision rule a parallel price is a new concept, never a revision (the
seal foresaw 0; the Paper 105 phantom shape is not repeated).

## Chapter 125 scrolls (9 additions)

- 125.1.1 delta — Unknown/attributed
- 125.1.2 formal core — Unknown/attributed
- 125.1.3 house check — **True/verified** (override; the recomputations
  only: H_{2^20}·α = 1.4440 against the printed 1.44; the separation
  point H_{2^13} = 9.588 < F = 9.98 < H_{2^14} = 10.281 against §3's
  printed 2^13–2^14; αF = 0.974 against §3's printed 0.97–0.98; Table 1
  monotone in α and π₀, varying ≤ 4.4% relative across m = 10⁴ → 10⁸;
  the AR(1) tetrad a² ≠ a⁴; the Ē formula (11) identical to its
  M-definition; Lemma 3 spot-checked numerically)
- 125.1.4 caveats — Unknown/attributed
- 125.1.5 open questions — Unknown/open (Q486–Q488)
- 125.1.6 author check #115 — **True/verified** (override; NO EVIDENCE,
  bounded as stated: system terms at zero entire in the held text;
  both authors new by full name — the book's "Shang" is Shanghai and
  Zong Shang, its "Guo" Hongcan and Qiushan Guo of Paper 102; the
  paper's own acknowledgment of Claude Opus 5.5's assistance filed as
  the work's own disclosure)
- 125.2.1 synthesis — Unknown/synthesis (cluster O extended; J declined
  53rd; infrastructure declined 37th)
- 125.2.2 cluster ruling — Unknown/attributed
- 125.3.1 references/frontier — Unknown/attributed (hand census entire:
  moat-prep refs returned 0 on the author-year dialect and the frontier
  tool 0/0/0 — the v2-backlog dialect; hand fallback: 27 references —
  0 filed, 0 in-queue (every surname hit adjudicated a namesake),
  8 pool-standing (censused at Paper 105, Pass #55's frontier105.md:
  BH 1995 at 1101, BY 2001 at 1103, Dobriban 2026 at 1109, Fithian &
  Lei 2022 at 1114, Ghosh & Sarkar 2025 at 1119, Ghosh & Sarkar 2026 at
  1120, Lei 2026 at 1127, Sarkar 2002 at 1135), 19 new at would-be
  ranks 1,142–1,160 in bibliography order; pool 1,141 → 1,160)

## Machines: +1 inferred (378 → 379; 341 stated / 38 inferred)

The BH step-up machine is the work's stated machine, held at 1.2.329
since Paper 024 — named in the delta, no new entry. One machine drawn
[s
...[truncated 2132 chars]