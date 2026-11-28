# Paper 074 — distillation (leg 35 of the network walk)

Yonatan Bisk, Rowan Zellers, Ronan Le Bras, Jianfeng
Gao & Yejin Choi, 'PIQA: Reasoning about Physical
Commonsense in Natural Language', arXiv:1911.11641v1
(submitted 2019-11-26; the record carries no later
version — v1 is the version of record; AAAI 2020,
DOI 10.1609/aaai.v34i05.6239, pp. 7432-7439). Queue
rank 38, cited by Chapter 56. NETWORK stratum,
NON-SAMPLE, no seal. Filed as Chapter 92 at EE 664
(2026-11-25; the epoch computed from the formula at
stamping, never remembered).

## The filing

Cluster AY EXTENDED — its tenth paper: THE PAIRED
EXAMINATION: THE PHYSICAL WORLD IN TWO SOLUTIONS.
PIQA meets the country's founding test — a fixed
table of problems and verdicts published as data —
at the smallest scale the country holds: a goal in
plain words and two finished solutions, exactly one
correct (1.2.882), over sixteen thousand training
pairs of everyday physical tasks. Seven concepts
(1.2.882-1.2.888): the paired examination · the
trick solution · the adversarial filter · reporting
bias · the matched surface · the pivot word · the
convenience choice. No foundation laid; no held
concept revised (1.2.875's breadth examination and
1.2.881's contamination audit linked from the new
scrolls as contrasts, not revised).

Cluster call, on the record at 92.2.2: residence in
AY, made on the country's own definition — the
deliverable is a fixed table published as data. The
infrastructure founding, deferred at Chapter 83 and
declined at Chapters 84, 88, 89, 90 and 91, was
reweighed under Chapter 84's restated condition — a
work whose center of mass is apparatus itself, no
table of its own — and declined a seventh time:
this work ships an annotation pipeline and a
filter, but both exist to build the table and are
discarded with the construction; the center of mass
is the table entire.

Cluster J weighed a twenty-first time and not
joined. Three candidate spendings, each missing at
a clause of the standing condition (62.2.2,
68.2.2): the pair-scoring softmax consults no
reference at all — the examined's own two scores,
computed independently against the goal, compared
at grading after the run; the adversarial filter's
verdicts are spent at construction, before any
judged computation exists — Chapter 89's
before-the-run form, held again; and the human
majority vote is the key itself, standing outside
every judged run. The weighing testifies on Q288
as narrowed at Chapter 84 — the boundary holds at
the locus even when the verdicts are spent by the
table's own builders before the first examined
arrives — and Q323's shape is untouched. 1.2.716
remains J's only resident.

