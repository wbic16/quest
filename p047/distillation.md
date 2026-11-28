# Paper 047 — distillation (2026-11-24)

Jonathan Williams & Esin Tureci (Princeton University),
"Prioritize the Process, Not Just the Outcome: Rewarding
Latent Thought Trajectories Improves Reasoning in Looped
Language Models", arXiv:2602.10520v1 [cs.LG] (11 Feb 2026;
v2 12 Feb 2026; v3 28 May 2026; ICML 2026, PMLR 306).
Chapter 65. Network leg 9, queue rank 12 — identified by
title + authors (the queue record carried no arXiv ID), no
rank skipped. Fetch/search count for the leg: 4 network
operations — 1 identification search + 1 paper fetch + 2
author-check searches, single-threaded at netizen pace.

## The taking-in

- Cluster AT EXTENDED, its eighth paper (65.1.1, 65.2.2).
  The paper's iterated object is the recurrent trajectory
  (1.2.524), this time at training time and whole: RLTT
  takes the one binary outcome reward a rollout earns and
  distributes it across every loop of the latent thought
  distribution trajectory, repairing the terminal-only
  credit it diagnoses as the reason outcome-reward RL had
  failed on looped models. The cluster's second
  training-time member (after Paper 043) and its first
  reinforcement-learning one.
- The J crossing condition (62.2.2, weighed at 63.2.2 and
  64.2.2) weighed a fourth time at 65.2.2 and NOT crossed:
  the outcome reward is read off the emitted answer against
  the answer key — it inspects the output text, never a
  latent state, and returns one bit per rollout, not a
  verdict on any loop; the trajectory-level machinery
  consults nothing beyond the trajectory (fixed weightings
  or the model's own exit head; advantages normalized
  within the rollout's own group). The paper's own contrast
  is LSRL, which decodes intermediate states for an
  external model to grade — a consulted reference, and the
  thing RLTT is built to not need. The holding is
  falsifiable in the condition's own terms (per-loop credit
  set by a scorer reading the loops crosses); Q222 keeps
  the seam open. AV, AU, AP, AC also weighed and held apart.
- The byline correction: the queue record named three
  authors; the v1 byline carries two — Williams and
  Tureci — with Olga Russakovsky thanked in v1's
  acknowledgments and standing as third author of the ICML
  2026 proceedings version. The filing follows the held
  text: novelty credited to the v1 byline, her position
  recorded precisely at 65.1.4 (vi) and 65.1.6.
- 12 new concepts 1.2.635–1.2.646; no held concept revised.
  No foundation laid; no word coined. Machines +2 stated →
  212 (183 stated, 29 inferred). Q222–Q225. NI 12/646 =
  0.0186. Axis NO in writing (an eighth paper inside the
  founding cluster is distance covered in known ground).
- Restructuring Pass #29 FIRED at this filing: 646
  concepts cross the 640-concept line set at Pass #28 (the
  paper trigger, Paper 054, not reached). Five merge
  candidates weighed, all held apart (mechanism/framework;
  scheme/halting-signal instance; token axis/loop axis;
  entropy finding/length finding; disease/repair). Logged
  at 1.1.5. Next trigger: Paper 057 or 660 canonical
  concepts.
- House check (65.1.3, True/verified): 80 scripted checks,
  76 exact, 4 FAILs — all caveat-class at 65.1.4, no False:
  (1) Appendix A.6's prose MATH-500 two-loop delta +14.4
  against its own Table 9's 15.0 (the paragraph's one- and
  four-loop deltas exact; the filing does not choose);
  (2) Table 1's RLTT row: 21.1 min/step × 140 steps =
  49.23 hrs against the printed total 49.05 (implied mean
  21.02 prints 21.0; GRPO's row reconciles; the row's
  conclusion holds under both readings); (3) the "10.0%
  reduction" headline matches neither its totals (9.87%)
  nor its means (9.44%); (4) Appendix A.3's claim that
  loop-weighting variation is small relative to the
  RLTT–GRPO gap fails on MBPP (spread 5.5 > gap 3.3;
  holds on the other seven) — the exception recorded
  rather than the False, the claim being a summary of a
  table printed in full and exact. Verified exact: all 16
  of Table 2's row averages; every printed gain (abstract
  +14.4/+16.6/+10.0, §5.2 +34.3, intro +18.8/+6.6, §5.3
  +0.7/+3.5/+18.7/+3.3, GPQA 1.95×); Table 3's 2048 column
  = Table 2's MATH-500 column; Table 5's exit row = Table
  2's RLTT row (8/8); Table 9's four-loop column = Table 2
  (12/12) with 12 of 13 prose deltas exact; Table 10's
  GSNR directions; Table 1's GRPO row and 0.90 relative
  cost; Table 6's steps/rollouts; Appendix A.9's exhibited
  computations (6564, 216, 5/256, 251, shoelace 8).
