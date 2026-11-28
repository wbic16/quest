# Paper 043 — distillation (2026-11-24)

LOTUS: Fan, Svete & Lee, "Bridging the Gap Between Latent and
Explicit Reasoning with Looped Transformers", arXiv:2606.31779v1.
Network stratum, leg 5 of the reference walk (queue rank 8,
cited by Chapter 56). Filed as Chapter 61; cluster AT extended
a fourth time.

## The taking-in

- The paper: a looped padded Transformer whose K latent blocks
  (c tokens each) are pinned by position to gold CoT steps and
  refined R=6 iterations under an input-injected recurrence
  h^(t) = f(E + h^(t−1) | C_pre), the question's prefix cache
  computed once. LOTUS supervises the post-loop latents
  directly — cross-entropy through the base LM head against
  each position's gold step token (L_step, λ=0.05) — beside the
  answer loss (L_ans). The theory frame is parallel chain
  likelihood: the factorized likelihood whose dropped
  dependence is claimed to be carried by the shared latent
  computation; L_step = support coverage, L_ans = joint
  selection. LOTUS-aux routes the same supervision through an
  auxiliary autoregressive decoder reading block t at
  iteration t.
- The phenomenon: prior latent methods match explicit CoT at
  GPT-2 scale and fall behind beyond 1B, the gap widening
  (CODI+SIM-CoT: level at GPT-2, −9.2 at 3B; KaVa 1.9 → 5.8).
  LOTUS at 3B: GSM8K 70.0 vs CoT 71.5 (LOTUS+CODI 70.6), OOD
  average 63.9 > CoT 62.1, thought latency 133.0 vs 338.8 ms.
  Post-loop latents read back the gold chain (NLL 3.07, top-1
  70.9%, top-5 85.8%) and place graded mass on unseen valid
  chains (ordering G ≪ U ≪ Random in all four readouts).
- Cluster call: AT EXTENDED (4th). The trajectory TRAINED into
  alignment with an external symbolic chain — the cluster's
  first training-time member (prior: read, gated, manufactured,
  priced). AU held apart (fixed gold target, no generator
  rewritten against a property); AP held apart (nothing kept);
  cluster J pressure from the once-computed prefix cache
  recorded at 61.2.2 and held apart on P042's distinction
  (conditioning input, not consulted reference). No held
  concept revised — 1.2.523/1.2.524 used as held; 1.2.587
  contrasted, not revised.
- 12 concepts, 1.2.588–1.2.599: LOTUS; the latent–explicit gap
  at scale; the padded latent prefix; step-aligned parallel
  supervision; parallel chain likelihood; coverage and
  selection; the input-injected recurrence; LOTUS-aux; the
  supervision readout schedule; the gold-chain readout; mass
  on unseen valid chains; inference-time budget adaptation.
  The staged latent curriculum deliberately NOT a concept
  (inherited Coconut apparatus) but counted as a machine.
  NI = 12/599 = 0.0200. Axis: no. Foundations: none new
  (1.3.36, 1.3.92 already stand). No defined word.
- Machines +2 stated → 204 (175 stated, 29 inferred): the
  looped latent computation; the staged latent curriculum.
- Questions Q206–Q209: transfer beyond math / canonical step
  segmentation; pricing PCL's dropped dependence loop by loop;
  chains past K and the autoregressive tail; LOTUS-aux's
  small-scale failure — gradient path vs teacher forcing.
- Restructuring: does NOT fire — 599 concepts, one short of
  the 600 line. Next trigger unchanged: Paper 048 or 600
  concepts.

## Verification chain

- House check (check_arithmetic.py, run record check_run.txt):
  74 of 75 scripted checks pass — all 24 Table 1 OOD averages
  exact under the caption's rule; §4.2 deltas exact (9.2 gap,
  LOTUS 1.4/1.1/1.5, +CODI 0.9, KaVa 1.9/5.8); Table 2 phase
  sums and speedups exact; Table 4 ↔ Table 1 agreement; Tables
  7/8 Kc products exact, Table 8 deltas at rounding grain;
  Table 10 ordering in all four rows; Table 13 ↔ Table 1
  identical on shared rows; Table 14 figures as stated; App. D
  Kc = 78. The one FAIL: Table 3's printed 6.9× vs the ratio
  of its printed latencies 963.6/140.8 = 6.84 — caveat at
  61.1.4 (a per-example mean ratio would legitimately differ;
  the text doesn't say). Two further caveats from reading: the
  contributions bullet's "within 1 point" is exact only for
  LOTUS+CODI (LOTUS alone 1.5, as §4.2 states); §4.3.2 cites
  Table 6 for Table 5's training sweep. NO False filing.
  Filed True/verified at 61.1.3.
- Author check #51: full-text scan — phext/scroll/coordinate/
  Exocortex/Mirrorborn/CYOA/SBOR all zero; 88 references read
  with the paper. Web legs: no phext tie. Twitter archive leg
  NOT empty for Lee: Will's tweets of 2024-09-27 ("@Kangwook_Lee
  \o/") and 2025-04-25 ("@Kangwook_Lee When enough people learn
  about phext:)") — exposure documented, no uptake, citation or
  use anywhere. Fan and Svete absent from the archive. Verdict
  at 61.1.6: no evidence found, contact recorded precisely.
  All three authors new to the book; each True +1, Unknown +16.
  Researchers 204 → 207; checks 50 → 51.
