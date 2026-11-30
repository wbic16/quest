# Restructuring Pass #56 — distillation

Run EE 1307–1308, 2026-11-28. Standalone pass — no taking-in.
Trigger: the concept-count arm set by Pass #55 (Paper 130 or
1,200 canonical concepts); Paper 107's filing brought the
ledger to 1,201, crossing 1,200 at that filing's eighth
concept (1.2.1200).

Verdict: five merges weighed on the record, all held apart;
no splits; nothing retired; the registry's standing is
unchanged (2,654 entries before and after). NO area repair:
the rule 16 audit found Paper 107 entered correctly in every
area it touched, and the standoff line its filing advanced
(125.3.1, 124 companions) verified correct on the bytes.
The phextura base-sync question Paper 107's run left open is
answered: the Pass #55 scroll diff its base-sync carried has
SETTLED — base sync 0/0/0 this pass. Next trigger: Paper 130
or 1,240 canonical concepts (Pass #57).

## The prescription, read first-hand before the pass began

Three sources, agreeing: (1) the path scroll 1.5.5's NEXT
block in the built phext — "NEXT: the next restructuring
pass (Pass #56) stands due — the 1,200-concept line was
crossed at Paper 107 (the Paper 130 line stands); the next
paper is Paper 108; questions stand open at Q488."; (2) Pass
#55's record at the head of 1.1.5, closing "Next
restructuring pass due at Paper 130 or 1200 canonical
concepts" — the paper arm reads Paper 130 and the walk
stands at Paper 107 filed, so the concept arm fired;
(3) charter rule 8.

## Entry state, verified first-hand

- research.phext sha256
  79d0c14d1063a573ad445888e264c1afa372f898e2a7795591c6df54e4d93950
  — matches the brief; snapshot copied to
  restructure-56/before.phext, snapshot hash verified
  identical after copying.
- The unedited builder (live sha256
  d4c9fb083ece8d779930ecdddcc00f1883666955e997467a3c35bf3d639e4947;
  a pre-pass copy stands at restructure-56/builder.pre56.py)
  reproduced the entry hash byte-for-byte in scratch: 2,654
  scrolls, 6,258,271 bytes.
- Registry extraction run on the snapshot with this pass's
  extractor copy (restructure-56/extract_registry.py — Paper
  107's leg's own updated copy from p113/extract, its
  EXPECTED_SHA set to the entry hash; Pass #55's copy has no
  source branch for concepts 1193–1201 and stops on them):
  totality OK, scrolls == entries == 2,654; True 691 (455
  stip / 236 verified); Unknown 1,954 (1,767 attr / 97 open /
  88 syn / 2 est); False 2; Fiction 7. The split agrees with
  the book's own tally at 1.5.3 exactly.
- Census extracted from the snapshot's bytes into
  restructure-56/census_*.txt and read: the record head
  (1.1.5), the path (1.5.5), the areas (1.5.2, 1.5.3,
  1.5.4, 1.5.6), Chapter 125 entire, the new concepts
  1.2.1193–1.2.1201, and the cross-country candidates
  1.2.329/487/1122/884/336.

## Candidate selection

The nearest pairs were computed, not inherited: token-set
Jaccard similarity over all 1,201 canonical concept
scrolls, from the snapshot's bytes (restructure-56/
nearest.py, Pass #55's instrument unchanged). The book-wide
top of the table is still occupied entire by Paper 106's
group scrolls (1.2.1186~1.2.1188 and 1.2.1182~1.2.1188 at
0.567) — weighed at Pass #55, untouched by Paper 107, their
weighings stand; the live candidates are Paper 107's own
block and its bridges out. Within the block: 1196~1199
0.197, 1197~1199 0.172, 1196~1197 and 1195~1199 0.163.
Across: 1193~329 0.153, 1196~487 0.152, 1198~1122 0.146,
1195~336 0.145. For scale: Pass #55's nearest pair scores
0.567 on the same instrument, Pass #54's (1132~1133)
0.163 — this pass's nearest (0.197) sits in the ordinary
range of a filing's internal neighbourhood, not in the
template range. Five pairs were weighed (below).
Considered and not weighed, each with its ground (all on
the record at 1.1.5): the new block's remaining internal
pairs — decided by (i)'s ground, one proof's organs, each
holding a distinct step; the remaining cross pairs below
the weighed ones (1199~355, 1199~484, 1196~492, 1193~125,
1197~350) — vocabulary only; the BC group pairs — Pass
#55's weighings stand. Pass #55's five pairs and Pass
#54's five re-checked against Paper 107: the filing
touches none of their scrolls; their weighings stand.

## The five weighings (all held apart)

The full evidence is on the record at 1.1.5; the
separating claims, one line each:

(i) 1.2.1196 (the truncated Hermite expansion) →
1.2.1199 (the variance split) — the nearest pair
(0.197). The instrument against one price it buys: the
split spends the truncation's |r|^{k*} factor, but
spending is not stating — 1196 holds the expansion, its
coefficients and the exceedance covariance's series,
which 1199 cannot state; 1199 holds the two prices and
the reading of εk* ≥ 1 as the long-range sum's
summability, which 1196 cannot state.

(ii) 1.2.1193 (the worst-case FDR) → 1.2.329 (the
Benjamini-Hochberg procedure, priced) — the nearest
cross-country pair (0.153), and the candidate Paper
107's seal named in advance as expected to stand
unrevised. A quantity against the procedure: 1193 files
a supremum over a Gaussian correlation class; 329 files
the procedure and its guarantee under independence,
PRDS, and the deflated arbitrary-dependence
modification, carrying its own filing's weights
question. The seal's expectation stands confirmed on
the claims, not only on the revision rule.

(iii) 1.2.1195 (the dimension-free bound) → 1.2.1201
(the conservative constants) — the grain pair (0.145).
The theorem against its stated looseness at working
settings: 1201 holds the simulation record (separation
at 2^13–2^14, the flat 0.97–0.98 against an empirical
0.09–0.11, the e^{27} crossover at α = 0.01) and the
paper's own 'only for demonstration purposes'
disclaimer — an empirical claim the theorem's scroll
cannot hold. The weighing ratifies the filing's split,
which its score's sensitivity line had folded back.

(iv) 1.2.1196 (the truncated Hermite expansion) →
1.2.487 (the two-term tail expansion) — 0.152, cross.
The shared word is the whole resemblance: an orthogonal
expansion of an indicator, its terms priced by order,
against the Airy tail's two terms, the second of which
is what survives a cancellation between touching
intervals, produced by a trace identity.

(v) 1.2.1198 (the dyadic threshold ladder) → 1.2.1122
(monochromatic rectangle density) — 0.146, cross. A
shared technique of summing over scales (levels
2^{-j}α; rank-halving r/2^k) is not a shared claim:
1122 files a currency and its conversion into
communication complexity; 1198 files a reduction and
the place the logarithm is spent and stopped.

## Splits and retirements

Splits: none among the nine new concepts (each a
distinct statement of the proof; the one split the
filing's score re-folded — the constants out of the
bound — is ratified at (iii)). The declined split of
1.2.884 was re-weighed: its text is unchanged since
Paper 077 (verified in the census — its last revision
block is Paper 077's, Chapter 95) and Paper 107 touches
nothing in it — stands declined, no new evidence.
Retired: none.

## Areas audit

Paper 107 stands entered correctly in every area it
touched; no defect of the classes found before (missing
path entries, duplicated entries, stale standoff lines,
headless entries) was found:

- THE PATH — entry 37 (Paper 107: nine concepts,
  Q486–Q488, one machine, NI 0.0075, the 1,200 line
  crossed at 1.2.1200, Pass #56 falls due) stands present
  and correct, standing once. The earlier repairs stand
  in the live bytes: Paper 093's numbered head (entry
  23), Papers 097's and 098's entries entire (entries 27
  and 28), Paper 103's entry standing once (entry 33).
- THE REFERENCE AREA — Paper 107's frontier paragraph
  stands, standing once (27 references: none filed, none
  in-queue, eight pool-standing at Pass #55's ranks
  1,101–1,135, nineteen new at would-be ranks
  1,142–1,160; the pool now stands at 1,160), and its
  held-text entry stands annotated with the census. The
  standoff line stands at 125.3.1 — 124 companions,
  chapters 2–125 — the advance Paper 107's filing made
  (two chapters, catching up Paper 106's one-chapter
  lag) verified correct against the chapters built.
- STATE MACHINES — Paper 107's entry stands: the BH
  step-up machine held at 1.2.329 named without a new
  entry, and the all-thresholds control machine drawn
  [synthesis] with its states (EXPAND, SPLIT,
  CONTROL-ONCE, SUM) and its gap. Machines 379 (341
  stated / 38 inferred), consistent with the tally.
- STATEMENTS — the tally at Paper 107 carries the
  registry at 2,654 with the full split (True 691
  [455/236]; Unknown 1,954 [1,767/97/88/2]; False 2;
  Fiction 7), matching this pass's extraction from the
  bytes exactly; 1,201 concepts over 382 foundations.
- RESEARCHERS — Paper 107's entry (Shang and Guo drawn,
  check #115, NO EVIDENCE: True 2, False 0, Unknown 18,
  Fiction 0 each; the work's Claude Opus 5.5
  acknowledgment filed as its own disclosure) stands
  present and correct, standing once. THE COUNT stands
  at 514 named, six companies, two machine authors —
  487 across the 107 papers on the tally basis, 485 at
  1.5.6. The settled overstatement of eight in the
  across-papers figures (Pass #55's settlement) and the
  divergence of two between the bases are carried, not
  repaired, as Pass #55 recorded them; the newest-first
  machine-entry order at 1.5.2 is presentational, also
  carried.

## Integration

integrate_restructure56.py, mirroring Pass #55's script:
the builder's sha256 asserted at the script's head
against the entry hash (d4c9fb08…) and both anchors
counted exactly once on the original text before any
replacement — E1 the record at the head of 1.1.5
(anchor: the Pass #55 record's head, read from the live
builder's bytes), E2 the pass's path entry replacing
the standing NEXT block (the entry carries the new NEXT
block for Pass #57). No E3: no area repair was required.
Builder sha256 after integration:
29bd144be6c0ad8d18012fb00f01fc2fcecff937c64a7cd06c393a0a11110cba,
re-verified immediately before the build. Build: 2,654
scrolls, 6,268,855 bytes, sha256
03227d39d4737e1b9a70ad5cbcc34f03e9a4407e755801d1c3786c612033e492;
copied to restructure-56/after.phext, hash verified; the
live research.phext is that build (the builder writes
beside itself). Scroll diff before → after (the house
parser, restructure-56/scroll_diff.py): exactly two
scrolls changed — 1.1.5 and 1.5.5; none added, removed,
or renumbered. Paragraph rule: 20/20 markers PASS, first
run (restructure-56/verify_build.py).

## TLUF (the closing proof)

Evaluator version EV-1 verified BEFORE the run, per the
standoff register's discipline: the deployed binary on
ni-knight hashes to
504faacbc637c1d69021de8d6fa88061e692cf3fd99a27ed45a0c653ce8a1e34
(562,120 B) and the source-tree hash computes to
7774a1bb4147d37892c369edcdd7cada22e8341900cb11085a47bc3d7e232cf0
on both the ni-knight build tree and the workspace tree
— both matching the register's EV-1 table, so no re-run
rule fired. Run on ni-knight (run_tluf56.sh; the run
record stands at restructure-56/tluf_run.txt), inputs
hash-verified on the node (79d0c14d… / 03227d39…):

- check (restructured): "counts: True 691 (stipulation
  455, verified 236); False 2 (refuted 2); Unknown 1954
  (attributed 1767, open 97, synthesis 88, estimate 2);
  Fiction 7 (construction 7); verdict: ACCURATE;
  assumptions: none".
- preserve (before → after): "diff: 0 additions, 0
  legal transitions, 2654 unchanged; verdict: ACCURATE;
  assumptions: none".

The attestation is appended to the standoff register
(~/workspace/tluf-solver/ATTESTATIONS.md) under EV-1, in
the register's entry grammar.

## Phextura (dual maintenance)

- convert.py run on the restructured build with the
  registry drawn from the entering snapshot (this pass's
  extractor copy's registry.json; source sha 03227d39…;
  conversion report work/conversion-report-restructure56.json):
  2,787 scrolls out, body 2,654, bibentries 124, keyed
  objects 1,945.
- replay_restructure56.py written for this pass from
  Pass #55's (syncbase work/research-post107.phextura):
  base sync 0 added / 0 changed / 0 removed — the
  shadow's live post-107 state is the post-107
  conversion's Body entire. THE CARRY HAS SETTLED: the
  three changed coords Paper 107's base-sync reported
  (1.1.5, 1.5.4, 1.5.5 — Pass #55's own scroll diff,
  carried past the post-106 conversion the shadow then
  predated) entered the shadow inside Paper 107's own
  transaction (its 13 replaces), and no residue of the
  carry stands anywhere in this pass's sync.
  Transaction derived from the Body diff: 0 inserts /
  2 replaces / 0 removes (1.1.5 concept-map; 1.5.5
  area); 0 keys minted; bibliography inserts 0;
  concepts after from log 1201; NI none (no filing).
  Compared against the direct conversion: 2,785 same /
  diff []; 2,787 scrolls both sides.
- The shadow was advanced (research.phextura := the
  replay output; the entering shadow preserved at
  work/research-shadow-pre-restructure56.phextura)
  BEFORE the validating run, and validate.py was run
  against this pass's own conversion report: GREEN —
  2,787 scrolls (Body 2,654 / bib 124 / object table 1 /
  warrant 1 / supplements 2 / metadata 5); content
  accounted 2,654, content_bad []; char accounting exact
  (274,896 = 274,896); L1 refs 26,153, dangling 0; L2
  refs 1,062, failed 0; object table 1,945 entries =
  1,945 key lines, no duplicates; checksum declared =
  recomputed (84ffed33bf01d3518caa821445877cf1); warrant
  edges stipulation 455 / citation 2,091 / measurement
  2 / fiction-device 7, no bad targets.

## Mastery

Untouched (rule 17). No mastery write was made by this
pass; no push tool was invoked.

## Bookkeeping

The pass's note appended to the walk task
26.7.9/9.12.20/17.6.9 in ~/workspace/phext/tasks-source.json
(96 notes now stand; appended surgically as a text insert
— the file stores its notes as raw UTF-8 JSON strings, so
the anchor was the previous note's raw tail fragment and
the insert was encoded ensure_ascii=False to match the
file's own bytes; re-parse and byte-diff asserted before
the write stood); tasks.phext rebuilt and --check prints
CURRENT (sha256
c02d699b61afbe794b7380ec74a50599f1c1b21863b51de7551e28bd66ac0607).
Queue untouched (624 lines).

## Cost profile

- Candidates weighed: 5. Candidates considered and not
  weighed: the new block's 7 remaining internal pairs,
  5 cross pairs below the weighed ones, and the BC
  group table entire (Pass #55's weighings standing).
- Declarations (machine-checked legs): the registry
  extraction with its totality check; the integrate
  script's two anchor-count assertions and its text
  assertions on the pass's own record and path entry;
  the paragraph rule's 20 markers; TLUF check +
  preserve; the phextura conversion, replay comparison
  and validation — every one a declaration the machine
  verified, none taken on the pass's word.
- Hand lines: the areas audit entire (five areas read
  from the built phext's bytes, Paper 107's entries and
  the standing repairs checked one by one); the five
  weighings and the considered pairs, read from the
  built phext's bytes.
- Fallbacks: none needed — the refs/frontier legs were
  not this pass's to run (Paper 107's frontier stands
  filed by its own leg), and both instruments (the
  similarity measurement, the registry extractor) ran
  clean on this pass's shapes.
- Scrolls changed: 2 (1.1.5, 1.5.5), by 2 anchored edits
  (the pass's record, its path entry). The first pass
  since the repair era began whose diff carries no area
  repair.
- External fetches: 0. The pass ran entirely on held
  texts (the TLUF leg runs on the house's own node).
- Steps: ~35 tool calls.
- Owned items: the first registry extraction ran Pass
  #55's extractor copy and stopped on concept 1193 (no
  source branch) — replaced by Paper 107's leg's own
  updated extractor before any conclusion was drawn; no
  write preceded the correction. The tasks-note append's
  first anchor (the previous note's json.dumps encoding)
  matched nothing in the file — the file stores raw
  UTF-8, not \u escapes — and its second (region-bounded)
  still assumed the escaped form; the raw-tail anchor
  replaced both, re-parse and byte-diff asserted, no
  write preceded either correction. The pass's tasks
  note is stamped EE 1308 by the formula at its writing;
  the pass itself ran EE 1307–1308.

## What surprised me

Two things. First, the quiet of the audit: after five
passes in a row that each found something to repair —
a headless path entry, two missing entries, a
duplicated entry, a missing frontier paragraph, an
unrun census — this pass found nothing. Paper 107's
leg ran its check harness (the Paper 105 defect, not
repeated), ran its frontier census entire, advanced
the standoff line the two chapters it needed, and
entered every area correctly; the maintenance surface
the passes exist to catch is, this once, exactly where
the filing left it. Whether that is the discipline
compounding or one careful leg, the next filing's
audit will say. Second, the similarity instrument's
table coming back to life: at Pass #55 its top was one
country's filing template pricing itself, and the
weighings had to be read off the claims against the
instrument's grain; this pass the nearest pair is a
genuine neighbourhood — an instrument and the price it
buys, inside one proof — and the cross pairs are real
bridges (a supremum against its procedure, an expansion
against an expansion). The instrument did not change;
the corpus's newest country arrived in nine distinct
hands instead of one uniform one, and the measurement
is informative again exactly where the filing was
written claim by claim.