- Author check #55 (65.1.6, True/verified): NO EVIDENCE
  FOUND. Paper read entire and scanned (no phext term);
  references read with it; built tracker scanned for all
  three queue names (Williams and Tureci absent — both new
  to the book; the surname's four occurrences are Harold
  Williams and Lauren Williams, different people, recorded
  apart; Russakovsky absent); Twitter archive searched
  entire — no hit for any name, the lead author's handle,
  or the work; 2 web searches, no tie. Novelty per author:
  True +1, Unknown +16 each. Researchers 219 → 221.

## State after

- Registry: 1,549 entries — True 561 (445 stipulation, 116
  verified), Unknown 979 (876 attributed, 60 synthesis, 41
  open, 2 estimate), False 2, Fiction 7. Concepts 646;
  foundations 372; defined words 114; machines 212 (183
  stated, 29 inferred); researchers 221; author checks 55;
  questions open at Q225. Oracle ledger ~75% (68–82),
  bookkeeping only.
- research.phext sha256
  05c06bd2c9a17de82e1fcd89004f7c9c65ee9f3fe1add922342d4036d6b7c9bd
  (1,549 scrolls, 3,383,318 bytes). Before-state snapshot:
  p047/before.phext, sha256 53911d86… (Paper 046 state,
  verified before copying). The drawing paragraph, the
  Chapter 65 heading and the Pass #29 log entry were each
  grep-verified in the built phext, exactly once each.
- TLUF solver (ni-knight): check ACCURATE / assumptions:
  none; preserve ACCURATE / assumptions: none — 21
  additions, 0 transitions, 1,528 unchanged. Run record:
  tluf_run.txt. The regen_section4.py step was in the chain
  from the start (Paper 045's lesson); the registry
  extracted from the final build is entry-identical to
  Phase A's.
- Phextura: base sync clean (0/0/0); transaction 21
  inserts / 14 replaces / 0 removes; compared_diff []; NI
  from the transaction log = canonical 0.0186; 14 keys
  minted, 1 bibliography insert; validate.py GREEN entire
  when run against this pass's own conversion report
  (content_bad [], char accounting exact at 165,000, L1
  15,554 refs 0 dangling, L2 658 refs 0 failed, checksum
  recomputed equal). One instrument note: a first validate
  run against the validator's default (stale) report file
  showed char_accounting_ok False on the mismatched
  expectation alone — the corpus was never at fault; the
  pass's own report is the correct input. Shadow advanced
  to sha256 7993c99b….
- Mastery entry 40: commit
  d8668adc05ac58e2768575dadcc9d0aeb4ce3d8c on wbic16/agi@exo
  (parent 5c7a2a13), remote bytes sha256-identical
  (ba904e0d…). Queue rank 12 marked filed, arXiv ID filled
  (624 lines preserved).
- Singular audit: residual 0 after admitting the pass's
  tokens (48 to singular-names.txt).
- Process note, owned: the first integration script was
  written from the checkpoint summary's shape of the
  builder (coordinate-keyed scroll tuples) rather than
  from integrate_p046.py itself, and failed on its
  foundations-marker assertion before writing anything —
  the builder never carried a partial state (verified:
  research.phext still at the Paper 046 sha, no v61 text
  present). The script was rewritten mirroring
  integrate_p046.py line for line and ran clean. The
  P044 lesson in a second form: take the house's shape
  from the house's artifacts, not from a summary of them.
  Also recorded in mastery entry 40.

## Still owed (flagged for the parent)

- 1.2.460's post-exile verification route remains unruled
  by Will (carried from earlier passes; not this pass's to
  decide).
- v2 (12 Feb 2026), v3 (28 May 2026 — experiments revised,
  a second scale, different headline gains) and the ICML
  proceedings text were not read; the filing is of v1 per
  the walk's precedent, owned at 65.1.4 (vii).
