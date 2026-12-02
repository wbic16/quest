# Paper 114 — pre-registered registry split (written before drafting, from the paper's bytes)

Run: Will-posted in MOAT 2026-12-01 18:01 CST — arXiv:2611.37942v1 —
Stephen Chung & Wenyu Du, "PocketRL: Training a 7B Language Model
with Reinforcement Learning on One RTX 5090" (cs.LG, submitted
2026-11-27). Blind seal committed before any fuller access:
thirst-quest commit 51a9d0a (NI 0.0072 [0.0048, 0.0104], new 9
[6, 13], rev 0, axis p=0.05, links 8 internal / 3 cross-cluster,
3 questions, Oracle 62 [55, 70] hold — ledger bookkeeping only).
Files as Paper 114, Chapter 130 — the blocked ePrint ingestion
(Liu, Zhang & Ren) yields the slot and re-slots to Paper 115 /
Chapter 131 (see p112/BLOCKED.md, updated by this pass).
Post-sample paper: the pre-registered sample closed 12/12 on
2026-11-24 (verdict FALSE); the protocol's §3 filing rules and
§4 script scoring are kept voluntarily, as in Papers 105–113.
LEAN IS BANNED (Will, 2026-11-29): no Lean leg runs in this pass;
the registry is regenerated as data only.

Entering state (verified first-hand: before.phext sha256
9d24cdc8215b43a08f77231c245b4f717d36c5a3f861b8ba435cd6bd1962ed21;
2,727 scrolls): True 696 (454 stipulated / 242 verified);
Unknown 2,022 (attributed 1,831 / open 99 / synthesis 90 /
estimate 2); False 2; Fiction 7. Concepts 1,246 (1.2.1–1.2.1246).
Questions through Q498. Author checks through #118. Machines
386 (348 stated / 38 inferred). Frontier pool 1,252.

## New concepts: 14 (1.2.1247–1.2.1260), all Unknown/attributed

- 1.2.1247 ActGRA — the gradient and optimizer state of each
  layer projected onto a basis fitted to the layer's own input
  activations: Z = (1/√N) Ω X_fit from the randomized range
  finder, Q from the QR factorisation of Z^T; S = GQ formed
  during backpropagation from the projected activations
  Q^T x_t, the full gradient never materialized (§2.1)
- 1.2.1248 the retention ratio and the random-basis price —
  ρ(Q) = ||GQ||_F²/||G||_F²; Proposition 1: a uniformly random
  rank-r basis retains r/k in expectation (the same price for
  LoGRA's random sign matrix, conditional on full rank) (§2.1,
  App. A.1)
- 1.2.1249 the fitted-basis retention bound — Proposition 2:
  E[ρ(Q)] ≥ 1 − (||Γ||_op²/||G||_F²)·((r−1)/(r−q−1))·Σ_{j>q}
  σ_j(X)²; if rank(X) ≤ r then ρ(Q) = 1 almost surely (§2.1,
  App. A.1)
- 1.2.1250 the isotropic retention identity — Proposition 3:
  under isotropic conditional second moments of the output
  gradients, the gradient's expected retained fraction equals
  the activations' captured fraction ||XQ||_F²/||X||_F²
  (App. A.2) — spent apart in its own appendix, under its own
  stated assumption
- 1.2.1251 compressed-space Adam — the first moment kept as an
  EMA of the projected gradient S; the second moment one
  scalar per row (RowAdam, after LoGRA); the update lifted by
  Q^T with scale c = √(k/r); storage dr + d + kr against
  standard Adam's 2dk (Eqs. 4–5)
- 1.2.1252 basis refitting and momentum transport — a fresh
  basis every T updates (T = 8 as run); the first moment
  carried across by M ← M Q_old^T Q_new (after Flora); the
  row scalars carried unchanged; Appendix A.3: the weight
  update is invariant to the basis chosen within the fitted
  subspace, before and after a refit (§2.1, App. A.3, App. B)
- 1.2.1253 the quantized rounding remainder — each BF16 weight
  carries a signed four-bit count n_t in units of h(w_t)/16,
  h the BF16 gap at the weight's magnitude; the saved
  difference joins the next update in FP32 before rounding,
  and the new leftover is stochastically rounded back into
  the count; 2.5 bytes per weight in place of an FP32 master
  copy (§2.2, Eq. 7)
- 1.2.1254 the one-byte remainder variant — at 1.5B the main
  runs spend an eight-bit remainder: the factor 16 replaced
  by 254 and the count clipped to [−127, 127] (App. C.1) —
  split from 1.2.1253 under the split rule: a different
  quantizer, spent apart in its own appendix passage and in
  every 1.5B main run
- 1.2.1255 shared training and inference weights — the same
  BF16 weights are trained and served; no FP32 master copy
  and no separate 16-bit inference copy is kept (§2.2, Fig. 3)
- 1.2.1256 the PocketRL memory budget — Table 1 on
  Qwen2.5-Math-7B: persistent memory 113 GiB → 18 GiB
  (house-recomputed 113.49 → 17.84, an 84% reduction);
  optimizer state 56.74 GiB → 0.61 GiB; the remainder costs
  3.04 GiB (§2.2, Table 1)
- 1.2.1257 the single-consumer-GPU RLVR regime — 7B trained
  on one RTX 5090 and 27B on four, no CPU offloading, where
  the five compared codebases need at least two 5090s at 7B
  or OOM at 27B; 100 steps at $1.40 (7B) and $23.59 (27B) on
  RTX 5090s, 78% and 77% below the next cheapest
  configurations (§3.1, Table 2)
