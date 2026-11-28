# Paper 070 — distillation (leg 31 of the network walk)

Mark Chen, Jerry Tworek, Heewoo Jun, Qiming Yuan,
Henrique Ponde de Oliveira Pinto, Jared Kaplan, Harri
Edwards, Yuri Burda, Nicholas Joseph, Greg Brockman,
Alex Ray, Raul Puri, Gretchen Krueger, Michael Petrov,
Heidy Khlaaf, Girish Sastry, Pamela Mishkin, Brooke
Chan, Scott Gray, Nick Ryder, Mikhail Pavlov, Alethea
Power, Lukasz Kaiser, Mohammad Bavarian, Clemens
Winter, Philippe Tillet, Felipe Petroski Such, Dave
Cummings, Matthias Plappert, Fotios Chantzis, Elizabeth
Barnes, Ariel Herbert-Voss, William Hebgen Guss, Alex
Nichol, Alex Paino, Nikolas Tezak, Jie Tang, Igor
Babuschkin, Suchir Balaji, Shantanu Jain, William
Saunders, Christopher Hesse, Andrew N. Carr, Jan Leike,
Josh Achiam, Vedant Misra, Evan Morikawa, Alec Radford,
Matthew Knight, Miles Brundage, Mira Murati, Katie
Mayer, Peter Welinder, Bob McGrew, Dario Amodei, Sam
McCandlish, Ilya Sutskever & Wojciech Zaremba,
'Evaluating Large Language Models Trained on Code',
arXiv:2107.03374v2 (v1 submitted 2021-07-07; v2 revised
2021-07-14 = version of record) — queue rank 34, cited
by Chapter 56. The queue record carried the identifier
and the citing chapter alone; title, byline and version
stand completed at the marking. NETWORK stratum,
NON-SAMPLE, no seal. Filed as Chapter 88.

## The filing

