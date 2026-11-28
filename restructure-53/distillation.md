# Restructuring Pass #53 — distillation

Run EE 816–817, 2026-11-25. Standalone pass — no taking-in.
Trigger: the concept-count arm set by Pass #52 (Paper 130 or
1,120 canonical concepts); Paper 103's filing brought the
ledger to 1,131, crossing 1,120 at that filing's first
concept (1.2.1120).

Verdict: five merges weighed on the record, all held apart;
no splits; nothing retired; the registry's standing is
unchanged (2,548 entries before and after). Two area
repairs this pass: Paper 103 stood entered twice in the
path (repaired — the detailed entry renumbered to 33, the
duplicate summary removed, no claim lost), and the
reference area's frontier narrative stopped at Paper 102
(repaired — Paper 103's frontier paragraph supplied from
121.3.1). Pass #52's two tally observations re-examined:
the machines' split has closed on the areas' drawing; the
researchers' divergence stands at two, its recount
attempted and not settling. Next trigger: Paper 130 or
1,140 canonical concepts (Pass #54).

## The prescription, read first-hand before the pass began

Three sources, agreeing: (1) the path scroll 1.5.5's NEXT
block in the built phext — "NEXT: Restructuring Pass #53
STANDS DUE — the 1,120-concept line was crossed at this
filing (1.2.1120), and the pass is not run by this filing;
the next paper is Paper 104; questions stand open at
Q471."; (2) Pass #52's record at the head of 1.1.5, closing
"Next restructuring pass due at Paper 130 or 1120 canonical
concepts" — the paper arm reads Paper 130 and the walk
stands at Paper 103 filed, so the concept arm fired;
(3) charter rule 8.

## Entry state, verified first-hand

- research.phext sha256
  b63a1628cb7f689cd7a5e92b831c53958f0e3d866b0cf9a72bca2ecee1848034
  — matches the brief; snapshot copied to
  restructure-53/before.phext, snapshot hash verified
  identical after copying.
- The unedited builder (live sha256
  ed8604844332b62c774b9ca5761e14a0e2a0048c7f4cd304e6a2eb759929940d;
  a pre-pass copy stands at restructure-53/builder.pre53.py)
  reproduced the entry hash byte-for-byte in scratch: 2,548
  scrolls, 6,046,683 bytes.
- Registry extraction run on the snapshot with Paper 103's
  extractor copy (p108/extract/extract_registry.py, copied
  fresh, its EXPECTED_SHA set to the entry hash): totality
  OK, scrolls == entries == 2,548; True 683 (455 stip /
  228 verified); Unknown 1,856 (1,677 attr / 93 open /
  84 syn / 2 est); False 2; Fiction 7 — every figure
  matches the brief's itemization exactly. (The live
  epistemic extractor, tried first, stopped at concept
  1107 — its source branches end at Paper 101; set aside
  unused, the same shape as Pass #52's first attempt. No
  filed number rested on it. moat-prep arith on ni-knight
  independently confirmed the entering counts and 1,131
  concepts, its input hash-verified on the node.)
- Census extracted from the snapshot's bytes into
  restructure-53/census_*.txt and read entire: the record
  head (1.1.5), the path (1.5.5), the areas (1.5.2, 1.5.3,
  1.5.4, 1.5.6), 1.2.884, Chapters 120's and 121's synthesis
  and delta scrolls (120.2.2, 121.2.2, 120.1.5, 121.1.5),
  the new concepts 1.2.1107–1.2.1131, 121.3.1, and the held
  band 1.2.525/612/615/663/800/801.

## Candidate selection

The candidate ground was the newest filings' twenty-five
concepts (1.2.1107–1.2.1119 from Paper 102; 1.2.1120–
1.2.1131 from Paper 103) against the held band, against
each other, and — the two filings against each other:
disjoint countries (the latent-diffusion country and the
communication-complexity country); no pair crosses, and
none was weighed. Five pairs were weighed (below).
Considered and not weighed, each with its ground:

- 1.2.1111 → 1.2.1108: the unified Markov-path view
  against latent prior transport — the frame against its
  fourth row; the view's claim is the classification of
  all four models by state space and semantic role, and a
  taxonomy is not its member.
- 1.2.1109 → 1.2.1110: the Text VAE against the
  block-causal latent prior — stage one against stage
  two; the VAE's product is expressly not the generative
  prior, and the prior's factorization (3.3) and the joint
  objective's reference-encoder KL (3.18) stand in 1110
  alone.
