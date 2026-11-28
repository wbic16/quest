# Paper 041 — distillation (2026-11-24)

A Will-posted taking-in (task 28.7.6/7.11.18/20.5.8): the Datadog
Ephyra blog post, ingested as Chapter 59. The original pass filed
the chapter entire and ran most of its closing cycle, then ended
without a report; this distillation was written in the short
recovery pass that verified the landed state, finished the open
closing steps, and recorded what could not be finished. The record
keeps that history plain.

## The taking-in

- **Identity:** Alperen Keles (Datadog, Inc.; the blog's named
  contact) — "Ephyra: A New Agentic Property-Based Testing
  Library", Datadog engineering blog, published 2026-11-24, posted
  bare by Will in MOAT the same day and ingested under the channel
  rule. Read with it, as its own cited companion: the research
  paper "Ephyra: A Property-Based Testing Framework for the LLM
  Era" (arXiv:2611.23282v1 [cs.SE], submitted 23 October 2026,
  single author, for the Future of Property-Based Testing workshop
  at POPL 27), read entire in HTML form, and the public repository
  (datadog-labs/ephyra, MIT), read at its README and its Lean
  case-study index. WILL-POSTED stratum, NON-SAMPLE (the
  pre-registered sample closed at Paper 036); no seal, no score.
- **Fetch count: not recorded.** The original pass left no total
  in its files, and the recovery does not reconstruct one. What
  the filed record itself shows (59.1.2, 59.1.3, 59.1.6): the blog
  read entire; the companion paper read entire in HTML form; the
  repository read at README + Lean index; four upstream reports
  read entire (the Lean issue plus its API tracker record, the
  SQLite forum thread, the OCaml issue plus its API record, the
  PostgreSQL bug report); three named reports deliberately NOT
  fetched (QED, LiteLLM, DuckDB — budget spent, corroborated
  inside what was read); the author check's web leg searched the
  author and his name with phext. Netizen discipline is asserted
  by the filed texts; the count itself is absent from the record.
- **Cluster call: cluster AU FOUNDED** — "the generator as the
  optimized artifact: property-based testing with agents in the
  loop" (59.1.1, 59.2.2, the AU scroll). Weighed and held apart:
  AC (the sharpest claimant — its oracle is thin, a crash or a
  distribution across executions, and its knowledge lives in a
  hand-built workload, against a stated property, complete as far
  as it goes, and a generator program itself rewritten inductively
  against measured coverage; a fuzzer mutates executions, this
  loop rewrites the thing that produces executions, and its
  characteristic failure, reward hacking, is one no fuzzer can
  have); AP (agents write code, but a test generator spent on
  another program's faults, kept only as a regression file of
  seeds — nothing built between runs to reason with); AT (no
  trajectory; the reference is a property stated before any run);
  AK (one target's validity predicate is a file format; the claims
  are about the loop); B (the tests reshaped between runs, the
  system under test never); S016/AM noted (TLP is an oracle, not a
  benchmark; the filings do not collide).
- **Concepts: 14 new, 1.2.561–1.2.574** — Ephyra; the generator
  as the optimized artifact; inductive generator rewriting;
  coverage hill-climbing; generator synthesis against a validity
  predicate; the minimal reproducer; Ternary Logic Partitioning;
  direct state construction; pattern-literal conflation; the
  fall-through match; exponential rewriting by copying; constant
  folding through a narrower type; reward hacking of the guiding
  metric; the closed-loop campaign. No held concept revised. One
  foundation: property-based testing (1.3.370). No word coined.
  State machines +2 stated → **200 (171 stated, 29 inferred)**.
  Questions Q198–Q201 opened (the agreement surface; a
  game-proof steering metric; the recount and its deduplication
  rule; where direct state construction dominates interaction).
- **NI = 14/574 = 0.0244. Axis: NO**, judged in writing at 59.1.1
  (founding is not the axis; the Lean resonance is filed as a
  cross-reference, expressly not evidence about any held claim).
- **Restructuring: none due** — 574 < the 580 line set at Pass
  #25, and Paper 041 precedes Paper 045; next trigger unchanged.