Questions opened: Q331 (the token question — the
statistics section's 3.7M against the derivable
806,400), Q332 (the convenience question — how
much of the key is preference), Q333 (the filter's
blindness — difficulty as one model's portrait),
Q334 (the relations question — the pivot spread as
representation deficit or as the pair-scorer's
artifact). Three stated machines (92.1.2): the
pair-scoring machine, the annotation machine, the
AFLite machine — 278 held (241 stated, 37
inferred).

## House check (92.1.3)

Twenty-three declarations under the harness
(p074.check), 23 PASS; twenty-four hand checks
(verify_tables.py), 24 PASS. Table 1 closes
entire: random 50.0/50.0; majority 50.5/50.4; GPT
124M 70.9/69.2; BERT 340M 67.1/66.8, worst of three
on both splits as the text says; RoBERTa 355M
79.2/77.1; human 94.9 validation, test cell empty.
The prose closes at rounding grain: the abstract's
95/~77 are 94.9/77.1; the 8pt gain is 7.9 on test;
roughly 18 points short is 17.8. Vocabulary uniques
sum to 12,241. Pivot accuracies as printed: water
75, spoon 90, freeze 66. Three designed negatives,
all standing: (1) the caption's 'roughly 20
absolute points' — the largest printable gap is
17.8, and that only across splits (human validation
94.9 against RoBERTa test 77.1); the same-split
validation gap is 15.7; overshoot 2.2. (2) 'Over
3.7 million lexical tokens in the training data'
against the work's own averages — 7.8 + 21.3 + 21.3
= 50.4 words a pair, x 16,000 = 806,400; the claim
exceeds the derivable total by 2,893,600, a factor
of 4.59. (3) 'Twice the number of parameters'
(RoBERTa against GPT) is 355/124 = 2.86 on the
printed sizes. Caveats at 92.1.4: splits printed as
round numbers only; the human score measured on
development data by majority vote; reported scores
best-of-search over unstable fine-tuning; the key's
own error rate unmeasured, some scored mistakes
admittedly correct.

## Author check #82 (92.1.6)

NO EVIDENCE on all four legs. (1) Held text scanned
entire (41,051 characters): all nine charter terms
zero. (2) Built tracker scanned for all five full
names: zero each; at word boundary Bisk, Zellers
and Choi also zero (the raw 'Choi' strings are
'Choice' and 'Choir'); Gao thirty-eight standings,
all Leo Gao of Paper 065 and the harness bylines,
another person entire. (3) Twitter archive: no
name, no 'piqa', no 'physical commonsense', no
'physical interaction'. (4) Two web searches: the
authors with the work (surfaces the paper, its
arXiv record, the AAAI proceedings entry, author
pages) and the authors with phext/exocortex/
mirrorborn (no tie). All five authors new to the
book; novelty per author True +1, False +0,
Unknown +11, Fiction +0, vectors drawn fresh at
1.5.6. Researchers after: 453 named across 74
papers.

## Proof legs

Pre-registered split (written before Phase A,
itemized per scroll, summary recomputed from the
itemization): sixteen additions (7 concepts
attributed; 92.1.1, 92.1.2, 92.1.4, 92.2.1, 92.2.2,
92.3.1 attributed; 92.1.5 open; 92.1.3 and 92.1.6
verified override); no revisions, no transitions —
landed EXACT, the fourteenth consecutive landing:
final registry 2,043 entries; True 624 (stipulation
454, verified 170); Unknown 1,410 (attributed
1,284, open 64, synthesis 60, estimate 2); False 2;
Fiction 7. Concepts 888. NI 7/888 = 0.0079.

TLUF solver (ni-knight), in the house's order —
extraction -> regen -> final build -> TLUF: check
ACCURATE / assumptions: none; preserve ACCURATE /
assumptions: none — 16 additions, 0 legal
transitions, 2,027 unchanged. Paragraph rule:
42/42 markers, on the Phase A build and again on
the final build.

Phextura: conversion of the final post-regen build
(2,143 scrolls, body 2,043, bibentries 91, questions
94 keyed, none missing); base sync vs the
post-restructure-41 conversion CLEAN (0/0/0 — the
live shadow verified against the direct conversion
before the transaction was derived); native
transaction 16 inserts + 13 replaces, 0 removes;
compared_same 2,141, compared_diff []; 9 keys
minted, 1 bibliography insert; NI from the
transaction log == canonical 7/888; shadow advanced
BEFORE validating; validate.py GREEN against this
pass's own conversion report (content_accounted
2,043, content_bad [], char accounting exact at
233,436 on the first run, L1 0 dangling, L2 0
failed, warrant targets clean, checksum verified).

Mastery: entry 67 published to wbic16/agi@exo via
push_tree.py ONLY — commit b3d4f9fdc3f1407d69dd
0297b2b6a6d8d12dacbe, parented on Paper 073's
089ad102; remote blob verified byte-identical
(git blob sha 97365de5…, 587,664 B). A correction
commit followed (99a3326e444f31ef0598b0d09452f53
e4d3adb47; blob d54159b7…, 587,687 B, verified) —
see owned slips.

