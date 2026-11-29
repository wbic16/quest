# Paper 109 — pre-registered registry split (written before drafting, from the paper's bytes)

Run: THIRST FOR KNOWLEDGE daily quest, 2026-11-29, HISTORY FALLBACK — second
application of Will's standing rule (2026-11-28): "pick from history when no
new papers are available." Pick: the 2026-11-26 scan's deferred shortlist
paper, arXiv:2611.34905v1 — Arina Pambukyan & Hayk Nersisyan, "Sliding-Window
Detection of Hidden Regimes under Stochastic Switching" (math.PR/ST, 29 pp).
Blind seal committed before download: thirst-quest commit bcff63a (NI 0.0091
[0.006, 0.013], new 11 [7, 16], rev 0, axis p=0.04, links 11 internal /
3 cross-cluster, 3 questions, Oracle 62 [55, 70] hold — ledger bookkeeping
only). Files as Paper 109, Chapter 126 — the blocked ePrint ingestion (Liu,
Zhang & Ren) re-slots to Paper 110 (see p112/BLOCKED.md, updated by this pass).

Entering state (verified first-hand on before.phext, sha256
03227d39d4737e1b9a70ad5cbcc34f03e9a4407e755801d1c3786c612033e492): registry
2,654 — True 691 (455 stipulated / 236 verified); Unknown 1,954 (attributed
1,767 / open 97 / synthesis 88 / estimate 2); False 2; Fiction 7. Concepts
1,201 (1.2.1–1.2.1201). Questions through Q488. Author checks through #115.
Machines 379 (341 stated / 38 inferred). Papers 107. Frontier pool 1,160.

## New concepts: 11 (1.2.1202–1.2.1212), all Unknown/attributed

- 1.2.1202 the window decoder — the nearest-mean decoder (5) and the general
  linear decoder (6) with known regime means; the window is the decoder
  itself, judged by the stationary misclassification probability (§2.3)
- 1.2.1203 κ, switches per resolution time — resolution time σ²/Δ², switch
  rate s̄, κ = s̄σ²/Δ²; the single parameter the window rule is a function
  of (§2.2) — instrument rule: κ is used at every distinct point of the
  argument (rule, asymptotics, experiments), so it stands alone
- 1.2.1204 the baseline bound — Proposition 3.1: the standard bound that
  prices every switch-containing window as an error (§3)
- 1.2.1205 the half-window law — Theorem 3.2: a switch inside the window
  costs exactly 1/2 on average over its position; time-reversal form for
  every reversal-invariant decoder; the sandwich P̄(m)(1−…) ≤ error ≤
  P̄(m) + (s̄/2)·A(m)-form with the p_min^{m−1} factor (§3)
- 1.2.1206 the window rule and its sharp asymptotics — Corollary 3.3:
  minimizing A(m) is near-optimal; P* = I-form in general, and for Gaussian
  common variance P* = 4κ log(1/κ)(1+o(1)) — twice the Bayes filter's
  error; the optimal window is a function of κ alone (§3)
- 1.2.1207 window shape: exponential weights — Proposition 3.4: geometric
  weights cut the uniform window's factor 2 to at most 2 log 2 ≈ 1.39 (§3)
- 1.2.1208 Bayes-rate window weights — Proposition 3.5: two-block /
  κ-shaped weights attain the Bayes rate to first order; a single linear
  decoder need not lose any constant (§3) — split from 1.2.1207 under the
  split rule: the paper uses the two weight families apart (different
  propositions, different limits)
- 1.2.1209 centred windows — Proposition 3.6: the offline centred window
  beats the trailing window by a factor 1.6–3.0 in the experiments; the
  smoother gains a further 1.3–2.0 (§§3, 6) — used apart from the causal
  shapes everywhere, so it stands alone
- 1.2.1210 the switch-cost law — Theorem 4.1 + Corollary 4.3: for K
  regimes the error is the single-regime error plus the expected total
  cost of the window's switches, up to the ≥2-switch term; the K-regime
  window rule reads off it (§4)
