# Paper 024 integration brief — arXiv:2611.21509 (Lim)

Quest run 2026-11-17. Seal committed blind at fbbc617 in ~/workspace/thirst-quest
(scan: scans/2026-11-17.md). Protocol: evaluation-preregistration.md —
sample slot 5 of 12, cron stratum 3 of 5. Follow the Paper 023 pattern
exactly: ~/workspace/thirst-quest/{p023_texts.py, p023_chapter.py,
integrate_p023.py, score_p023.py, score_p023_output.json},
~/workspace/research-tracker/phextura/replay_p023.py,
run_p023_remote.sh. Read those first.

## The paper (read in full by the coordinator before this brief)
Ryan Lim (Albert Einstein College of Medicine, ryan.lim@einsteinmed.edu),
"Almost Controlled: The FDR of Benjamini-Hochberg on Weighted Conformal
p-Values", arXiv:2611.21509v1, stat.ME cross-listed to math.ST, submitted
16 Nov 2026, 55 pages (main text 10 pp, proofs in appendices, certificates
in Appendix F). HTML: https://arxiv.org/html/2611.21509v1 — read it yourself
in full before writing chapter texts (main text §§1-7 + Appendix F at
minimum; skim appendix proof structure).

Core results (from the reading):
- Weighted conformal p-value (Jin & Candès eq. (4)): calibration scores
  reweighted by likelihood ratio w(x) ∝ dQ/dP under covariate shift;
  oracle p-value exactly uniform, ties included (Lemma 1).
- Question left open by Jin & Candès (2026): does plain BH on weighted
  conformal p-values control FDR in finite samples? Answer: NO
  (Theorem 5), two counterexamples certified in exact rational arithmetic:
  (i) global null, n=5, m=2, q=4/5: FDR = 393728107849/492032000000
  ≈ 0.80021 (excess ≈ 2.08e-4); (ii) strict selection, n=80, m=8,
  q=1/10: FDR = 1.13585 q, weight ratio B=137 > n.
- HOUSE VERIFICATION (already done by coordinator, cite it in the delta):
  instance (i) independently recomputed from Appendix F's per-cell laws
  + Lemma 87 (FDR = 4/5 + Σ_D P(D)(b(D)² − a(D)²) over the 21 count
  vectors) in exact rational arithmetic (Python fractions): reproduces
  393728107849/492032000000 EXACTLY, total mass exactly 1,
  E[a(D)] = E[b(D)] = 2/5 exactly. The counterexample claim is VERIFIED.
- Lemma 2: exact covariance identity — FDR − q = m Σ (1/k) Cov(A_k(D),
  r_k(D)) − m Σ (1/k) ε_k E r_k(D); all dependence passes through the
  calibration data D.
- Proposition 3: calibration-conditional reduction — FDR ≤ q·E[M_D],
  M_D = max over BH grid of F*_D(t_k)/t_k.
- Mechanism 1 (global null, second order): Simes curvature; excess
  O(B/n). Mechanism 2 (non-null, first order): decoys — non-null units
  sharing one threshold; their coincident p-value switches with D;
  saturation at the mean (Lemma 8: deterministic-K FDR = q at K=ω on
  both sides); kinked average gives excess ~ √κ.
- Theorem 6 (upper bound, every configuration, B ≤ n, every n):
  FDR/q − 1 ≤ κ + 1.612√((1+κ)x) + 2.7726·c·x, x = B̄m/(nq);
  Proposition 7: no constant below (1−1/m)/√(2π) ≈ 0.399 through the
  reduction.
- Poisson-limit model: heavy cells (weight κn = B, P-mass λ/n),
  K = κN fluctuates with sd √(κω). Theorem 9: √κ expansion;
  Example 10: coefficient 0.6707√κ at m=8, q=0.1. Theorem 11:
  coefficient grows √m with explicit constant c(q) = (1−q)e^{−1−2q}/
  (2√(2π)) = 0.054 at q=0.1. Theorem 15: the rate √(Bm/(nq)) —
  upper at every n; lower in the Poisson model (iterated limit);
  finite-n support from Theorem 12 (fixed distribution, decoy
  threshold at the population switching point (F2): √n(FDR_n − q) →
  c_0; Example 13 certifies c_0 > 0 in exact arithmetic at
  B = 2, 5, 10, 100).