- 1.2.1112 → 1.2.1113: the ELBO decomposition against the
  total statistical burden — adjacent theory, different
  objects: one decomposes the bound the training
  optimizes (reconstruction / mutual information /
  prior-matching KL); the other prices a family against a
  rival at population level.
- 1.2.1116 → 1.2.1110: joint latent evolution against the
  prior — an empirical finding about how the prior's
  space should be trained (RQ2, five strategies at matched
  compute) is not the prior's construction.
- 1.2.1117 → 1.2.1114: the optimal-timeshift drift
  against the three governing curves — the drift is filed
  as evidence bearing on the structured-generation
  assumption behind the first curve; evidence for a
  premise is not the premise, and the drift touches
  neither the second nor the third curve.
- 1.2.1118 → 1.2.1119: clean condition repaint against
  latent compression — Section 5's two results, different
  mechanisms and different tables; only their shared
  moral (the first block's condition governs) links them,
  and a moral is not a merge ground.
- 1.2.1115: stands alone — no held scroll prices
  likelihood against generation for any model class; its
  nearest neighbour is 1113, but 1115 is a finding about
  two smoothnesses, not a criterion.
- 1.2.1120 → 1.2.1121: the conjecture against the model
  that states it — the chain stands in both, but 1121
  holds Yao's model and the partition number entire, and
  1120 holds the gap's history (the GPW lower bound, the
  field's best at the square-root line).
- 1.2.1121 → 1.2.1122: the model against its currency —
  1122 holds the Nisan–Wigderson reduction and the
  density↔complexity conversion with its constant 750;
  the reduction spends the model, it is not the model.
- 1.2.1123 → 1.2.1124: the barrier against its tightness
  witness — weighed on the stability side at (ii), where
  the mathematical content lives; 1123 additionally holds
  the two published theorems and the AM–GM pricing, which
  belong to no example.
- 1.2.1127 → 1.2.1126: the Section 2 machinery
  (distributional trace norm, Bregman regularity) against
  the stability condition — 1125's second clause spends
  1127, its fourth spends 1126; machinery against
  condition.
- 1.2.1128 → 1.2.1130: the Boolean cubic identity against
  the hollow quadratic slices — the identity converts
  Booleanity into quadratic structure and holds the Lemma
  3.4(3) mismatch (Q467); the slices hold what the
  structure then does in Sections 5–6.
- 1.2.1129 → 1.2.1127: bulk singular-vector
  regularization against the regularity notion —
  Proposition 4.3 removes r^{1−Ω(ε)} directions by
  instruments new to the book (the level-1 Efron–Stein
  bound, the thinned Bernoulli couplings); a hygiene
  theorem is not its yardstick.
- Pass #52's five pairs re-checked against Papers
  102–103: (1090→495), (1093→935), (1096→1047),
  (1101→492), (1105→483). Neither filing touches the
  representation-theory country or the Airy country;
  their weighings stand. Pass #51's and Pass #50's five:
  untouched likewise.

## The five weighings (all held apart)

The full evidence is on the record at 1.1.5; the
separating claims, one line each:

(i) 1.2.1108 (latent prior transport) → 1.2.615 (the
denoising trajectory) — the nearest pair. AV's two paths
share their machinery — a learned field in a latent space
learned for the purpose, noise at one end, a formed
latent at the other — and differ in the path's object:
615's path arrives at the sample itself (its intermediate
points decodable versions of the forming thought, its
steps the method's test-time compute), while 1108's
arrives at a prior the decoder then realizes, its
intermediates never decoded mid-path. The recovery
contrast (LLaDA's and Plaid's observation recovery)
stands in 1108 alone and cannot be stated in 615 without
contradiction. Chapter 120 weighed 615 for revision on
this ground and held it; the merge fails wider.

(ii) 1.2.1126 (one-sided KL stability) → 1.2.1124 (the
Rademacher stability example). The same inequality's
shape — an expectation under product-measure perturbation
priced by the sum of two KL divergences — in two
standings: 1124's is two-sided, a property of one
constructed family (rank r + 1, equal singular values
≍ r^{−1/2}), standing as the witness that degree-1
methods cap at the barrier; 1126's is one-sided, a
condition on any doubly-centred matrix, holding Lemma
2.3's consequences (the reflection principle, the
operator bound, the row-average bounds). The witness does
not satisfy the condition's terms — its matrix is not
doubly centred and its stability runs both ways.