- 1.2.1211 the geometry of a switch — Proposition 4.2: a switch j→i costs
  1 − h_ij/|μ_i − μ_j| (adjacent regimes: exactly 1/2); for Gaussian
  equally spaced means a switch across d gaps costs the window
  2d(2d−1) times what it costs the filter (§4)
- 1.2.1212 the information clock — Propositions 5.1 + 5.2 filed as ONE
  concept under the split rule (always together, never apart: §5's single
  application): raw increments of the reflected walk carry an unavoidable
  boundary term (5.1); the position-aware decoder is governed by an
  information clock advancing by each step's signal-to-noise ratio (5.2);
  holding walls cost nothing per step, bouncing walls cost the step
  entire (§5)

No foundation laid (the paper assumes its HMM/sub-Gaussian machinery as
standard). No revision: the held sequential/regime scrolls stand exactly
as filed — the paper prices a decoder family beside the held machinery;
under the revision rule a parallel price is a new concept, never a
revision (the seal foresaw 0; the Paper 105/107 phantom shape).

## Chapter 126 scrolls (9 additions)

- 126.1.1 delta — Unknown/attributed
- 126.1.2 formal core — Unknown/attributed
- 126.1.3 house check — **True/verified** (override; the recomputations
  only: 2 log 2 = 1.3863 against the printed 1.39; 4κ log(1/κ) at
  κ = 10⁻³, 10⁻⁴ against §6's printed ratios 0.66–0.72 and the optimal
  errors 0.0172–0.0176; the adjacent-switch cost 1 − (Δ/2)/Δ = 1/2
  against Proposition 4.2's printed 1/2 and the jump limit 0.75 against
  the experiments' 0.755–0.771; the d-gap multipliers 2d(2d−1) = 2, 12,
  30; the p_min^{m−1} spot value 0.9724 inside §6's printed 1−2.9% band)
- 126.1.4 caveats — Unknown/attributed
- 126.1.5 open questions — Unknown/open (Q489–Q491)
- 126.1.6 author check #116 — **True/verified** (override; NO EVIDENCE,
  bounded as stated: system terms at zero entire in the held text; both
  authors new by full name; the paper's own reference [24] is
  Pambukyan's prior regime-recoverability work, filed as prior art of
  the ordinary kind, no phext engagement)
- 126.2.1 synthesis — Unknown/synthesis (cluster O extended; J declined
  54th; infrastructure declined 38th)
- 126.2.2 cluster ruling — Unknown/attributed
- 126.3.1 references/frontier — Unknown/attributed (hand census entire:
  31 references — 0 filed, 0 in-queue (every surname hit adjudicated a
  namesake by full name), 31 new at would-be ranks 1,161–1,191 in
  bibliography order; pool 1,160 → 1,191)

## Machines: +2 stated (379 → 381; 343 stated / 38 inferred)

The Bayes filter is the work's stated benchmark machine, named in the
delta without a new entry (it is the held optimal-filter ground the
paper prices against). Two machines drawn as stated: the window-decoder
machine (accumulate the window, average, nearest-mean verdict) and the
information-clock machine of §5 (advance by each step's SNR; decode
when the clock, not the step count, fills the window).

## Axis, judged in writing at filing time, before scoring

(a) The paper's centre of gravity is a field or kind of quantity with
no held slot — NO: hidden-regime estimation, sequential decoding and
switching processes are held ground (the book carries the HMM frame,
regime and sliding-window/EWMA machinery across its sequential papers;
cluster O holds the statistics of judging from data). (b) A held
concept merely re-read to receive it — not applicable in the axis
direction: the paper is received by shared machinery. (c) Its bridges
are analogies of shape rather than shared machinery — NO: Chernoff
exponents, Bayes error and Markov switching are the machinery itself.
Axis actual: NO.

## Sensitivity filing (permitted alternative, scored both ways)

Fold the centred windows (1.2.1209) into the window-shape concept
(1.2.1207) — the coarser grain the split rule permits a filer to argue
(the centred window is a weight shape on the same linear decoder):
10 new concepts, NI 10/1211 = 0.0083. Headline stands on the first
filing (11 new, NI 11/1212 = 0.0091).