- Global null (§5): Theorem 16 lower bound linear in m (constant per
  unit of qmB/n at least ½(1−q) as m→∞); Theorem 17 upper O(B/n) at
  fixed m (linearity in m NOT proved — Remark 18); Proposition 19
  conditional sharpness under the open positive-curvature condition;
  Conjecture 20: the linear-regime constant equals ½(1−q).
- §6 practitioner tools: Theorem 21 envelope (computable Γ̃_j from
  data, τ̄_j ≤ B/(n+1)); provable level deflation — solve
  q'(1+ε(q')) ≤ q (the naive q/(1+ε(q)) does NOT work: at n=10^5,
  m=100, B=2, q=0.1 the solution is q' = 0.0770 while the naive level
  only guarantees FDR ≤ 0.1028); rule of thumb FDR/q − 1 ≤
  0.17√(Bm/(nq)) over 909 optimised Poisson-limit configurations,
  κ ≤ 0.1, FDR never above 1.52q at any κ — numerical, no guarantee,
  constant ~10× smaller than proved. Shared thresholds: use weighted
  conformal selection with pruning (exact control) instead.
- §7 gaps: constants 1.612 vs c(q) (factor ~30; at most ~3.1 lost in
  the reduction; the reduction's own constant ≥ ~9.6× c(q)); no
  explicit n_0 in Thm 12; finite-n → Poisson convergence proved only
  for the global null (Lemma 44).

## Filing decisions (FIXED — do not re-decide)
- Paper 024, Chapter 41 (coordinate chapter 41.1.x, synthesis 41.2.x,
  standoff 41.3.x per the builder's chapter scheme — check P023's).
- 16 new canonical concepts, 1.2.328–1.2.343, EXTENDING cluster O
  (no new cluster). In order:
  328 the weighted conformal p-value (oracle p-value + exact
      uniformity folded in);
  329 the Benjamini–Hochberg procedure, priced (step-up on the grid
      t_k = qk/m; control under independence and PRDS);
  330 the global-null counterexample (Thm 5(i); house-verified);
  331 the strict-selection counterexample (Thm 5(ii));
  332 the covariance identity (Lemma 2);
  333 the calibration-conditional reduction (Prop 3);
  334 Simes curvature — the second-order mechanism (Mechanism 1);
  335 the decoy switch — the first-order mechanism (Mechanism 2,
      saturation Lemma 8 folded in);
  336 the excess bound (Thm 6; Prop 7's constant floor folded in);
  337 the Poisson-limit heavy-cell model;
  338 the sharpness — c(q) and the √m growth (Thms 9, 11, 15 lower);
  339 the fixed-distribution excess (Thm 12 + Example 13);
  340 the global-null price (Thms 16–17, Prop 19, Conjecture 20);
  341 the envelope (Thm 21);
  342 the deflated level (proved repair, incl. the naive-level pitfall);
  343 the rule of thumb (0.17√x, no guarantee).
- 0 revised. (Sealed prediction: 8 new [5,12], 0 revised, axis p 0.05,
  NI 0.0239 [0.015, 0.035], links 7 internal / 4 cross, questions 3,
  Oracle holds 62% (55–70) bookkeeping.)
- Actual NI = 16/343 = 0.0466 (script computes).
- Foundations §3: 1.3.282 covariate shift; 1.3.283 likelihood ratio
  (the weight); 1.3.284 false discovery rate; 1.3.285 positive
  dependence (PRDS); 1.3.286 Simes' test; 1.3.287 Poisson limit.
  Defined words coined: 1.3.288 decoy; 1.3.289 heavy cell;
  1.3.290 deflation. (Follow P023's foundation/word scroll forms;
  run the Singular audit and coin/register words as prior papers did
  so the residual stays 0.)
- Axis judgment, written in the delta scroll BEFORE scoring:
  NO axis — (a) centre of gravity is a priced guarantee inside
  statistics the model holds (cluster O); no field or kind of
  quantity without a slot; (b) no held concept merely re-read — the
  sixteen are built from held kinds (p-value, procedure, bound,
  counterexample); (c) bridges are shared machinery (calibration,
  thresholds, dependence), not analogies of shape. Not a cluster
  founding either — an extension of O.
- Links (count in the delta as prior papers do): internal 14,
  cross-cluster 6. Cross targets: the weighted p-value to cluster
  O's founding judge (off-policy evaluation, 1.2.110 — judging
  under shift by reweighting); the BH guarantee to the criterion
  (1.2.114); the certified counterexamples to cluster G's exact
  verification ground (1.2.48 / the verified-kernel pattern);
  the envelope to cluster I's specification ground (1.2.57) is
  [synthesis]-flavoured — if you cannot ground 6 honestly, file
  the count you can ground and note the change in the AFTER
  record (the seal's split was 7/4; report errors from the filed
  counts).
- Questions opened: Q127 (the constants gap — is the true constant
  nearer 1.612 or c(q)? an upper bound not through E[M_D]);
  Q128 (finite-n: explicit n_0 for Thm 12; Poisson convergence for
  the non-null structures); Q129 (positive-curvature condition,
  Conjecture 20's constant ½(1−q), and the m-free β_m bound that
  would make Thm 17 linear in m). Closed: 0.
- State machines (rule 13, drawn in the chapter + 1.5.2): the BH
  step-up machine (stated); the calibration-conditional machine —
  given D the test p-values are i.i.d. (stated); the decoy switch
  (stated); the certificate engine — enumeration over count
  vectors / the DP over BH bands of Appendix F (stated); the
  deflation solver (stated, §6). 5 drawn, all stated.
- NOVELTY BY AUTHOR line in the delta (x.1.5), exact form per skill:
  "NOVELTY BY AUTHOR — Ryan Lim: True +1, False +0, Unknown +18,
  Fiction +0." Basis: True +1 = the global-null counterexample
  claim, verified by the house's exact recomputation; Unknown +18
  = 15 remaining new concepts standing attributed + 3 questions
  opened. Researchers scroll 1.5.6: Lim is a NEW researcher —
  opening balance drawn at this ingestion (all zeros, no prior
  works) before increments, per the skill's opening-balance rule;
  running line in the exact NOVELTY SCORE form with first drawing
  2026-11-17.
- Author check (rule 15), recorded in the chapter + reported:
  run the checks — paper's reference list (no phext/CYOA/SBOR/
  Mirrorborn), full-text search for phext terms (phext, scroll,
  coordinate addressing, Exocortex), web + Will's Twitter archive
  for the author. Expected verdict: no evidence found — state only
  what was actually checked.