Cluster AY EXTENDED — its sixth paper. The extension is
made on the country's own definition, as the five
before it were: benchmark artifacts filed at the level
of the artifact. This work's deliverable is the base
table of the country's fifth resident — the HumanEval
that Chapter 84 audited in its deepened form — so the
walk files the founding after the audit, as it filed
the contrast line's founding at Chapter 85 and
guidance's at Chapter 86. The infrastructure founding,
deferred at Chapter 83 and declined at Chapter 84, was
reweighed under its restated condition (a work whose
center of mass is apparatus itself, no table of its
own) and declined a third time: this work has a table,
and its sandbox is the table's execution room, filed as
provenance and anatomy under Chapter 84's rule; the
condition stands restated unchanged. AX weighed and
held apart (code is the examination's material, not the
work's substance); AZ, AT, AV, AU held apart.

Seven concepts 1.2.854–1.2.860: the executed verdict
(correctness by running the candidate against unit
tests, displacing the match verdicts — 1.2.700's
equality and BLEU — argued from the space of equivalent
programs and the work's own BLEU overlap finding);
pass@k (the any-of-k measure and its unbiased
estimator, the naive plug-in's bias as its named trap);
the hand-written examination (164 problems, avg 7.7
tests, written by hand because the training corpus
already holds the wild's problem sets — authorship as
the anti-contamination defense); the sandbox (the
verdict's execution room: gVisor boundary, eBPF
firewall, four stated refusals); the oracle-free choice
(mean log-probability ranking at 44.5% against the
oracle's 77.5% — the 33-point price of choosing without
the verdict); the chain decay (each chained clause of a
specification dividing the pass rate by roughly two to
three); the withheld capability (misalignment
operationalized as capable-of-X-but-does-otherwise, the
buggy-context gap growing with model size). No
foundation laid. NO HELD CONCEPT REVISED — the audit of
Chapter 84 read this table's descendant faithfully
enough that the ancestor moves nothing. Questions
Q315–Q318: the oracle gap question; the chain question;
the withheld-capability question; the hand question.
Three stated machines (the HumanEval grading machine;
the continuous-integration tracing machine; the
self-filtering machine) → 266 held (229 stated, 37
inferred).

Cluster J weighed a 17th time and NOT joined. Three
verdict-spendings weighed: the grading verdict — a
reference as distinct as a reference can be, spent in
the sandbox after the judged computation ends, the
Chapter 84 shape, locus absent; pass@k's oracle
reading — an oracle in the counting is not a mechanism
in the run; and the self-filter, the nearest
loop-closing since the crossing: the model's own
samples judged by the tests, the verdict really spent —
on the curriculum the next model trains on, one stage
up and one run later. The locus clause as narrowed at
Chapter 84 is a clause about the judged computation;
around is not inside. The weighing testifies on Q288 as
narrowed. 1.2.716 remains J's only resident.

RESTRUCTURING FALLS DUE with this filing: 860 canonical
concepts reach the line Pass #39 set (Paper 075 or 860
concepts). The filing files and stops; Pass #40 stands
for its own briefed pass, as the crossing at Paper 067
stood for Pass #39.

## House check (88.1.3, True/verified)

Five declarations through the house pre-processor's
check harness, five pass — the five tables' shapes only
(row counts 1, 15, 9, 3, 5, agreeing with the held
HTML's own counts entire): the tables arm emptied every
cell on this dialect, so the numerics ran as named hand
work (verify_tables.py), twenty-eight checks,
twenty-three pass, five designed negatives — filed as
caveats at 88.1.4. (1) The abstract's and introduction's
GPT-J figure, 11.4%, matches neither Table 1's 11.62
nor §3.4's rounding of it, 11.6 — the most-quoted
sentence of the paper understates the strongest outside
model in the comparison the abstract exists to make.
(2) The abstract's 70.2% at 100 samples matches no
printed cell (Table 1's Codex-12B pass@100 = 72.31;
Figure 1's test-selected = 77.5 for Codex-S); provenance
unstated. (3) §3.4's equivalences are coarse where its
parameter ratios are exact: GPT-Neo-2.7B stands 1.81
points under Codex-85M at pass@1, GPT-J 1.55 under
Codex-300M, TabNine 0.58 over Codex-12M. (4) §3.4's
GPT-Neo pass@100 '21.3%' truncates Table 1's 21.37.
(5) HumanEval changes size: 164 problems in §2.2, 158
in Appendix E, six unaccounted, no subset named.
Positives: Table 1 monotone in k on all thirteen rows
and the Codex ladder strictly increasing in size at
every k; the prose's roundings exact where they are
roundings (28.81 as 28.8; 13.17 as 13.2; 2.58/7.59 as
2.6/7.6); Table 2's raw rows monotone on all three
tiers, its filtered pass@1 (22.78) above its raw
pass@100 (20.20) on Introductory; all eighteen
timeout-inclusive brackets at or above their plain
cells; Figure 1's caption and §1 in exact agreement
(37.7 / 44.5 / 77.5); and the pass@k estimator of
equation (1), implemented as Figure 3 prints it and
re-run in simulation (seed 20211107; n = 200; 4,000
draws per regime): unbiased within ±0.0035 at (p, k) =
(0.05, 10), (0.10, 10), (0.01, 100), (0.02, 100), while
the naive plug-in underestimates in every regime, by
−0.0905 at p = 0.01, k = 100 — Appendix A's claim
recomputed, not quoted. (An earlier run at saturating
regimes showed the bias vanish at the ceiling — a
test-design artifact, parameters corrected and re-run
clean; recorded in the check file.) Counting closes:
164 × 7.7 = 1,262.8 implied tests; the data filter's
cut 179 GB → 159 GB = 11.2%; APPS split 5,000 + 5,000;
§5's '1640 problems' are 1,640 samples — arithmetic
passes, wording carried as smaller print. Table 3's
Codex-S-12B 32.2 against §1's 37.7 reconciled by stated
settings (T = 0.8 against the pass@1 optimum T* = 0),
recorded as reconciled. Attributed (no model run from
this desk): every pass rate behind the tables, the
scaling law's exponent, the temperature optima, the
Codex-S margins, the tokenizer saving. One owned slip
in the harness leg: the first run declared table index
3 at four rows from a miscount of the extraction JSON
and FAILed; the extraction and the HTML both carry
three; the declaration was corrected, its comment
rewritten, and the re-run stands 5/5 — recorded in
checkfile_run.txt.

Author check #78 (88.1.6, True/verified): NO EVIDENCE
on all four legs. Held text: all nine charter terms
zero (162,686 chars). Tracker: all fifty-eight full
names zero — every author new to the book, the largest
byline it has taken in. Twitter archive (export of
2026-11-21, searched entire as data): eight names occur
— Jerry Tworek 1, Greg Brockman 11, Alex Paino 2, Miles
Brundage 5, Mira Murati 4, Dario Amodei 6, Ilya
Sutskever 2, Wojciech Zaremba 1 — every sampled context
a user-mention record or quoted public discourse about
public figures, none a tie to Will or his work; 'codex'
1,108 and 'copilot' 64 in their public senses; the
other fifty names zero. Web searched twice — the first
surfaces the paper and its afterlife; the second
nothing tying any author to phext. Researchers after:
427 named, 388 across 70 papers; six companies
unchanged.

## Proof legs

Pre-registered split: the itemized prediction — sixteen
additions with per-scroll statuses (7 concepts
Unknown/attributed + Chapter 88's nine: 88.1.1
attributed, 88.1.2 attributed, 88.1.3 verified
override, 88.1.4 attributed, 88.1.5 open, 88.1.6
verified override, 88.2.1 attributed, 88.2.2 attributed,
88.3.1 attributed); no revisions — landed EXACT, the
tenth consecutive landing: final registry 1,979
entries; True 616 (stipulation 454, verified 162);
Unknown 1,354 (attributed 1,232, open 60, synthesis 60,
estimate 2); False 2; Fiction 7. Concepts 860. NI
7/860 = 0.0081. Recorded plainly: the pre-registration's
summary line carried its attributed component as 1,233,
one point high against its own itemization (which sums
to 1,232) and against its own Unknown total
(1,233 + 60 + 60 + 2 = 1,355 ≠ 1,354); the realized
registry matches the itemization in every component.
The slip is in the summary arithmetic, not the
prediction, and it is recorded rather than smoothed
over.

TLUF solver (ni-knight): check ACCURATE / assumptions:
none; preserve ACCURATE / assumptions: none — 16
additions, 0 legal transitions, 1,963 unchanged.
Paragraph rule: 43/43 markers, on the Phase A build and
again on the final build.

Phextura: conversion of the final post-regen build
(2,075 scrolls, body 1,979, bibentries 87, questions
94/94 keyed); base sync vs the post-069 conversion
CLEAN (0/0/0); native transaction 16 inserts + 13
replaces, 0 removes; compared_same 2,073,
compared_diff []; 9 keys minted, 1 bibliography insert;
NI from the transaction log == canonical 7/860 =
0.00813953488372093 exactly. Shadow advanced BEFORE
validating (research.phextura == replay output;
snapshot research-post070.phextura.shadow). validate.py
GREEN against this pass's own conversion report
(conversion-report-post070.json): content_bad [], char
accounting exact (224,124), L1 20,963 refs 0 dangling,
L2 894 refs 0 failed, warrant edges clean (stipulation
454, measurement 2), checksum verified. No false start:
the validator was pointed at this pass's report from
the first run (leg 29's lesson, applied).

Mastery entry 63 published via push_tree.py ONLY to
wbic16/agi@exo: commit
3b0d48da48657b4bd0bc022f032f65d2a8b3d706, parent
cafcf003 (Paper 069's commit); remote blob verified
byte-identical by git blob SHA —
c850a1f02851e47f2ecbd18bc50a9595d137d414, 554,248 B.
push_file.py never used.

Queue rank 34 marked filed in place (624 lines
preserved; title and authors completed at the marking —
the record had carried neither; version 'v2', filed_as
'Paper 070, Chapter 88'). Tasks note appended to
26.7.9/9.12.20/17.6.9 (37 notes); tasks.phext CURRENT
(sha256 bcfa9f5a…).

Final research.phext: 1,979 scrolls, 4,449,884 B,
sha256
e6dd795f19782c9d57ff04f983889c77a2a64041007aa9a387343a5f084e97bc.
Entry snapshot p070/before.phext verified at sha256
3c0656dc16c78a43cd73b6ed12278c709a0b6f4c540999f9c6c77a4f9ad5a5ce.

## Cost profile

Fetches: arXiv API record ×1 (returned empty — the
standing failure, as at leg 30; the abs page answered
via text fetch), arXiv HTML ×1, web searches ×2 (author
check). Single-threaded, ≥3 s between fetches, held
text reused throughout. Held text: 162,686 chars
(paper.txt, sha256 48eaa07b…; paper.html 1,189,807 B,
sha256 8d80a7f1…). Census (moat-prep): 378 distinct
numeric literals; section map clean. References:
moat-prep refs leg returned 0 (backlog #1, unnumbered
author–year bibliography — sixth meeting) → named
fallbacks (extract_refs_fallback.py /
frontier_fallback.py, adapted fresh from the leg
before): 123 references; frontier 1 in-queue (rank 40,
Dehghani et al. 2019, Universal Transformers, standing
queued), 2 probable BOTH hand-verified and rejected as
surname collisions (Brown et al. 2020, the GPT-3
report, arXiv:2005.14165, against rank 293's R. Brown
1961; Gao et al. 2020, The Pile, against rank 29's Gao
— the harness work, filed as Paper 065), 122 new
(would-be ranks 625–746). A suspected parse defect —
bibliography heads carrying a non-breaking space in
'et al.' — was investigated mid-pass and cleared: the
head at the Hendrycks entry parses, its key carried by
its arXiv identifier (2105.09938, the APPS paper, new at
would-be rank 673); the frontier accounting stands as
first computed. House check: 5 harness declarations +
verify_tables.py hand work (28 checks); the tables arm
extracted five tables and emptied every cell on this
dialect (backlog #5, its emptiest form), so the
numerics ran as named hand work and are recorded as
hand work at 88.1.3. Fallbacks exercised: refs,
frontier, tables (hand). Phase A arithmetic: extractor
+ moat-prep arith on ni-knight; split result as above.
Steps: snapshot → census → checks → drafting →
pre-registration → integration (17 anchored edits +
concepts insert + chapter insert, every anchor
count-asserted unique; three anchor repairs in flight
before any write — the AY tail's wording read from the
file, not memory; the machines tail colliding with
Chapter 87's own scroll and re-anchored on its whole
block; the researchers tail's wrap differing between
the predecessor's text file and the builder) → Phase A
extraction → regen → final build → paragraph rule →
TLUF → phextura conversion → replay → shadow advance →
validation → mastery → queue → tasks → this
distillation.

What surprised the pass: the founding of the
examination country arrived last — after its grader,
after its audit — and it is the abstract, the two
sentences of this paper the world quotes most, that
fail against its own tables: the GPT-J figure matches
neither of the paper's own printings, and the 70.2%
sampling headline matches no cell the paper prints at
all. The machinery underneath both sentences, re-run
from nothing in this pass, is exact. And the J
weighing found the loop the walk has been refusing for
seventeen papers finally closed — one stage too high:
a model whose samples are judged, whose judged samples
become the next model's schooling. The verdict is
spent, the loop is real, and it closes around the
computation rather than inside it — the boundary the
book drew at Chapter 84 turns out to be the difference
between a judge and a teacher.
