# Paper 073 — distillation (leg 34 of the network walk)

Dan Hendrycks, Collin Burns, Steven Basart, Andy Zou,
Mantas Mazeika, Dawn Song & Jacob Steinhardt, 'Measuring
Massive Multitask Language Understanding',
arXiv:2009.03300v3 (v1 submitted 2020-09-07; v2
2020-09-21; v3 revised 2021-01-12 — the version of
record; published at ICLR 2021). Queue rank 37, cited by
Chapter 56. NETWORK stratum, NON-SAMPLE, no seal. Filed
as Chapter 91 at EE 661 (2026-11-25; the epoch computed
from the formula at stamping, never remembered).

## The filing

Cluster AY EXTENDED — its ninth paper: THE BREADTH
EXAMINATION: THE WHOLE CURRICULUM IN ONE TABLE. MMLU
meets the country's founding test entire — a fixed table
of problems and verdicts published as data — at the
largest breadth the country holds: fifty-seven subjects
in one instrument (1.2.875), where the residents before
it were single domains, and administered as a
pretraining examination (1.2.876) — never trained on,
read zero-shot and few-shot, so the scores census what
pretraining put in. Seven concepts (1.2.875-1.2.881):
the breadth examination · the pretraining examination ·
the lopsided profile · the chance floor · the expert
line · the unknowing examined · the contamination
audit. No foundation laid; no held concept revised
(1.2.826's decontamination pass and 1.2.4's capability
profile linked from the new scrolls, not revised).
Questions Q327-Q330. Three stated machines -> 275 held
(238 stated, 37 inferred). The infrastructure founding
was weighed under Chapter 84's restated condition and
declined a SIXTH time: the work ships a dataset and
code, but its center of mass is the table entire, and
its apparatus is a prompt template and an argmax over
four tokens; the condition is not met.

Cluster J weighed a twentieth time, NOT joined — four
candidate spendings of verdicts, each missing the
standing condition at a different clause. (1) The
scoring argmax: no reference consulted at all — the
examined's own label probabilities grade the examined,
spent at grading, after the run. (2) The few-shot
prompt: a reference in the room — five answered examples
of the subject precede every question — spent as
steering before the run, not as a verdict inside it;
77.2.2's line, held again. (3) The calibration reading
(1.2.880): the model's confidence compared against its
accuracy by the examiners, afterward, spent in no
computation at all. (4) The contamination audit
(1.2.881): the examined's memory consulted as reference,
its verdict spent on the table's own standing, not
inside any judged run. The weighing testifies on Q288
as narrowed at Chapter 84 — the boundary holds at the
locus even when the reference sits inside the prompt
and the verdict is the examined's own confidence — and
Q323's shape (spend the running verdict inside a
generation) is untouched by anything here. 1.2.716
remains J's only resident.

## House check (91.1.3)

Twenty-eight declarations through the harness: 27 PASS,
1 TENSION, 0 FAIL. The tension is tables-mean on
Table 1: the caption calls its averages weighted (by
per-subject question counts the work does not print),
and five of nine rows sit beyond rounding grain of the
unweighted mean — UnifiedQA off 0.35, GPT-3 X-Large
0.27, Medium 0.20, Large 0.12, Small 0.45 — all within
half a point; the averages are filed as printed and the
check says so rather than smoothing it. Twenty-four
hand checks (verify_tables.py), 24/24 PASS. The
counting closes: development 285 (5 x 57), validation
1,540, test 14,079; dev+val 1,825; the test mean exact
at 247 to a subject; the hundred-a-subject minimum
consistent (5,700 <= 14,079). Table 1 closes against
Appendix A.1 cell-for-cell for the three models both
print — fifteen numbers, RoBERTa, ALBERT and GPT-2.
Table 2 closes: fifty-seven tasks counted as
task/concepts/supercategory triples, its
supercategories STEM 19, Humanities 13, Social Sciences
12, Other 13, summing to fifty-seven. Appendix B
closes: example figures run 14 to 70, fifty-seven, one
to a task. The bibliography counts to thirty-two
references. The abstract's margin closes: 43.9 - 25.0 =
18.9, the 'almost 20 percentage points' of the text.
The few-shot models up to 13B stand at chance as
claimed (25.9, 24.9, 26.0 against the 25.0 floor). The
designed negative stands as the check's sharpest
finding: the work prints that it collected 15,908
questions in total, and its own splits sum to 15,904 —
four questions in the total and nowhere else, never
reconciled. Caveats at 91.1.4: the total; the weighted
averages beyond exact recomputation; the per-task
accuracies standing entire only as Figure 6's plot,
the text naming only the extremes; the expert line a
construction (95th-percentile sitters plus educated
guesses); the sizes the work's own labels (smallest
GPT-3 printed at 2.7B; GPT-2 at 1,558 million in the
appendix, 1.5 billion in the body); the calibration
headline a maximum, its correlations running across
subjects; the audit's negative bounded to verbatim
memorization of the questions. One harness FAIL on the
first run was the pass's own unverified literal (a
present-declaration for the 48.9 sentence), corrected
against the held text and re-run clean — the standing
failure mode, owned.

