# Paper 067 — distillation (leg 28 of the network walk)

Li, Holtzman, Fried, Liang, Eisner, Hashimoto, Zettlemoyer &
Lewis, 'Contrastive Decoding: Open-ended Text Generation as
Optimization', arXiv:2210.15097v2 (submitted 2022-10-27, last
revised 2023-07-10; ACL 2023, Proceedings vol. 1 pp.
12286–12312) — queue rank 31, cited by Chapter 56. NETWORK
stratum, NON-SAMPLE, no seal. Filed as Chapter 85.

## The filing

Cluster AT EXTENDED through the contrast line — its 19th
paper, the line's eighth chapter filing, and the founding
shape's first filing in its own right. The contrast
sub-country named at 79.2.2 counted CD's two models among its
shapes before the paper was held; the shapes stand at seven
and this filing makes the counted shape resident.

THE CHAPTER'S FIRST FINDING IS A CORRECTION TO THE BOOK.
Held concept 1.2.525, imported at Paper 038 from a
descendant's lineage statement, gives the weighted form
z′ = z_s + w(z_s − z_w). The founding paper's rule is the
UNWEIGHTED log-ratio (weight exactly 1) maximized by beam
search subject to the plausibility constraint (V_head,
α = 0.1); it has no strength parameter — its knobs are α and
the amateur's temperature τ. The w-form is the descendants'
generalization (the Chapter 81 namesake's abstract itself
describes the ancestor's method as "a weighted difference in
likelihood"). 1.2.525 revised in place, dated and sourced to
Paper 067; what the held scroll had right — the alignment
requirement, the kin list — preserved.

Eight concepts 1.2.836–1.2.843: the plausibility constraint;
the amateur; the failure-mode mirror; distinguishability
(Appendix C's PMI identity — the book filed it at Ch 79 for
CAD; the ancestor proved it in 2022, and MMI/max-prob/n-gram
blocking fall out as special cases); the trained amateur
(beamprefix — the ancestor's own bridge to the one-model
shapes, a small model prefix-tuned on the expert's own
beam-search degeneration); the scale-gap law; the
less-informed listener (§4's pragmatic reading); the
likelihood trap. No foundation (the math bottoms out at held
log-probability and PMI, 1.3.377). Questions Q303–Q306: the
constraint question; the trained-amateur question; the
distinguishability question; the rhyme question (the
ancestor's own summarization boundary). Three stated
machines → 259 held (222 stated, 37 inferred).

Cluster J weighed a 14th time and NOT joined — the first
weighing since the crossing to hold two clauses entire
(distinct reference: a second model; spending inside the
judged computation: the score is the search objective), and
still no verdict OF the judged object: the score ranks the
object's own candidates by the pair's difference. The
weighing testifies on Q288 as narrowed at Ch 84 (locus
necessary, not sufficient). 1.2.716 remains J's only
resident.

RESTRUCTURE TRIGGER REACHED: 843 concepts cross the 840 line
set by Pass #38. The paper is filed; the pass STOPPED before
any restructure, per the brief. Next paper trigger: Paper
070.

## House check (85.1.3, True/verified)

17 declarations through the harness, 17 PASS (the four
headline ratios as sums of Table 2's per-row ratios —
15.84/38.61/8.55/21.32 against 15.6/38.4/8.4/21.0, i.e.
means 2.64/6.43/1.42/3.55 against printed 2.6/6.4/1.4/3.5;
nine tables-count; four tables-contains) + 10 hand checks,
10 PASS (diversity identity over Tables 7–9: 57 rows, worst
deviation 0.0050; Table 1's CD rows == appendix rows 18/18;
Table 10's full-CD row == its search row; Appendix A
rankings as claimed; NetMessage ln ratio 10.532 inside the
printed envelope [10.29, 10.75]; Appendix C's PMI identity
exact to 1.78e-15 over 2,000 draws, argmax coincident over
500; Table 2's 24 triples sum to 1 within 0.002; Table 18's
reprint faithful; the wage verified as a negative).

Caveats (85.1.4): Table 10's Context Ablation and V_head
Ablation rows are identical in all 9 cells, and its V_head
row (MAUVE 0.93) contradicts Table 4's CD(−V_head) collapse
(MAUVE 0.01, PPL 2×10⁵) — the appendix's V_head ablation was
never printed from its own run. Appendix G's $18/hr follows
from neither printed time ($19.29 at 14 min; $13.50 at the
assigned 20). Appendix H's cross-family claim (0.93, "better
than GPT-2 XL's CD") names no domain; GPT-2 XL's CD MAUVE is
0.94/0.92/0.94 by domain. Table 1's caption names three
scales, its body prints two (6.7B in Appendix I). §7.2's τ
interval printed two ways ([0.5, 1.5] text vs [0.5, 1.0]
caption/appendix).

Author check #75 (85.1.6, True/verified): NO EVIDENCE on all
four legs. Researchers 365 named, 326 across 67 papers; six
new, Zettlemoyer returning (2nd), Lewis returning (3rd).
Per-author: True +1, Unknown +12.

## Proof legs

Pre-registered split EXACT — seventh consecutive landing:
additions 17; final registry 1,933 entries; True 608
(stipulation 452, verified 156); Unknown 1,316 (attributed
1,197, open 57, synthesis 60, estimate 2); False 2; Fiction
7. Concepts 843. NI (8 + 0.5)/843 = 0.0101.

TLUF solver (ni-knight): check ACCURATE / assumptions: none;
preserve ACCURATE / assumptions: none — 17 additions, 0
legal transitions, 1,916 unchanged (the 1.2.525 revision
inside unchanged). Paragraph rule: 48/48 markers.

Phextura: conversion of the final post-regen build; base
sync vs the post-066 conversion CLEAN (0/0/0); native
transaction 17 inserts + 14 replaces (concept class: 8
inserts + the 1.2.525 replace); compared_diff []; 10 keys
minted, 1 bibliography insert; NI from the transaction log
== canonical (8 + 0.5)/843 exactly. Shadow advanced BEFORE
validating (research.phextura == replay output, sha256
79f87dd6…). validate.py GREEN: 2,026 scrolls, content_bad
[], char accounting exact (217,008), L1 20,333 refs 0
dangling, L2 859 refs 0 failed, warrant edges clean,
checksum verified.

Mastery entry 60 published via push_tree.py ONLY to
wbic16/agi@exo: commit
50dfe4fd7142dd8661a1d6fd5b9db0cfb946a1bb, parent bcd2ea47
(Paper 066's commit); remote blob verified — a225f73e,
531,955 B, identical to local. push_file.py never used.

Queue rank 31 marked filed in place (624 lines preserved,
exactly 1 line changed; arxiv_id "2210.15097", version "v2",
filed_as "Paper 067, Chapter 85"). Tasks note appended to
26.7.9/9.12.20/17.6.9 (33 notes, incl. instrument finding #7
for the 23.5.7 backlog); tasks.phext CURRENT (sha256
d12fe523…).

Final research.phext: 1,933 scrolls, 4,300,135 B, sha256
1bd4b5ff873b09878ff38fffe8dea1e8155b2a4bbb7317dfb6aa994772843f55.

## Cost profile

Fetches: arXiv API ×3 (record + two searches, one correcting
a wrong first identification — 2210.15030 is a different
paper), arXiv abs ×1, arXiv HTML ×1, web searches ×2 (author
check). Single-threaded, held text reused throughout. Held
text: 100,015 chars (paper.txt 100,732 B, sha256 db6dd867…;
paper.html 365,394 B, sha256 ae46fae3…). Census: 528
distinct numeric literals; 29 references by named fallback
(moat-prep refs returned 0 — backlog #1); frontier by named
fallback (0 in-queue, 2 probable both hand-rejected as
surname collisions, 29 new). House check: 17 harness
declarations + ~120 hand-scripted check lines
(verify_tables.py) — the four ratio declarations needed two
form corrections (parentheses, then unspaced operators —
the grammar tokenizes on whitespace and admits no grouping;
recorded as backlog finding #7). Fallbacks exercised: refs,
frontier. Tables arm native (25 tables; merged-cell shifts
in four, read against the text). Phase A arithmetic:
extractor + moat-prep arith; split result EXACT (see
above). One process slip, owned: the chapter scroll was
first drafted in the wrong headed form; the paragraph
rule's chapter-heading marker caught it before Phase A
closed; builder restored from the pre-pass copy and
integration re-run clean (all 20 anchored operations
re-landed, every anchor count-asserted unique).