(iii) 1.2.1113 (the total statistical burden) → 1.2.1114
(the three governing curves). Paper 102's two theory
scrolls share their terms — the burden's two costs are
the curves' second and third — and differ in kind: 1113
is a comparison criterion (R = E(M) + inf G_infer; the
latent model wins iff its burden is smaller, against AR
whose risk is approximation error alone), while 1114 is
an applicability boundary on the data, holding the
structured-generation assumption (3.34) — the paper's one
unmeasured premise, with Q463 hanging on it. A criterion
between two models is not a boundary on the data.

(iv) 1.2.1130 (hollow quadratic slices) → 1.2.1131 (the
degree-2 Gaussian tilt). The tilt's signal is the slices'
energy; the pair are the country's closing machinery.
1130 holds both halves of the contradiction — Proposition
5.3's extraction (energy ≥ r^{−O(ε)}) and Proposition
6.3's annihilation (≤ r^{−3400ε}) — and the extraction
half stands nowhere in 1131. 1131 holds the escape stated
as a device: the cosh tilt's signal and KL cost both
scale as λ², so λ cancels and T = r^{Ω(ε)} beats κ_+ —
arithmetic spendable wherever one-sided stability is the
obstacle, not only on these slices. The battleground is
not the weapon.

(v) 1.2.1125 (biased KL-stable sign matrices) → 1.2.1126
(one-sided KL stability). The object's fourth condition
is the condition itself at scale κ_+, but 1125 holds the
nonexistence theorem, the parameter regime (ε = 5×10^{−6},
R_0, the bias window), the three companion conditions,
and the Section 3.1 reduction that makes the impossibility
Theorem 1.1; 1126 holds the condition's consequences,
spent across Sections 2–6, not only inside Theorem 3.1's
tuple. A clause inside a definition is not the theorem
that spends it (the Pass #44 shape).

## Splits and retirements

Splits: none among the twenty-five new concepts (Paper
102's thirteen are its architecture and findings, each
distinct; Paper 103's twelve are its founding chain, each
a distinct statement; neither filing laid a foundation).
The declined split of 1.2.884 was re-weighed: its text is
unchanged since Paper 077 (verified in the census — the
scroll's last revision block is Paper 077's, Chapter 95)
and Papers 102–103 touch nothing in it — stands declined,
no new evidence. Retired: none.

## Areas audit

The three earlier repairs were audited and stand in the
live bytes: Paper 093's numbered head in the path (Pass
#50) stands between entries 22 and 24; Papers 097's and
098's entries (Pass #51) stand entire between entries 26
and 29; and the concept map's walk paragraphs stand in
the order leg 63 restored them. Pass #52's own path entry
stands; Paper 102's entry (32) stands present and
correct. Two defects were found, both in Paper 103's
filing, both repaired in place by this pass:

1. THE PATH — Paper 103 stood entered twice: a detailed
   entry numbered with the paper's own number (103) and a
   summary entry numbered 33. The detailed entry now
   stands as entry 33, its number corrected, and the
   duplicate summary is removed. No claim is lost: each
   claim of the summary (the twelve concepts, the
   reduction layer closing, the Sections 4–6 core filed
   unchecked, Q467–Q471) stands in the detailed entry,
   verified claim by claim before the removal.
2. THE REFERENCE AREA — 1.5.4's frontier narrative
   stopped at Paper 102's frontier, the pool at 995;
   Paper 103's frontier paragraph now stands there, drawn
   from Chapter 121's own record at 121.3.1: nineteen
   references, the refs leg yielding all nineteen
   outright, none filed, none in-queue, none
   pool-standing, the nineteen new at would-be ranks
   996–1014, the pool now at 1,014.

Areas otherwise current: 1.5.3's tally passage (the tally
at Paper 103) carries the registry at 2,548 with the full
split, 1,131 canonical concepts over 382 foundations, and
372 state machines; 1.5.2 carries the machines of
Chapters 120 and 121 by name; 1.5.4's standoff companions
run to 121.3.1 (120 of them); 1.5.6 carries 509 named
researchers, six companies, and Paper 103's check entry
standing in it. Neither new fact strains an area's
standing form: cluster BA's founding block stands at the
concept map (1.1.5) with its standoff map — no foundation
laid, the country's level-zero notions filing inside
1.2.1120–1.2.1122 — and Cogentic, the book's first
machine author, stands in 1.5.6 drawn with its novelty
vector (True 2, False 0, Unknown 19, Fiction 0) and
counted apart in THE COUNT, as the area's form
accommodates.