- 1.2.1258 the released-model cost frontier — PocketRL-7B
  trained for $4.71, 8.7% of the next-cheapest released
  model's $54, at a six-set mean of 43.0% against the
  released mean 42.1%; the 1.5B model at $5.31 against a
  next-cheapest $99 (§3.2, Table 3, Fig. 1)
- 1.2.1259 activation concentration and the retention
  correlation — the leading 128 directions capture 67.7% of
  the activations' squared norm on Qwen2.5-Math-1.5B against
  7.3% expected of a random subspace; activation and
  gradient retention correlate at Pearson 0.94 across 42
  weight matrices; ActGRA's per-matrix retention varies far
  more than the random basis's (std 18.6 against 2.4 points)
  (App. E.1)
- 1.2.1260 low-rank restriction as a regularizer (the paper's
  stated hypothesis) — dense training finishes below ActGRA
  at both 1.5B (30.3 against 32.9) and 7B (40.1 against
  43.0); the paper hypothesizes that restricting each update
  to a low-rank subspace reduces fitting to noise in the
  sampled rewards (§3.2) — filed attributed as a hypothesis,
  its mechanism untested in the paper

No foundation laid (the paper spends its linear algebra and
its RL machinery as standard). No revision: the held
RL-training scrolls (RLTT Ch 65, Huginn Ch 66, the verifiers
Ch 90, ALW Ch 72) stand exactly as filed — PocketRL prices
RLVR's memory beside them; under the revision rule a parallel
price is a new concept, never a revision (the seal foresaw 0;
the phantom shape priced the same way a sixth time).

## Chapter 130 scrolls (9 additions)

- 130.1.1 delta — Unknown/attributed
- 130.1.2 formal core — Unknown/attributed
- 130.1.3 house check — **True/verified** (override; the
  recomputations only: Table 1's columns sum to 113.49 and
  17.84 GiB, a reduction of 84.28% against the printed 84%;
  $4.71/$54 = 8.72% against the printed 8.7%; the released-
  model multiples 99/5.31 = 18.64 and 54/4.71 = 11.46 against
  the printed 18.7× and 11.5×; Table 2's step-cost cuts
  78.19% and 77.06% against the printed 78% and 77%; the 7B
  H100 time cut 60.87% against the printed 61%; the 27B
  gains 13.45 and 16.83 points against the printed 13.5 and
  16.9; Proposition 1's printed prediction 7.35% at rank 128
  implies k = 1741.5; the retention ratio 45.5/7.3 = 6.23;
  the remainder ablation drop 69.05 − 60.9 = 8.15; Table 3's
  ActGRA six-set means recompute to 32.95, 42.98 and 64.73
  against the printed 32.9, 43.0 and 64.7 — 19/19 PASS)
- 130.1.4 caveats — Unknown/attributed
- 130.1.5 open questions — Unknown/open (Q499–Q501)
- 130.1.6 author check #119 — **True/verified** (override; NO
  EVIDENCE, bounded as stated: phext-system terms at zero
  entire in the held text; both authors new by full name.
  The paper's printed §6 disclosure — the methods and the
  original codebase were found by an autonomous rStation
  agent, human-verified, reproduced and extended by the
  authors — is recorded as printed)
- 130.2.1 synthesis — Unknown/synthesis (cluster AT extended;
  J declined 57th; infrastructure declined 41st)
- 130.2.2 cluster ruling — Unknown/attributed
- 130.3.1 references/frontier — Unknown/attributed (census:
  36 references — 1 filed (OlympiadBench = Paper 057, via
  queue rank 21), 1 probable adjudicated not the filed work
  (the Qwen3.8-27B model card against queue rank 17's Qwen3
  Technical Report, Paper 053 — a different artifact), 34
  new by the tool plus the adjudicated probable = 35 new at
  would-be ranks 1,253–1,287; pool 1,252 → 1,287)

## Machines: +2 stated (386 → 388; 350 stated / 38 inferred)

Two machines drawn as stated: the ActGRA update machine
(Algorithm 1: refit on schedule, project the gradient in the
backward pass, run the compressed moments, lift, apply, and
carry the remainder) and the rounding-remainder machine
(keep the leftover of every rounding as a four-bit count;
add it to the next update before rounding; stochastically
round the new leftover back). No machine is inferred.

## Axis, judged in writing at filing time, before scoring

(a) The paper's centre of gravity is a field or kind of
quantity with no held slot — NO: RLVR training is cluster
AT's home ground (RLTT Ch 65, Huginn Ch 66, Training
Verifiers Ch 90) and gradient compression is shared training
machinery. (b) A held concept merely re-read to receive it —
not applicable in the axis direction: the paper is received
by shared machinery. (c) Its bridges are analogies of shape
rather than shared machinery — NO: QR factorisation,
projection and rounding-error feedback are the machinery
itself. Axis actual: NO.

## Sensitivity filing (permitted alternative, scored both ways)

Fold the one-byte remainder (1.2.1254) into the quantized
rounding remainder (1.2.1253), fold the isotropic retention
identity (1.2.1250) into the fitted-basis retention bound
(1.2.1249), and fold the released-model cost frontier
(1.2.1258) into the single-consumer-GPU regime (1.2.1257):
11 new concepts, NI 11/1257 = 0.0088. Headline stands on the
first filing (14 new, NI 14/1260 = 0.0111).