Final build: 2,043 scrolls, 4,641,920 B, sha256
a9feb7b4364d84524ec96808665e17fab255f60949765cbc
11ca3b057c4b5558 (the first final build, sha256
9832a963…, was superseded by the correction run;
both builds' proof legs stand in the pass's run
records).

## Cost profile

Fetches/searches: the paper's arXiv HTML fetched
once and held (128,765 B; extracted text 41,051
chars); two web searches (author check leg 4); no
other fetches — the queue, the predecessor chapter
and all machinery read from held files. Census: 93
distinct numeric literals; section map empty on
this dialect (backlog #3). Declarations vs hand
work: 23 harness declarations (p074.check) + 24
hand checks (verify_tables.py) + the author scan's
three local legs by script. Fallbacks exercised:
refs (the pre-processor's leg returned 0 on the
unnumbered author–year bibliography — backlog #1,
tenth meeting; the named fallback, written fresh
for this dialect of LaTeXML citation heads, some
wrapping two lines, classified all 35 references:
1 in-queue exact at rank 39, 1 probable at rank 41
hand-verified TRUE entire — same first author,
year, title head; the queue title's venue suffix
held the overlap under the 0.6 gate, the shape met
and verified at Papers 073 and 074 both — 33 new,
would-be ranks 625-657); frontier (same fallback
run); tables (the arm kept Table 1 with its scores
and dropped the model-name column — backlog #5 —
names read against the held text; the other two
tables are figure layouts with empty cells). Phase
A arithmetic source: extractor + moat-prep arith
on ni-knight; split result as above. RAM estimate
for the pass's dispatched legs: under 1 GB local
text work; the node legs (moat-prep, TLUF) run in
the binaries' standing footprints on ni-knight.

Owned slips inside the pass, all caught and
recorded, none smoothed: (1) the first harness run
died on an SSH ProxyCommand quoting bug in the
pass's own runner script — no file reached the
node, checkfile_run.txt stood empty; the recovery
pass verified state first-hand (snapshot and held
text hashes exact) and re-ran with direct ssh
invocations, 23/23 PASS. (2) The first drafts of
92.3.1 and of the mastery entry said the queue
record 'carried the title alone'; the record in
fact carried title, byline and year, its arXiv ID
null. Caught at the queue-marking step against the
record itself, the clause was corrected in both
places and the whole chain re-run on the corrected
text — builder restored from its pre-pass snapshot,
integration, both extractions, regen, paragraph
rule, TLUF, phextura conversion/replay/validation
and the mastery build — with a second mastery
commit carrying the correction; every leg
re-verified green before the pass closed. (3) The
first phextura replay of the correction run diffed
against the already-advanced shadow (the pass's
own first advance) and produced a nonsense
one-replace transaction; it was discarded entire,
the shadow restored from the restructure-41 replay
output, and the replay re-run from the correct
entering state — base sync CLEAN, transaction
16/13 as designed. Steps: snapshot -> prep ->
census -> author scan legs 1-3 -> refs/frontier
fallbacks -> hand check -> harness -> author leg 4
-> pre-registration -> drafting -> integration (17
anchored edits + concepts insert + chapter insert)
-> Phase A extraction -> paragraph rule ->
extraction re-point -> regen -> final build ->
paragraph rule -> TLUF -> phextura conversion ->
replay -> shadow advance -> validation -> mastery
-> correction cycle (2)-(3) -> queue -> tasks ->
this distillation.

What surprised the pass: the work's most-quoted
number is the one it never measured. PIQA's human
score — the 95 percent every later paper cites
against its models — stands on validation data
only, by majority vote, and the test cell beside
it is simply empty: the famous gap between humans
and machines on this table crosses splits, and its
caption then rounds the crossing up to 'roughly
20'. And the quieter surprise, filed as Q334: the
era's standard scorer for this table never compares
the two solutions — it prices each against the goal
alone and subtracts. The pair is the examination's
unit, but nothing inside the machine ever sees a
pair; the comparison the whole dataset is built
around happens only in the softmax, after both
answers have already been judged in isolation.