## Author check #81 (91.1.6)

NO EVIDENCE on all four legs. Leg 1: all nine charter
terms zero in the held text (77,887 chars), and 'scroll'
and 'coordinate' zero each. Leg 2: six names occur
nowhere in the built tracker (Hendrycks, Burns, Basart,
Mazeika, Song, Steinhardt); Andy Zou occurs four times,
every occurrence a Paper 065 / Chapter 83 standing,
checked in full there as check #73. The surnames' other
hits are other people and other works — Hendrycks five
times, bibliography and queue mentions of his other
works (the MATH dataset, APPS); Song seven times, Yue
Song of Paper 042 and Yang Song of the diffusion
bylines, neither of them Dawn Song; the book's other
Zou is Yuexian Zou of Paper 039. Leg 3 (Twitter
archive): none of the seven names, and not the work's
title. Leg 4 (web x2): the first surfaces the paper,
its arXiv record, its ICLR 2021 notices and independent
summaries; the second ties no author to phext — its
hits are Will's own phext publicity, in which no author
appears. Zou was checked again in full at this filing;
his novelty vector is drawn in this chapter's
researchers entry — his Paper 065 balance drawn first
on the standing basis (True 0, Unknown 11 from Chapter
83's per-author deltas at 83.1.5) plus this filing's
increments carried whole -> True 1, False 0, Unknown
22, Fiction 0 — on Paper 072's precedent. (Paper 065's
twenty-three new authors received no NOVELTY SCORE
lines at 1.5.6 — verified by direct search of the
register — so the drawing happens at this filing, as
Paper 071's and Paper 072's drawings did.) Six authors
new. Researchers after: 448 named, 418 across 73
papers; six companies unchanged.

## Proof legs

Pre-registered split: the itemized prediction — sixteen
additions with per-scroll statuses (7 concepts
Unknown/attributed + Chapter 91's nine: 91.1.1
attributed, 91.1.2 attributed, 91.1.3 verified
override, 91.1.4 attributed, 91.1.5 open, 91.1.6
verified override, 91.2.1 attributed, 91.2.2
attributed, 91.3.1 attributed); no revisions — landed
EXACT, the thirteenth consecutive landing: final
registry 2,027 entries; True 622 (stipulation 454,
verified 168); Unknown 1,396 (attributed 1,271, open
63, synthesis 60, estimate 2); False 2; Fiction 7.
Concepts 881. NI 7/881 = 0.0079. The pre-registration's
summary was recomputed from its itemization before
Phase A.

TLUF solver (ni-knight): check ACCURATE / assumptions:
none; preserve ACCURATE / assumptions: none — 16
additions, 0 legal transitions, 2,011 unchanged. The
first invocation ran BEFORE the regen step, out of the
house's sequence, and printed NOT ACCURATE with the
sixteen totality violations (the new scrolls carrying
no entries in the phext's own Section 4 lists, which
the regen redraws); the sequence was re-run in order —
Phase A extraction -> regen -> final build -> paragraph
rule -> TLUF — and both legs then printed ACCURATE.
Recorded here as the sequence lesson it is: the proof
leg's verdict is a property of the whole sequence, not
of the final artifact alone. Paragraph rule: 43/43
markers, on the Phase A build and again on the final
build.

Phextura: conversion of the final post-regen build
(2,126 scrolls, body 2,027, bibentries 90, questions 94
keyed, none missing); base sync vs the post-072
conversion CLEAN (0/0/0 — the live shadow verified
against the direct conversion before the transaction
was derived); native transaction 16 inserts + 13
replaces, 0 removes; compared_same 2,124,
compared_diff []; 9 keys minted, 1 bibliography insert;
NI from the transaction log == canonical 7/881 =
0.007945516458569807 exactly. Shadow advanced BEFORE
validating (research.phextura == replay output, sha256
dce5258a...; snapshot research-post073.phextura.shadow).
validate.py GREEN against this pass's own conversion
report (conversion-report-post073.json) from the first
run: content_bad [], char accounting exact (231,072),
L1 21,607 refs 0 dangling, L2 907 refs 0 failed,
warrant edges clean (stipulation 454, citation 1,499,
measurement 2, fiction-device 7), checksum verified.