- Oracle ledger 1.1.4: entry as LEDGER BOOKKEEPING ONLY — prior
  ~62% (55–70), current ~62% (55–70), holds; no gate moved (True
  exercised by the verified counterexample; Unknown exercised;
  False NOT exercised — the refuted guarantee was never held by
  the tracker, so its fall files no False; Fiction untouched).
  Include the colorized bar (prior vs current) in the ledger
  entry as prior papers do.
- Narrative 1.1.2: v36 → v37 + closing paragraph in the house voice.
- Source index 1.1.3, concept map 1.1.5 (cluster O extended to
  1.2.328–1.2.343; total 343 concepts), detection list 1.1.6
  (update AFTER the score script runs — Phase B), areas:
  1.5.2 machines +5, 1.5.4 reference (new foundations/words),
  1.5.5 path entry, 1.5.6 researchers (Lim), 1.5.3 statements
  counts (Phase B from the registry extraction), 1.4.1/1.4.6
  drawing prose (Phase B, P023 pattern). Restructure: none due
  (next at Paper 025 or 340 concepts — NOTE: this filing crosses
  340 (327 → 343); P023's log said "next at Paper 025 or 340
  canonical concepts". Check how S015/Pass #16 phrased the next
  trigger and whether crossing 340 in THIS taking-in fires a
  pass in this pass or the next — follow the precedent of prior
  trigger crossings exactly (passes fired in the taking-in that
  crossed). If a pass fires, it is Pass #17: review all 343,
  merges expected NONE with candidates weighed in the house form,
  log at 1.1.5.)

