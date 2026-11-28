# Paper 048 — distillation (2026-11-24, EE 579)

Jonas Geiping, Sean McLeish, Neel Jain, John Kirchenbauer,
Siddharth Singh, Brian R. Bartoldson, Bhavya Kailkhura,
Abhinav Bhatele & Tom Goldstein (ELLIS Institute Tübingen /
University of Maryland / Lawrence Livermore National
Laboratory), "Scaling up Test-Time Compute with Latent
Reasoning: A Recurrent Depth Approach", arXiv:2502.05171v1
[cs.LG] (7 Feb 2025; v2 17 Feb 2025; NeurIPS 2025
proceedings). Chapter 66. Network leg 10, queue rank 13 —
the queue record carried the arXiv identifier alone, the
listing named the work, no rank skipped. Fetch/search
count for the leg: 4 network operations — 1 paper fetch +
1 listing fetch (version history) + 2 author-check
searches, single-threaded at netizen pace.

## The taking-in

- Cluster AT EXTENDED, its ninth paper (66.1.1, 66.2.2).
  The extension is of a new kind for the cluster: every
  earlier member performs an act on a trajectory that
  already exists; this one pretrains the trajectory into
  existence at scale — Huginn, 3.5B stored parameters,
  795B tokens — the substrate the other eight presuppose
  (Chapter 56 reads its family's distributions, Chapter
  62 takes Huginn itself as base model, Chapter 60's
  questions already spend its 50B comparison). Filed last
  of the nine in the walk's order, first in the field's;
  the lateness is the map's, recorded at 66.1.1.
- The J crossing condition (62.2.2, weighed at 63.2.2,
  64.2.2 and 65.2.2) weighed a fifth time and NOT crossed
  (66.2.2): the convergence exit reads only the
  trajectory's own successive distributions and returns
  stop-or-continue — a halting signal, not a verdict, its
  threshold a constant; the self-speculative verifier is
  the same trajectory at greater length. Q226 keeps the
  halting seam open (done vs stalled). AV held apart on
  the paper's own Remark 3.1 (noise injection ablated and
  unhelpful; a step-conditioned core breaks path
  independence); AU, AP, AC held apart in their turns.
- 12 new concepts 1.2.647–1.2.658; no held concept
  revised; no foundation laid (the fixed point, 1.3.118,
  and equilibrium, 1.3.29, already stand); no word coined
  (the register's coda, 1.3.367, and its partner prelude
  are this architecture's own names, filed at Paper 038
  from the literature this paper heads). Axis judged NO
  in writing (66.1.1): the presupposed substrate of a
  standing cluster deepens the founding ground; priority
  in the field is not priority in the map.
- Restructuring: NO pass falls due at this filing — 658
  concepts stands short of the 660-concept line set at
  Pass #29, and the paper trigger (Paper 057) is not
  reached. The next pass falls due at Paper 057 or 660
  concepts, whichever arrives first. (The branch the
  brief asked to be stated.)
- House check (66.1.3, True/verified): 49 scripted
  checks, 46 exact — the architecture's identities
  (2 + 4·32 + 2 = 132, printed in §3.2 and §4.1; the 8
  real layers read from the source's own markup, the
  stripped text's "88" being this pass's extraction
  artifact; 55 × 96 = 5280; the split summing to 3.5B;
  the materialized identity 0.5 + 1.5 + 1.5·32 = 50.0B,
  the abstract's equivalence to the digit); the run's
  arithmetic (87.0% AFU single-node, 41.6–51.2% at scale
  against the measured 125 peak; 4096 devices; the
  16,777,216-token step; ~47,400 implied steps against
  47,000 printed; segment hours inside capacity; the
  depth law's median factor 0.8825); the tables (Table
  5's Δ column exact 10/10 and its 32-iteration figure
  identical to Table 1's; Table 4's final pair identical
  to Table 2's; "5 times" at 4.96; §5.2's comparisons;
  the EMA direction in both extractions; Table 6's
  roundings exact; Table 1 rising in 23 of 24 steps).
  Three tensions, caveats at 66.1.4, no False: (i) the
  learning rate printed three ways — §4.1's 5×10⁻⁴
  against §4.3's 4×10⁻⁴ (failed run) and 4×10⁻⁵ (main
  run), pairwise distinct; (ii) Appendix A.2's fleet
  totals "262/212 exaFLOP" — the numbers are exactly the
  PFLOP/s values, the unit word 10³ too large; (iii)
  §6.1's prose "standard: 5.63" matching no baseline row
  of its own Table 6 (5.662 / 5.693) but matching the
  stride-8 cache row 5.631. One observation, not a
  caveat: SciQ dips 93.60 → 93.50 at the last step of
  Table 1's progression, a tenth of a point the paper
  nowhere claims against.