Mastery entry 66 published via push_tree.py ONLY to
wbic16/agi@exo: commit
089ad102467dadaf8ff215c55a9873d4a1171323, parent
06bbbb29f3fb507ca941e936328b5b5202ee50a1; remote blob
verified byte-identical — git blob sha
72af19ffbaacc475c9db8cbad50ef41190a55689, 579,187 B.
push_file.py never used.

Queue rank 37 marked filed in place (624 lines
preserved; the record had carried title, byline and
year with its arXiv ID null — '2009.03300', version
'v3' and filed_as 'Paper 073, Chapter 91' completed at
the marking). Filed ranks now 5-37 (33 of 624). Tasks
note appended to 26.7.9/9.12.20/17.6.9 (41 notes,
stamped EE 661 computed from the formula); tasks.phext
CURRENT (sha256 306f232f...).

Final research.phext: 2,027 scrolls, 4,593,941 B,
sha256
e5f418c32e76f44dd8c174984edf333abd65ef325bc3c2ba1d30997e40e2ec58.
Entry snapshot p073/before.phext verified at sha256
dc950c44218d781db9310ef7ea9a77e9c5b886b803f791a666437229a9a9c879
(the post-Paper-072 build, reproduced byte-for-byte by
the unedited builder at entry).

A restructuring FALLS DUE on this filing: 881 canonical
concepts cross the 880 line Pass #40 set. The pass
files and stops; Restructuring Pass #41 stands for its
own briefed pass. The next paper trigger stands at
Paper 080.

## Cost profile

Fetches: arXiv record + abs page + HTML v3 (held once,
reused throughout), web searches x2 (author check leg
4). Single-threaded, >=3 s between fetches. Held text:
228,585 B HTML (sha256 6d3c8591...), 77,887 chars
extracted text (sha256 00950f6d...). Census (moat-prep):
198 distinct numeric literals; section map clean (one
noise line, a references artifact). References:
moat-prep refs leg returned 0 (backlog #1, unnumbered
author-year bibliography — ninth meeting) -> named
fallbacks written fresh for this paper's dialect
(extract_refs_fallback.py / frontier_fallback.py): 32
references; frontier 3 in-queue (rank 38 PIQA by
surname+year+title, rank 42 ARC by its arXiv
identifier, rank 41 HellaSwag first flagged probable —
the queue record's title carries its venue suffix,
which held the token overlap under the 0.6 gate — and
hand-verified entire as a true match: same first
author, year and title head), 0 probable standing, 29
new (would-be ranks 625-653). House check: 28 harness
declarations (p073.check) + verify_tables.py hand work
(24 checks); the tables arm, on this dialect, kept
Table 1 entire with all its cells (backlog #5's other
face — the two recent legs' tables emptied) and Table 2
was read as text, its fifty-seven triples counted by
script. Fallbacks exercised: refs, frontier. Phase A
arithmetic source: extractor + moat-prep arith on
ni-knight; split result as above. Owned slips inside
the pass, all caught before they could file: the skim's
Table 1 cells and Appendix A.1 restatements were wrong
in several places, and the second designed negative it
suggested (a Table 1 / A.1 disagreement) does not exist
— the predecessor chapter's files and this paper's
extraction were read first-hand before drafting, and
the tables agree cell-for-cell; the integrate script's
researchers anchor missed on a line wrap ('naming for'
against the builder's 'naming\nfor') and was corrected
under its count assertion, after which all 17 anchored
edits and both structural inserts landed; and the TLUF
sequence slip recorded at the proof legs. Steps:
snapshot -> census -> checks -> drafting ->
pre-registration -> integration (17 anchored edits +
concepts insert + chapter insert) -> Phase A extraction
-> regen -> final build -> paragraph rule -> TLUF ->
phextura conversion -> replay -> shadow advance ->
validation -> mastery -> queue -> tasks -> this
distillation.

What surprised the pass: the arithmetic of the most
cited benchmark in the field does not close, and nobody
cares. MMLU's printed total claims 15,908 questions;
its own splits sum to 15,904; the four-question gap has
sat in the paper since 2021, through three versions and
tens of thousands of citations, and the work is none
the worse for it — the field took the table, not the
total. And inside the work, the inversion: College
Medicine answered better than Elementary Mathematics,
the advanced subjects above the elementary ones — a
profile no human student has ever had, filed in 2021
almost in passing, which reads now like the first clean
measurement of what it means to learn from text instead
of from a curriculum: frequency in the corpus standing
where sequence in a syllabus stands for us.