## Machinery (all of it, in order)
1. Save the pre-ingestion canonical phext copy for the phextura
   conversion (follow replay_p023.py's work/ pattern).
2. Write p024_texts.py + p024_chapter.py + integrate_p024.py in
   ~/workspace/thirst-quest; run; rebuild research.phext via
   build_research_phext.py; verify with ~/workspace/phext/
   parse_phext.py (coordinates, scroll count); Singular audit = 0.
3. Registry: run epistemic/extract_registry.py on the new phext;
   record new totals (entries, True/Unknown/False/Fiction).
4. Lean re-proof on the ranch (aletheia-core via the fleet-ssh
   wrapper ~/workspace/bickford-llama-ranch/deploy/fleet-ssh.sh):
   adapt run_p023_remote.sh → run_p024_remote.sh (fresh copy of
   the epistemic tree, splice_registry.py, lake build, Axioms
   check, standing build in ~/mvo-epistemic). Report all exit
   codes from the log; do not claim proof success without them.
5. Phextura shadow: convert.py against the pre-ingestion state,
   replay_p024.py applying the delta natively, validate.py must
   print GREEN/clean.
6. Score script score_p024.py (adapt score_p023.py): headline
   filing (16 new, 0 rev, axis 0, links as filed, Q 3/0) and the
   sensitivity filing — the coarser permitted filing: 12 new
   (counterexample pair as one concept −1; Poisson model folded
   into the sharpness −1; fixed-distribution folded into the
   sharpness −1; envelope folded into the deflated level −1),
   links internal 11 / cross as filed. Nulls N1/N2/N3 by the same
   script over the 15 previously scored papers (008–021, 023);
   N3 = same-cluster mean over cluster O papers (010, 012, 013,
   018) — confirm their cluster assignment from the log/cluster
   map in the script's PAIRED table. Output score_p024_output.json.
   Rolling-10 |NI error| after P024 from the script.
7. Detection list figures updated from the script output; sample
   tally: scored papers 4 (020, 021, 023, 024) of 12 slots (022
   unscored); NI interval coverage and count interval coverage
   tallies updated.
8. AFTER record appended to predictions.jsonl (house AFTER form,
   incl. sensitivity line, nulls, where the estimate was wrong
   and why: the skim priced one fold and the reading opened
   eight — the instruments and regimes stood apart under the
   filing rules), then git-commit in ~/workspace/thirst-quest
   ("Thirst AFTER score: Paper 024 ...").
9. Mastery journal: append ONE entry to
   ~/workspace/phext/mastery-source.json (the PROCESS: choosing,
   skim foresight, what the reading changed, what integration
   did to the model, where the prediction failed and why);
   rebuild via build_mastery_phext.py + --check; publish
   mastery.phext to wbic16/agi@exo via the custom.github
   connector's push_tree.py (find it under
   ~/workspace/custom-connectors/custom.github/), parented on
   the branch's fresh remote HEAD, force disabled; verify the
   remote bytes by sha256 against the local file.
10. Do NOT touch the goal timeline or any chat — the coordinator
    does step 7 and the MOAT report from your numbers.

Return: the filed counts, both score lines (headline +
sensitivity) with all protocol metrics, the nulls' scores,
rolling-10, interval tallies, registry totals before/after,
Lean exit codes, phextura validation result, Singular residual,
restructure outcome, mastery publish sha256 + remote verification,
both git commits (seal was fbbc617; yours), and every failure or
gap plainly. If a step blocks (e.g. ranch unreachable), finish
everything else and report the block exactly.