- Registry: extractor totality OK; 1,464 entries — True 551
  (443 stipulation, 108 verified), Unknown 904 (801 attributed,
  60 synthesis, 41 open, 2 estimate), False 2, Fiction 7.
  Drawing paragraph and Chapter 61 heading each grep-verified
  exactly once in the built phext (P037 lesson). Singular
  audit residual 0 (48 new tokens admitted: names + coined).
- research.phext final sha256
  b102b3821deb3a610c411d138fce547f24254a90fb010e0d99d6f5f6000833db
  (1,464 scrolls, 3,184,909 bytes). An intermediate build
  (a0e739ac…) was superseded before closing — see the defect
  note below; the extractor's EXPECTED_SHA points at the final
  sha and the registry re-drawn from it is identical.
- TLUF solver (ni-knight, ~/tluf-solver-build/target/release):
  check on the final phext — ACCURATE, assumptions: none,
  exit 0. preserve before.phext (P042 state, sha decfcefd…,
  verified before copying) → final — ACCURATE, assumptions:
  none, exit 0; diff 21 additions, 0 transitions, 1,443
  unchanged. The registry-proof vacancy P042 recorded is
  CLOSED; the ledger entry at 1.1.4 records the step occupied.
- Phextura: direct conversion work/research-post043.phextura;
  replay_p043.py (parse_phext + convert only) — base sync
  CLEAN (0/0/0, the shadow was current); transaction 21
  inserts, 14 replaces, 0 removes; compared_diff [];
  concepts from log 599; NI from log = canonical 0.0200;
  14 keys minted, 1 bibliography insert. Shadow advanced to
  the replay output, sha256
  b32fb37cbd63286b696eb2b2262125b21fdd4d5169a1fccbf7f95c3682c55943.
  validate.py --corpus work/research-post043.phextura --report
  work/conversion-report-post043.json → GREEN, exit 0
  (content_bad [], l1_dangling [], checksum ok).
- DEFECT FOUND AND REPAIRED IN-PASS: the first validation
  failed on 61.1.1 alone — "contraction mismatch" + one
  dangling L1 reference, both from the string
  "24.8.8/10.7.13/8.7.8" (the TLUF task's coordinate) written
  into 61.1.1's registry-proof paragraph; the converter parses
  coordinate-shaped strings as references. The sentence was
  rewritten without the coordinate (it belongs to
  tasks.phext), the builder rebuilt, extractor re-pointed and
  re-run (registry identical), conversion + replay + validate
  re-run from the restored P042 shadow. Lesson: tracker prose
  must not carry bare 9D coordinates of other registers.
- Mastery entry 36 appended; mastery.phext rebuilt
  (sha 10d3d47a…, --check CURRENT) and published to
  wbic16/agi@exo, commit 27125d0a1086a2041bc5d52ee20f6dbe9b28bb88
  (parent 5c225685, the entry-35 commit; force disabled);
  remote bytes fetched back and verified sha256-identical.
- Queue: rank 8 marked filed (Paper 043, Chapter 61,
  2026-11-24); queue.jsonl still 624 lines.
- Oracle ledger HOLDS ~75% (68–82): TRUE exercised/met,
  UNKNOWN met, FALSE not exercised, FICTION untouched.
- Fetch count: 1 paper fetch (arXiv HTML) + 2 web searches.
  An arXiv v2 exists (13 Jul 2026); v1 filed per house
  precedent, noted at 61.1.4(v).

## Still owed (flagged for the parent)

- The walk continues at the queue's next fetchable head:
  rank 9 (Du/Dong/Ning, "Latent thinking optimization") and
  rank 10 (Kang et al., "Ladir") both carry no arXiv ID on
  their queue records — they may prove deferred-no-source when
  reached.
- Q200's recount (P041's SQLite/PostgreSQL counts) still
  stands open from the Ephyra filing; untouched by this pass.
- 1.2.460's tightened criterion still names Lean-ecosystem
  checkers under the exile; the replacement route remains
  Will's call (flagged at P042, unchanged here — the TLUF
  solver decides registry accuracy, not proof terms).
