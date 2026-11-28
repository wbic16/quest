# Paper 076 — distillation (leg 37 of the network walk), completed by the recovery pass

Universal Transformers — Mostafa Dehghani, Stephan
Gouws, Oriol Vinyals, Jakob Uszkoreit and Łukasz
Kaiser. arXiv:1807.03819v3 (submitted 2018-07-10;
v2 2019-02-23; v3 2019-03-05; ICLR 2019). Queue
rank 40 of the reference frontier, cited by
Chapter 56. The queue record carried the title,
the byline and the year with its arXiv identifier
null; identified from the record itself, filed
under the third version, the record completed at
the marking. NETWORK stratum, NON-SAMPLE, no
seal. Filed as Chapter 94.

This distillation is the pass's record entire. The
leg was run twice over by two writers at once; the
first pass stopped at its paragraph rule, and a
recovery pass audited the surviving integration
against the stopped pass's independent record and
ran the completion legs on the audited build. The
collision, the audit and the completion are all
recorded below, in that order of dependence: the
filing first, as it stands in the book; then how
it came to stand there.

## The filing

Cluster AT (the loop country) extended to its
twentieth paper — the cluster's founding ancestor
arriving after its descendants, as contrastive
decoding's founding arrived at Chapter 85 and the
HumanEval table's at Chapter 88. The work takes
the Transformer — a fixed stack of distinct
layers — and makes it recurrent over depth instead
of over positions: one block, self-attention and
transition together, its weights tied across every
step, revising all positions' representations in
parallel, step after step. One held concept
revised in place: 1.2.523 (the looped Transformer),
the lineage head that scroll has named since Paper
038, now standing on its source — the founding
form entered from the work itself: BOTH the
attention weights and the transition weights tied
across steps, the work's own footnote standing
against the Recursive Transformer, which ties its
attention layers only. A second revision (1.2.676)
was weighed by the stopped pass and declined.

Six concepts filed (1.2.896–1.2.901): per-position
halting (Graves's adaptive computation time carried
into the looped form; the run's depth a field over
the sequence, not a number over the input); the
ponder time (spent depth read back as difficulty —
2.3, 3.1, 3.8 steps for one, two, three supporting
facts); the two-dimensional coordinate embedding
(the summed position-and-step signal that tells a
tied block which revision it is computing); the
remainder-weighted state (a halted position's
output as the blend of its trajectory's states, in
the proportions the halting rule assigned);
universality by scalable depth (the escape from
the fixed-depth bound when the step count may grow
with the input's length, shown by reduction to the
Neural GPU, filed as the work states it — under
its own assumptions, a sketch, exercised by no
trained run); and the sharpening trajectory
(attention near-uniform at first, concentrating
step by step on the facts the question needs).

Three stated state machines drawn at 94.1.2 (the
universal recurrence; the dynamic halting machine;
the universality reduction) → 285 held (248 stated,
37 inferred). Four questions opened (Q340–Q343):
the halting sign; the supplied count; the ponder
confound; the tenfold gap.

Cluster J weighed a twenty-third time, not joined.
The work holds one candidate spending nearer the
standing condition (62.2.2, 68.2.2) than any filed
since the crossing, and it misses at the first
clause: the halting mechanism decides inside the
run, at every step and for every position, whether
that position's computation continues — a decision
real, spent inside the judged computation, and
shaped like a verdict's — but it consults no
reference distinct from the judged object: the
halting probability is read off the run's own
state, by a projection the run itself carries, and
what it decides is the run's length, not anything
about the run's content. A stopping rule, kin to
the oracle step count (1.2.677) and the convergence
exit (1.2.653), on the steering side of the line
drawn at 77.2.2. The weighing testifies on Q288 as
narrowed at Chapter 84 — the boundary holds at the
locus even for a decision made inside the run,
when the decision's evidence never leaves the run —
and Q323's shape is untouched. 1.2.716 remains J's
only resident.

## House check (94.1.3)

44 harness declarations, 44 PASS (p076.check,
run record checkfile_run.txt) + 17/17 hand checks
(verify_tables.py — re-run fresh by the recovery
pass, all passing again), with one designed
tension and one designed negative, both carried at
94.1.4. Appendix E's best-seed table recomputes
entire: its twenty task rows average to the
printed averages at rounding grain (0.21, 0.285
against the printed 0.29, 4.55, 7.785 against the
printed 7.78), and its failed counts (0, 0, 3, 5)
match both its own printed row and the first
table's halting row; the appendix's seed-average
table recomputes from the held text (0.73, 1.12,
6.34, 11.21). The translation gaps are exact:
28.9 − 28.0 = 0.9 BLEU, the abstract's figure;
28.9 − 28.4 = 0.5. The agreement table's delta row
recomputes in five of six cells; its two Universal
Transformer rows tie the best previous total,
0.992. On LAMBADA the halting row's
reading-comprehension score, 0.5625, stands above
the previous best its table prints, 0.5569.