Pass #52's two observations, re-examined on the bytes:

1. THE MACHINES' SPLIT — moved, and closed. The tally now
   carries 372 held (335 stated, 37 inferred). Pass #52
   verified 331/37 at 368 held; Paper 102 added two stated
   machines (the block-wise generation workflow; the
   probability-estimation procedure) and Paper 103 two
   stated (the deterministic protocol tree; the
   variational equilibrium construction), each entered at
   1.5.2 as stated in its paper and read entire by this
   pass; no inferred machine was added by either filing.
   The split stands verified on the areas' own drawing by
   the filings' increments, and the observation is closed.
   One presentational note stands beside it, recorded and
   not repaired: at 1.5.2 the two newest entries stand
   transposed, Paper 103's before Paper 102's. Both
   entries are present and correct, no claim stands in
   either that the other lacks, and the area's order is
   presentational.
2. THE RESEARCHERS' SECONDARY COUNT — stands. 1.5.3
   carries "482 stand across the 103 papers"; 1.5.6's
   count carries "480 across the 103 papers and Fringe
   F001". Both figures moved in lockstep by the two
   filings (+11 named at Paper 102, +1 machine author at
   Paper 103), and the divergence of two is untouched.
   This pass attempted the falsifier's recount by the
   mechanical forms (per-author heads, block lists): the
   parse recovered only a fraction of the names — 1.5.6's
   entries stand in too many forms (block lists,
   per-author heads, joint heads, prose entries) for it
   to enumerate them — so the recount does not settle
   which figure is right. Recorded, not repaired: its
   falsifier remains a full hand recount of 1.5.6's
   entries.

## Integration

integrate_restructure53.py, mirroring Pass #52's script:
the builder's sha256 asserted at the script's head against
the entry hash (ed860484…) and all five anchors counted
exactly once on the original text before any replacement —
E1 the record at the head of 1.1.5 (anchor: the Pass #52
record's head), E2 the pass's path entry replacing the
standing NEXT block, R1 the path repair's renumbering,
R2 the duplicate summary's removal, R3 the frontier
paragraph's append at 1.5.4 (anchor: the close of Paper
102's frontier paragraph, unique in the builder).
Builder sha256 after integration:
f72ae0937d33ced5ec9413de9eefcfceab0c526fe8bd4ce57d8b16610ce1d245,
re-verified immediately before the build. Build: 2,548
scrolls, 6,061,163 bytes, sha256
1878dd9eab412a6d414655e639338dc94459adbafe6bdf2c89b3be86fda55967;
copied to restructure-53/after.phext, hash verified; the
live research.phext is that build (the builder writes
beside itself). Scroll diff before → after: exactly three
scrolls changed — 1.1.5 (+12,101 chars), 1.5.4 (+604
chars), 1.5.5 (+1,691 chars); none added, removed, or
renumbered. Paragraph rule: 21/21 markers PASS (three of
the first-run markers failed on their own wrap placement
and were re-verified on the built bytes in wrap-aware
form — the edits stand as written; the marker strings
were the slip).

## TLUF (the closing proof)

Run on ni-knight against the entering snapshot and the
restructured build, inputs hash-verified on the node
(b63a1628… / 1878dd9e…), binary
~/tluf-solver-build/target/release/tluf-solver:

- check (restructured): "counts: True 683 (stipulation
  455, verified 228); False 2 (refuted 2); Unknown 1856
  (attributed 1677, open 93, synthesis 84, estimate 2);
  Fiction 7 (construction 7); verdict: ACCURATE;
  assumptions: none" — exit 0.
- preserve (before → after): "diff: 0 additions, 0 legal
  transitions, 2548 unchanged; verdict: ACCURATE;
  assumptions: none" — exit 0.

## Phextura (dual maintenance)

- convert.py run on the restructured build with the
  registry drawn from the entering snapshot (this pass's
  extractor copy's registry.json; source sha 1878dd9e…;
  conversion report work/conversion-report-restructure53.json):
  2,677 scrolls out, body 2,548, bibentries 120, keyed
  objects 1,867.