- Author check #56 (66.1.6, True/verified): NO EVIDENCE
  FOUND. Paper read entire and scanned; references read
  with it; the built tracker scanned for all nine
  surnames — seven absent entirely; Geiping present ten
  times, never as an ingested author (1.2.523; the
  author checks of Chapters 56, 58, 60; Chapter 60's
  questions; four times in Chapter 62; Chapter 65's
  imports) — his standing drawn at this, his first
  taking-in; Jain's five occurrences all Saksham Jain
  (Paper 017), a different person from Neel Jain,
  recorded apart. Twitter archive searched entire (all
  nine names, Huginn, the work): no hit. Two web
  searches: no tie. All nine authors new as ingested
  authors, each True +1 / Unknown +16; researchers
  221 → 230.

## State after

- Registry: 1,570 entries — True 563 (445 stipulation,
  118 verified), Unknown 998 (895 attributed, 60
  synthesis, 41 open, 2 estimate), False 2, Fiction 7.
  Concepts 658; foundations 372; defined words 114;
  machines 214 (185 stated, 29 inferred); researchers
  230; author checks 56; questions open at Q229. Oracle
  ledger ~75% (68–82), bookkeeping only.
- research.phext sha256
  676c880a3b335ca372959db9eec547eb2334a86da73fa69cc0177b3536e4eb26
  (1,570 scrolls, 3,429,430 bytes). Before-state snapshot:
  p048/before.phext, sha256 05c06bd2… (Paper 047 state,
  verified before copying). The drawing paragraph and
  the Chapter 66 heading were each grep-verified in the
  built phext, exactly once each.
- TLUF solver (ni-knight): check ACCURATE / assumptions:
  none; preserve ACCURATE / assumptions: none — 21
  additions, 0 transitions, 1,549 unchanged. Run record:
  tluf_run.txt. The regen_section4.py step was in the
  chain from the start (Paper 045's lesson); the registry
  extracted from the final build is entry-identical to
  Phase A's.
- Phextura: base sync clean (0/0/0); transaction 21
  inserts / 14 replaces / 0 removes; compared_diff [];
  NI from the transaction log = canonical 0.0182; 14 keys
  minted, 1 bibliography insert; validate.py GREEN
  entire when run against this pass's own conversion
  report (content_bad [], char accounting exact at
  167,688, L1 15,796 refs 0 dangling, L2 677 refs 0
  failed, checksum recomputed equal). Shadow advanced to
  sha256 30c0157f….
- Mastery entry 41: commit
  893d15bc378d22513305d0934371ddcb345b96d9 on wbic16/agi@exo
  (parent d8668adc, Paper 047's commit), remote bytes
  sha256-identical (2bf8fa9e…). Queue rank 13 marked
  filed, title and authors filled (624 lines preserved).
- Singular audit: residual 0 after admitting the pass's
  tokens (39 to singular-names.txt).
- Process notes, owned: (1) the house-check script's
  first run failed its Table 1 progression check on a
  miscounted expectation written into the script (32
  steps asserted, the table holds 24); the script's own
  dip detail carried the truth, the expectation was
  corrected to 23 of 24 before anything was filed, and
  two companion "prose" checks whose phrases could not
  be found in the held text were reframed to what the
  text bears. (2) The first phextura replay run compared
  the previous pass's corpora — the filename substitution
  that generated replay_p048.py missed the unhyphenated
  postNNN names — and wrote only its own work files; the
  live shadow was never touched, and the corrected run's
  clean base sync is itself the evidence. Also recorded
  in mastery entry 41.

## Still owed (flagged for the parent)

- 1.2.460's post-exile verification route remains
  unruled by Will (carried from earlier passes; not this
  pass's to decide). The TLUF solver does not answer it.
- v2 (17 Feb 2025) was not read; the filing is of v1 per
  the walk's precedent, owned at 66.1.4. Nothing here
  rules on what v2 changes.
- The TLUF solver's publication (research-tracker repo's
  epistemic/, no remote configured) still awaits Will's
  word, carried from the solver pass.