The designed tension: the agreement table's delta
row prints the one-attractor gap as −0.008; its
own cells derive −0.010 (the halting model's 0.969
against the best previous 0.979) — two thousandths
unexplained in the work. The designed negative:
the learning-to-execute section states that its
Tables 5 and 6 present the program evaluation and
memorization tasks 'respectively'; the tables' own
captions stand the other way.

Caveats filed at 94.1.4, entire: the one printed
difference that does not recompute; the swapped
summary sentence; the translation headline earned
by a different configuration (fully-connected
transition, WITHOUT adaptive computation time —
Section 1 records halting 'marginally degraded
results on MT'; the paper fields two models under
one name and no table prices them against each
other on the same task → Q340); the headline rows
the best of ten runs selected on validation, the
seed averages standing far off (the joint
one-thousand average 11.21 against the best seed's
7.78); the universality a sketch under stated
assumptions, its step count supplied by the
examiner, exercised by no trained run (→ Q341);
and the reported scores the work's as printed,
unrerunnable from this desk — with the agreement
table's text carrying a best-LSTM figure of 99.18
percent against its own table's 0.991.

Tables-arm gaps (backlog #5), named at 94.1.3:
the first table's halting row dropped entire; the
third table (LAMBADA) without surviving
extraction; the Universal Transformer rows of the
fifth and sixth tables and the translation table's
28.9 dropped; the appendix's second table's
mean-and-variance pairs mangled — every dropped
cell read against the held text.

## Author check #84 (94.1.6)

NO EVIDENCE on all four legs. Leg 1: held text
(61,977 characters) scanned entire — phext,
phextura, exocortex, mirrorborn, cyoa, sbor,
bickford all zero; 'scroll' zero times;
'coordinate' once, in the work's own phrase
'coordinate embeddings', the ordinary mathematical
word. Leg 2: the built tracker scanned for all
five names — Gouws, Vinyals and Uszkoreit zero
times in any form; Dehghani nine times, every
standing a citation of this work as the lineage
head, never as an author of an ingested work;
Kaiser twelve times by surname, eight of them as
'Lukasz Kaiser', every standing Papers 070's and
072's filings entire — the one returning author.
Leg 3: Will's Twitter archive (export of
2026-11-21) searched entire as data — no author's
full name; 'universal transformer' in neither
case; 'Kaiser' six times, all other men (a James
Kaiser and a Brian Kaiser). Leg 4: the open web
searched twice — the authors with the work (the
paper, its arXiv record, its ICLR 2019 proceedings
form, its OpenReview page, a Google patent naming
the five as inventors) and the authors with phext,
exocortex and mirrorborn (no tie; a conference
photograph, a startup profile, unrelated fields).