- replay_restructure53.py written for this pass from
  Pass #52's (syncbase work/research-post103.phextura):
  base sync 0 added / 0 changed / 0 removed — the shadow's
  live post-103 state is the post-103 conversion's Body
  entire, the convergence Paper 103's pass first saw,
  holding. Transaction derived from the Body diff: 0
  inserts / 3 replaces / 0 removes (1.1.5 concept-map,
  1.5.4 area, 1.5.5 area); 0 keys minted; bibliography
  inserts 0; concepts after from log 1131; NI none (no
  filing). Compared against the direct conversion: 2,675
  same / diff []; 2,677 scrolls both sides.
- The shadow was advanced (research.phextura := the replay
  output; the entering shadow preserved at
  work/research-shadow-pre-restructure53.phextura) BEFORE
  the validating run, and validate.py was run against this
  pass's own conversion report: GREEN — 2,677 scrolls
  (Body 2,548 / bib 120 / object table 1 / warrant 1 /
  supplements 2 / metadata 5); content accounted 2,548,
  content_bad []; char accounting exact (271,368 =
  271,368); L1 refs 25,719, dangling 0; L2 refs 1,014,
  failed 0; object table 1,867 entries = 1,867 key lines,
  no duplicates; checksum declared = recomputed
  (a2791862d5d6b6419efe5d46c149953a); warrant edges
  stipulation 455 / citation 1,989 / measurement 2 /
  fiction-device 7, no bad targets.

## Mastery

Untouched (rule 17). No mastery write was made by this pass;
no push tool was invoked.

## Bookkeeping

The pass's note appended to the walk task
26.7.9/9.12.20/17.6.9 in ~/workspace/phext/tasks-source.json
(91 notes now stand); tasks.phext rebuilt and --check prints
CURRENT (sha256
b8031195a789f31d5acfb44488bd2d00df6aa6fe39ae78d2859812f91719b45c).
Queue untouched (624 lines).

## Cost profile

- Candidates weighed: 5. Candidates considered and not
  weighed: 14 items (listed under Candidate selection).
- Evidence per candidate: both scrolls entire, from the
  built phext's bytes (the census), plus the citing
  chapters' synthesis scrolls where a placement was
  load-bearing (120.2.2, 121.2.2).
- Scrolls changed: 3 (1.1.5, 1.5.4, 1.5.5), by 5 anchored
  edits (2 pass texts, 3 repairs).
- External fetches: 0. The pass ran entirely on held texts.
- Steps: ~35 tool calls.
- Owned items: the first extraction ran from the live
  epistemic extractor, whose source branches end at Paper
  101 — it stopped at concept 1107 (Pass #52's shape,
  caught by its own ValueError before any number rested
  on it); Paper 103's extractor copy supplied the run and
  matched the brief on every figure. The integrate script
  stopped twice on assertions about the pass's own texts
  (the record's closing phrase and the path entry's NEXT
  block, both split by the wrap) before any write — the
  builder's hash was re-verified at each stop and the
  assertions were corrected to the texts' written bytes.
  The paragraph rule's first run failed three markers on
  their wrap placement; all three re-verified PASS on the
  built bytes in wrap-aware form. The pass's tasks note is
  stamped EE 817 by the formula at its writing; the pass
  itself ran EE 816–817.

## What surprised me

The audit found the new country's filing had written
itself into the path twice and into the reference area
not at all — the same filing, both failure modes at once:
Paper 103's integrate left a detailed entry numbered with
the paper's own number and a summary entry numbered
correctly, as if two hands had each written the entry the
other was writing, while its frontier paragraph — the one
area record every recent filing had kept — never landed.
Pass #51's defect was absence; this one is surplus in one
area and absence in the next, and both trace to a filing
whose owned items already showed four integrate attempts
stopping on anchor asserts. The second surprise is quieter:
Pass #52's machines observation, which that pass could
only record, closed this pass by arithmetic alone — two
filings, two stated machines each, none inferred, and the
areas' drawing and the tally agree to the machine. The
researchers' count, attempted with the same hope, refused
the same treatment: the scroll that names everyone cannot
be counted by the forms it happens to be written in, and
the honest entry is still the divergence, with its
falsifier now narrowed to a hand recount.