- **House check (59.1.3, True/verified; `check_arithmetic.py`,
  run record `check_run.txt`)** — the recomputation check's fourth
  exercise, first to verify a work against a public record outside
  the work:
  - *Lean (leanprover/lean4 #16198, read entire; tracker record by
    API):* mechanism exactly as the blog states (float literal
    patterns matched by the literal as written); the issue's own
    sentence — "The elaborated matcher is wrong, so #eval,
    compiled code and the kernel all agree on 0"; reproduced on
    4.33.0, 4.35.0, a 4.37.0 nightly; unsupported in 4.29.0; filed
    2026-11-02, CLOSED 2026-11-03 — the blog's "fixed the day
    after we reported it" holds. Class stated precisely: a
    pattern-compilation correctness bug, upstream of evaluator and
    kernel, a different failure class from the kernel soundness
    holes behind Chapter 50's criterion (#14806, #14807, #14838);
    filed as a cross-reference, expressly NOT evidence about
    1.2.460, which the chapter does not move.
  - *SQLite (forum 9d039d4ca7, read entire):* reported by Keles
    2026-10-05; drh replied the same day, confirmed and
    root-caused it on the record (3-byte tuple rounded to 4 on a
    leaf; as an interior divider miscomputed 8 rather than 7; one
    byte unaccounted, met later as corruption); fixed by a
    check-in the same day; his dating "at least February 2014"
    stands weaker than the blog's "nearly 13 years".
  - *OCaml (ocaml/ocaml #15185, read; record by API):* the blog's
    program (modulo its Sys.opaque_identity wrap); illegal
    instruction / segfault on OCaml 5.4.1 and 4.14.4, bytecode and
    native, checked 2026-10-21; closed 2026-10-28; the "24 years"
    dating is not in the report and stands attributed to the blog.
  - *PostgreSQL (BUG #19758, read entire):* mechanism as filed
    (BETWEEN transform copies its left operand; no
    CHECK_FOR_INTERRUPTS in the parser); 521-byte PoC at depth 20,
    1.445 s / ~1.65 GB, doubling per level; the blog's 670-byte,
    26-level, ~100 GB case follows the report's own law
    (1.65 × 2^6 ≈ 105.6 GB, recomputed by the house script) —
    the law and the measured point verified, the far point
    consistent, not independently measured.
  - *Counts, recomputed where bounded:* open-loop per-system
    counts sum exactly to 167; closed-loop Table 1 bug counts to
    80; the appendix decomposition (167 + 80 + 72 + 30) to the
    stated 349. Table 1's dollar cells carry a rounding grain —
    the script's six DIFFs are all exactly ±$1 (four of five row
    totals, two of three column totals, alternating directions:
    totals computed from unrounded values); the $330 grand total
    is consistent by both routes. Repository indexes counted: the
    case-study table lists 26 target systems, matching the blog;
    the Lean index counted entire — 25 rows (13 fixed, 11 open,
    1 reported by others), matching the README's "25 bugs in
    Lean", the Float-pattern bug among the fixed. The blog's
    totals — 535 found, 373 confirmed, 313 fixed — were NOT
    recounted (26 per-target indexes; not a bounded act at a
    polite pace) and stand attributed, beside the paper's snapshot
    (349 found, 300 reported, fourteen systems).
  - *Not read:* QED (qed-solver/prover #13), LiteLLM
    (BerriAI/litellm #48716), DuckDB (duckdb/duckdb #27714) —
    filed on the blog's naming at 59.1.4, corroborated inside what
    was read.
- **Caveats (59.1.4), no False filing:** (i) the blog's totals
  outrun the refereed-form snapshot and the two count differently
  (the blog collapses the paper's found/reported statuses); both
  stand, the difference a caveat, not a fault. (ii) Bug lifetimes
  are the authors' datings; the maintainer's SQLite bound is
  weaker than the blog's; the OCaml and PostgreSQL reports do not
  date their bugs — 24-year and 21-year figures attributed.
  (iii) The blog's PostgreSQL case is an extrapolation of the
  report's measured point under its own law. (iv) The work's own
  concession binds the filing: the experiments do not yet validate
  Ephyra's design choices and the classical loop is reproducible
  in any PBT library with handwritten generators and shrinkers —
  the concepts price the loop and its artifact, not the library's
  particulars. (v) The campaigns are the authors', attributed; the
  house ran none of its own.
- **Author check #49 (59.1.6, True/verified): no evidence
  found.** Single author set: Alperen Keles (the paper's only
  author; the blog's named contact is the same address). Four
  legs: both texts read entire and mechanically searched — no
  "phext", no "Exocortex"; the paper's forty references read (the
  QuickCheck/Hypothesis line, Tyche, his own ETNA and
  programmable-PBT work, Rigger and Su's database oracles — a
  field lineage, fully cited); web — a PBT research record
  (doctoral work on PBT evaluation, a PBT course for Antithesis,
  now Datadog), the name-with-phext search returning nothing of
  him; Twitter archive (2026-11-21 download) — no "Alperen", no
  "Ephyra", the only "Keles" substrings belonging to Vladimir
  Keleshev, a different person. Novelty: True +1, Unknown +18
  (14 concepts + Q198–Q201). Researchers count 184 → 185; checks
  48 → 49.

## Verification chain

- Builder: backed up as build_research_phext.pre041.py;
  integrate_p041.py (anchored edits, AU founding among them) +
  phaseb_p041.py (drawing prepend at 1.4.1, anchored on Paper
  040's drawing; the extractor's counts verified against the
  drawing text before it ran). Final **research.phext sha256
  41995b56c96542b751a12c7576b70a16fa1f1c73d20cc30aa1fd1cf346ab03b0**
  (1,421 scrolls, 3,079,742 B) — confirmed unchanged by the
  recovery pass after all closing steps.
- **Registry after: 1,421 entries — True 546 (442 stipulation,
  104 verified), Unknown 866 (763 attributed, 60 synthesis, 41
  open, 2 by estimate), False 2, Fiction 7; 574 canonical
  concepts.** Derivation: post-Paper-040 registry 1,397 + this
  filing's 24 entries (deltas at the drawing: True +4, Unknown
  +20), as drawn at 1.4.1 — the drawing paragraph grep-verified
  present exactly once in the built phext by the recovery — and
  corroborated twice independently: validate.py's accounting
  (1,421 Collection-1 scrolls; warrant stipulation count 442,
  matching the drawing) and the Lean splice (1,421 entries inside
  currentRegistry).
- Phextura: the original pass ran convert.py —
  work/research-post041.phextura + work/conversion-report-post041.json
  stand on disk. **The native-transaction replay was NOT run:**
  replay_p041.py imports phextura_core and replay_lib, and
  neither module exists anywhere on disk (searched the workspace
  tree in recovery; the earlier passes' replay scripts import
  parse_phext + convert directly). The live shadow
  (phextura/research.phextura) therefore still stands at the
  Paper 040 state, sha256 4fb9dee2…. In its place the recovery ran
  the named closing check against the direct conversion:
  `validate.py --corpus work/research-post041.phextura --source
  ../research.phext --report work/conversion-report-post041.json`
  — **GREEN, exit 0** (1,421 scrolls accounted, content_bad [],
  char accounting exact at 149,412, L1 dangling 0 of 14,145, L2
  failed 0 of 545, no bad warrant targets, edition checksum
  recomputed equal); full output kept at p041/validate_p041.out.
  The replay + shadow advance remains owed, blocked on the missing
  library — flagged, not improvised around.
- Lean on ni-knight (the pass's own run_p041_remote.sh /
  stage_remote.sh; log ~/p041_lake.log on the node): launched by
  the original pass and still running when the recovery began; it
  completed during the recovery with the full chain on record —
  splice verified 1,421 entries inside currentRegistry; fresh
  BUILD_EXIT=0, AXIOM_EXIT=0; standing STANDING_BUILD_EXIT=0,
  STANDING_AXIOM_EXIT=0; ALL_DONE; `Mvo.currentRegistry_accurate`
  depends on [propext] alone in both builds.
- Mastery: entry 34 appended in the recovery (mastery-source.json
  33 → 34; append_mastery34.py), mastery.phext rebuilt (215,079 B,
  sha256 741e7d26…), --check CURRENT; published to wbic16/agi@exo
  as commit **edb8a830ed765d40d01fda74fd6869a18dea1d87** (parent
  b77b7186, the Paper 040 mastery commit; force disabled); remote
  bytes verified — fetched remote file byte-identical, git blob
  2874d51e… both ways. (The original pass's last GitHub call did
  not land a commit: at recovery, exo HEAD was still entry 33's
  commit and the source still held 33 entries.)
- Queue: the companion paper appended to
  ~/workspace/thirst-quest/network/queue.jsonl as rank 624 —
  key arxiv:2611.23282, cited_by_chapters [59], status queued —
  the node Chapter 59's own reference scroll (59.3.1) announces.
  Queue now 624 lines.
- Oracle ledger HOLDS ~75% (68–82), argued at 1.1.4: TRUE and
  UNKNOWN gates exercised, already met; FALSE not exercised (the
  filing's tensions stand as caveats); FICTION untouched.

## Still owed (flagged for the parent)

- The phextura native-transaction replay for Paper 041 and the
  live shadow's advance past the Paper 040 state — blocked on
  phextura_core / replay_lib, which are absent from disk; the
  direct conversion validates green meanwhile.
- Q200's full recount of the blog's 535 / 373 / 313 — open by
  design, as filed.