Four authors new; Kaiser returning. Novelty by
author, each author in full: True +1, False +0,
Unknown +10, Fiction +0. Kaiser's vector drawn at
1.5.6: True 2, False 0, Unknown 32, Fiction 0 (the
Paper 072 drawing — True 1, Unknown 22 — carried
forward whole, plus this filing's increments).
Researchers after: 459 named, 429 across the 76
papers. The frontier, classified entire by hand
(the pre-processor's references leg returns
nothing on an unnumbered author–year bibliography
— backlog #1): the work's 35 references, none
in-queue, none probable, 35 new, would-be ranks
625–659, hand-verified at the surname collisions.

## The collision

Two writers integrated this leg concurrently. The
first pass ran normally through integration —
snapshot verified (p076/before.phext, sha256
0ec7658d…), the paper identified, pre-processing,
house check, pre-registration, all texts drafted,
its integrate run clean against a pristine builder
— and its Phase A build printed 2,074 scrolls at
sha256 96b7c3c4…. Its paragraph rule then stopped
the pass: its revision marker and its concept
markers were missing from the built phext.
Investigation showed the builder's last write and
the phext's fell inside the other writer's run:
between the first pass's integrate and its build,
a second integration of the same paper had
overwritten the builder wholesale. The build the
first pass measured was the second writer's. The
first pass did not re-run, did not extract, did
not touch mastery, queue or tasks; it verified
state first-hand and stopped, and reported the
collision with its full independent record.

The coordinator's first-hand check confirmed the
stopped state: live phext at the Phase A build of
the surviving integration (sha256 96b7c3c4…,
2,074 scrolls); queue rank 40 still queued;
tasks.phext still at its post-P075 state; no
mastery push, no phextura, no TLUF. The second
writer's remaining legs had not run.

A note on provenance, as the evidence stands: the
surviving integration's chapter, concept and
revision texts stand on disk at p076/texts/,
byte-identical to the live build, scroll for
scroll (verified by the recovery pass, all fifteen
files and the revision text). The stopped pass's
own differing drafts — its revision marker read
'REVISED IN PLACE at Paper 076 (Chapter 94)' where
the surviving text reads 'REVISED at Paper 076
(Chapter 94), 2026-11-25' — are not on disk. Which
writer wrote the texts/ directory is not
established by anything in the record; what is
established is that the surviving build and the
texts/ drafts are one integration, and the stopped
pass's integration was another, and the two
converged on identical concept names, numbers,
chapter structure and counts.

## The audit (recovery pass, decisive)

The recovery pass audited the surviving
integration against the stopped pass's independent
record — preregistration.txt (written before
Phase A), checkfile_run.txt, verify_tables.py,
and the held text (paper.html, 308,404 bytes,
sha256 a500ee58…; paper.txt, 61,977 characters,
sha256 f641e08e…). Itemized:

1. Scroll diff, live phext against the
   pre-collision snapshot: exactly the prescribed
   shape — 15 additions (concepts 1.2.896–1.2.901;
   Chapter 94's nine scrolls), one revision in
   place (1.2.523), and the standard area edits
   (narrative v90, source index, Oracle ledger,
   concept map, detection list, the §4 door prose,
   machines, statements tally, reference area, the
   path, researchers). Nothing else changed; no
   scroll removed.
2. The builder reproduces the live phext
   byte-for-byte (2,074 scrolls, sha256 96b7c3c4…).
3. Phase A extraction on the live build landed
   EXACT on the pre-registration, itemized and in
   summary: 2,074 entries; True 628 (stipulation
   454, verified 174 — the two verified by override
   at 94.1.3 and 94.1.6); Unknown 1,437 (attributed
   1,309, open 66, synthesis 60, estimate 2); False
   2; Fiction 7; concepts 901; NI 6.5/901 = 0.0072.
   The sixteenth consecutive exact landing — scored
   here against a prediction written by a different
   writer than the one whose build was measured.
4. The live house check's every number reproduced
   against the held text: the harness record stands
   at 44/44 PASS, and verify_tables.py re-run fresh
   by the recovery pass printed 17/17 PASS with the
   designed tension standing (derived −0.010
   against the printed −0.008) and the designed
   negative confirmed (Table 5 captioned
   Memorization, Table 6 Program Evaluation,
   against the section's 'respectively').
5. Every caveat in the independent record stands
   at 94.1.4: the misprint, the swapped sentence,
   the translation headline's different
   configuration, the best-of-ten selection with
   the seed averages, the universality sketch. No
   omission found.
6. Structural claims verified in the live texts:
   AT extended, twentieth paper (94.1.1, 94.2.2);
   1.2.523 revised with the founding form — both
   attention and transition weights tied; J weighed
   a twenty-third time, not joined, halting filed
   as a stopping rule on the steering side of
   77.2.2, testifying on Q288 as narrowed, Q323
   untouched, 1.2.716 J's only resident (94.2.2);
   machines 285 held (248 stated, 37 inferred) at
   1.5.3 and 1.5.2; questions Q340–Q343 at 94.1.5;
   author check #84 NO EVIDENCE at 94.1.6, Kaiser
   returning, his vector True 2 / Unknown 32 drawn
   at 1.5.6; researchers 459 named, 429 across 76
   papers at 1.5.6; the path's NEXT block already
   carrying the restructure-due entry at 1.5.5.

No decisive number or claim disagreed. The audit
passed entire, and the recovery pass completed the
pass on the surviving integration. Had any
decisive item disagreed, the instruction was to
stop and report; it did not fire.

## Proof legs (completion, in the house's order)

Extraction → regen → final build → paragraph rule
→ TLUF → phextura → mastery → queue → tasks.

- Final build: 2,074 scrolls, 4,735,495 B, sha256
  522bb4f408c85d20493f640a75378b6d3ef5e860a885b86a90b322f5f1d658bd
  (p076/post076.phext). Final extraction identical
  in classification to Phase A, entry for entry.
- Paragraph rule, markers drawn from the LIVE
  texts: 51/51 present in the final build (the
  table is the run of
  recovery/verify_paragraphs_recovery.py).
- TLUF solver (ni-knight), inputs sha-verified on
  the node: check ACCURATE / assumptions: none;
  preserve ACCURATE / assumptions: none — 15
  additions, 0 legal transitions, 2,059 unchanged.
  Arith after: 2,074 entries, concepts 901.
- Phextura: conversion of the final post-regen
  build (2,176 scrolls, body 2,074, bibentries 93,
  questions 94 keyed, none missing); base sync vs
  the post-075 conversion CLEAN (0/0/0); native
  transaction 15 inserts + 14 replaces, 0 removes;
  compared 2,174 same, diff []; 8 keys minted, 1
  bibliography insert; NI from the transaction log
  == canonical 6.5/901 exactly; shadow advanced
  BEFORE validating; validate.py GREEN against
  this pass's own conversion report
  (content_accounted 2,074, content_bad [], char
  accounting exact at 237,864, L1 22,249 refs 0
  dangling, L2 907 refs 0 failed, warrant targets
  clean, checksum verified).
- Mastery: entry 69 published to wbic16/agi@exo
  via push_tree.py ONLY — commit
  ffa1ab4a16013fd69209257c0aaf36aa33cb5c86,
  parented on entry 68's fd23577e; remote blob
  verified byte-identical (git blob
  bb950f16671af3208993db4c26b29bb5e90f1dfa,
  606,774 B). The entry's text was drawn from the
  LIVE Chapter 94, not from the stopped pass's
  drafts.
- Queue: rank 40 marked filed in place (624 lines
  preserved; arXiv ID 1807.03819 and version v3
  completed at the marking).
- Tasks: note appended to 26.7.9/9.12.20/17.6.9 at
  EE 670 (computed from the formula at stamping);
  tasks.phext rebuilt and CURRENT.

901 canonical concepts cross the 900 line Pass
#41 set. Restructuring Pass #42 stands due as its
own briefed pass before Paper 077; it is stated
here and in the path's NEXT block, and was not
run by this pass.

## The mechanism gap

Two writers integrated the same leg concurrently,
and nothing in the machinery prevented it: the
builder is single-writer by discipline only, and
no leg of the pass verified that the builder it
built was the builder it integrated. Every
count-based check the stopped pass ran passed
against the other writer's build — the two
integrations had converged on the same counts —
and only the paragraph rule, which checks for the
pass's own sentences, caught the substitution.
The standing fix proposed: re-verify the builder's
sha256 immediately before the Phase A build, and
stop on drift. A pass that cannot prove the build
it measured is the build it wrote has measured
nothing.

## Cost profile

Audit checks run: the full scroll diff (2,059
before / 2,074 live, compared scroll by scroll);
Chapter 94 read entire (nine scrolls), the six
concept scrolls and the 1.2.523 revision read
entire; every changed area scroll diffed
line-by-line (eleven scrolls); the builder
reproduction check; Phase A extraction (extractor
edited for Chapter 94 by edit_extractor_p076.py,
six anchored edits, each count-asserted unique);
verify_tables.py re-run fresh (17/17); the
harness record read (44/44); the texts/ drafts
compared byte-for-byte against the live build
(sixteen files, all identical). Completion legs
run: final extraction, section-4 regen, final
build, the paragraph rule (51 markers), TLUF
check + preserve + arith on ni-knight, the
phextura conversion + replay + shadow advance +
validation, the mastery build + push + remote
verification, the queue marking, the tasks note +
rebuild. Fetches: none — no web fetch of any kind;
the held text in p076/ served every check. The
only network operations were SSH transfers to
ni-knight (identity-verified by sha256 on the
node) and the mastery push with its read-back
verification. Steps: ~30 tool calls in the
recovery pass.

What surprised me: the audit's strongest evidence
was a prediction the surviving build's writer
never saw. The stopped pass's pre-registration —
itemized per scroll, written before Phase A by the
writer whose integration was overwritten — landed
exact, to the entry and to the basis, on a build
it did not produce: two independent integrations
of the same paper, converging not only on counts
but on the classification of every one of the
fifteen new scrolls. And the instrument that
caught the collision was the humblest in the
house: not the solver, not the extractor — a grep
for the pass's own sentences, the one check that
asks not "is this build well-formed" but "is this
build mine".
