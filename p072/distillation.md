# Paper 072 — distillation (leg 33 of the network walk)

Karl Cobbe, Vineet Kosaraju, Mohammad Bavarian, Mark Chen,
Heewoo Jun, Lukasz Kaiser, Matthias Plappert, Jerry Tworek,
Jacob Hilton, Reiichiro Nakano, Christopher Hesse & John
Schulman, 'Training Verifiers to Solve Math Word Problems',
arXiv:2110.14168v2 (submitted 2021-10-27; v2 revised
2021-11-18 — the version of record). Queue rank 36, cited
by Chapter 56. NETWORK stratum, NON-SAMPLE, no seal.
Filed as Chapter 90 at EE 658 (2026-11-25; the epoch
computed from the formula at stamping, never remembered).

## The filing

Cluster AY EXTENDED — its eighth paper: THE TRAINED JUDGE:
THE KEY THAT TEACHES A MODEL TO GRADE. GSM8K meets the
country's founding test entire — a fixed table of problems
and verdicts published as data — with a key of a new kind:
the verdicts are worked solutions, the reasoning published
with the answers (1.2.868). The work built on the table
files here entire, judge included, on the country's own
precedent (the grader of Chapter 83, the audits of Chapter
84 are residents of the country whose table they serve;
this verifier is trained from this table's labels,
validated on its test split, and worthless without it).
Seven concepts (1.2.868-1.2.874): the worked examination ·
the trained verifier · the ranked selection · the
token-level judge · the answer-only label · the coverage
collapse · the calculator annotation. No foundation laid;
no held concept revised (1.2.855 pass@k and 1.2.716 linked
from the new scrolls, not revised). Questions Q323-Q326.
Three stated machines -> 272 held (235 stated, 37
inferred). The infrastructure founding was weighed under
Chapter 84's restated condition and declined a FIFTH time:
the work has a table of its own, and its apparatus is the
table's instrument; the condition is not met.

Cluster J weighed a nineteenth time, NOT joined — the
boundary's hardest test so far, three spendings missing at
three different clauses. (1) The training labels: the key
consulted entire, evidence beyond the judged object
entire, but spent on the judge's own training, one stage
up and one run earlier — Chapter 88's teacher form at the
second remove. (2) The ranked selection: the verdict spent
inside the test-time episode, on the very problem under
judgment — the nearest miss the book has filed — but each
judged computation runs entire before any verdict on it
exists, and no verdict enters any generation; under
Chapter 84's narrowing the locus carries the boundary, and
selection among finished candidates is the evaluation's
computation, not the judged one — Chapter 84's oracle with
a learned judge in the oracle's chair. One clause more has
thinned: at judgment the verifier consults no reference —
the key survives in it as weights, so the reference is
present in the judge's person and absent from its
evidence. (3) The token-level judge: the only verdict-form
in the book that runs along the judged computation's own
length — read after every token — and never spent: it
guides nothing, prunes nothing, stops nothing. A verdict
computed inside the run and spent after it is a verdict
spent after it. The weighing testifies on Q288 as narrowed
and names the crossing's exact shape at Q323: spend the
running verdict inside a generation and this family's own
instrument joins on the spot. 1.2.716 remains J's only
resident.

## House check (90.1.3)

Seven declarations through the harness, 7/7 PASS — one
shape only (the work's single table, Appendix B's
hyperparameters, kept by the tables arm at 23 rows x 1
column with every cell EMPTY — backlog #5 — so the
numerics ran as named hand work). Twenty-three hand checks
(verify_tables.py), 23/23 PASS. The counting closes
entire: 7,500 + 1,000 = 8,500; 29 references; the
related-dataset census as printed (Dolphin18K 18K,
AQuA-RAT 100K, Ape210K 210K, ASDiv 2.3K, MathQA ~30%
inconsistencies); 175/6 = 29.1667, the work's
"approximately 30x"; the no-steps ablation cost 20.6 - 5.2
= 15.4 points, the fallen share 0.2524; the error census
standing inside its own appendix bound (1.7% < 2%); the
four base learning rates falling strictly with size, the
table's fifth 1.0 x 10^-5 being the verifier's own rate;
the recipe agreeing between body and appendix entire
(epochs 2/1, dropout 20%, 100 completions, batch factor
4, Figure 8(c)'s 300-completion exception declared in
Table 1's own note). The designed negative stands as the
check's sharpest finding: the body text's percentages are
exactly {20.6%, 5.2%, 20%, 30%} — NO headline solve rate
stands in the text at all, and the work's central
comparison (judged 6B vs finetuned 175B) exists only as
curves in Figure 5. Caveats at 90.1.4: the headline claims
figure-borne only; the 175B verification curve a single
run (Figure 5's caption); the 10^16-parameter
extrapolation self-labelled naive; every reported number
ran on the disclosed buggy calculator (effect <1%, fixing
improves verification ~1%); answer-only labels building
false positives into the judge's training by construction;
Figure 8(c)'s 300 completions against the headline 100.
Two of the hand check's first FAILs were the pass's own
misstated expectations, corrected and recorded in-pass,
and a third check needed its search strings rebuilt for
the flattened text's math-span dollars — the standing
failure mode, owned.

## Author check #80 (90.1.6)

NO EVIDENCE on all four legs. Leg 1: all nine charter
terms zero in the held text (42,677 chars). Leg 2: seven
names occur in the built tracker, every occurrence a Paper
070 / Chapter 88 standing (Bavarian, Mark Chen, Jun,
Kaiser — plus one surname-only byline mention that is not
the man — Plappert, Tworek, Hesse); five occur nowhere
(Cobbe, Kosaraju, Hilton, Nakano, Schulman). Leg 3
(Twitter archive): Tworek once, as a mentioned account in
another user's tweet (a metadata entry); Schulman twice,
both the same quoted funding-round tweet duplicated in the
export; neither touches phext. Leg 4 (web x2): the first
surfaces the paper, its arXiv record, the laboratory's
announcement and reviews; the second ties no author to
phext (its one 'Bickford' hit is a different man entire, a
proof theorist). The seven returning were checked again in
full at this filing; their novelty vectors are drawn in
this chapter's researchers entry — their Paper 070
balances drawn first on the standing basis (True 0,
Unknown 11 from Chapter 88's per-author deltas at 88.1.5)
plus this filing's increments carried whole -> True 1,
False 0, Unknown 22, Fiction 0 each — on Paper 071's
precedent, adapted to deltas standing per-author. Five
authors new. Researchers after: 442 named, 411 across 72
papers; six companies unchanged.

## Proof legs

Pre-registered split: the itemized prediction — sixteen
additions with per-scroll statuses (7 concepts
Unknown/attributed + Chapter 90's nine: 90.1.1 attributed,
90.1.2 attributed, 90.1.3 verified override, 90.1.4
attributed, 90.1.5 open, 90.1.6 verified override, 90.2.1
attributed, 90.2.2 attributed, 90.3.1 attributed); no
revisions — landed EXACT, the twelfth consecutive landing:
final registry 2,011 entries; True 620 (stipulation 454,
verified 166); Unknown 1,382 (attributed 1,258, open 62,
synthesis 60, estimate 2); False 2; Fiction 7. Concepts
874. NI 7/874 = 0.0080. The pre-registration's summary was
recomputed from its itemization before Phase A.

TLUF solver (ni-knight): check ACCURATE / assumptions:
none; preserve ACCURATE / assumptions: none — 16
additions, 0 legal transitions, 1,995 unchanged.
Paragraph rule: 43/43 markers, on the Phase A build and
again on the final build.

Phextura: conversion of the final post-regen build (2,109
scrolls, body 2,011, bibentries 89, questions 94 keyed,
none missing); base sync vs the post-071 conversion CLEAN
(0/0/0 — the live shadow verified against the direct
conversion before the transaction was derived); native
transaction 16 inserts + 13 replaces, 0 removes;
compared_same 2,107, compared_diff []; 9 keys minted, 1
bibliography insert; NI from the transaction log ==
canonical 7/874 = 0.008009153318077803 exactly. Shadow
advanced BEFORE validating (research.phextura == replay
output, sha256 80bbc8fb...; snapshot
research-post072.phextura.shadow). validate.py GREEN
against this pass's own conversion report
(conversion-report-post072.json) from the first run:
content_bad [], char accounting exact (228,972), L1
21,406 refs 0 dangling, L2 907 refs 0 failed, warrant
edges clean (stipulation 454, citation 1,484, measurement
2), checksum verified.

Mastery entry 65 published via push_tree.py ONLY to
wbic16/agi@exo: commit
159ab67a2509d2c30cc48057f6c3766d4e7e7761, parent 50d4db0e
(Paper 071's commit); remote blob verified byte-identical
— sha256 2b1bdcab2c48d9a9aae6d74bbd63bec17a9a965b409e0103d08b78ff9eaab7c9,
570,917 B. push_file.py never used.

Queue rank 36 marked filed in place (624 lines preserved;
the record had carried title, byline and year — version
'v2' and filed_as 'Paper 072, Chapter 90' completed at the
marking). Filed ranks now 5-36 (32 of 624). Tasks note
appended to 26.7.9/9.12.20/17.6.9 (40 notes, stamped EE
658 computed from the formula); tasks.phext CURRENT
(sha256 4815ee33...).

Final research.phext: 2,011 scrolls, 4,549,773 B, sha256
dc950c44218d781db9310ef7ea9a77e9c5b886b803f791a666437229a9a9c879.
Entry snapshot p072/before.phext verified at sha256
734d3af28ee296cb5170d476b0a3345bf9e5df9b05874a594eefc90e7565f28e
(the post-Paper-071 build, reproduced byte-for-byte by the
unedited builder at entry).

## Cost profile

Fetches: arXiv record + abs page + HTML (held once,
reused throughout), web searches x2 (author check leg 4).
Single-threaded, >=3 s between fetches. Held text:
127,021 B HTML (sha256 3a5b3ca3...), 42,677 chars
extracted text (sha256 f7467708...). Census (moat-prep):
98 distinct numeric literals; section map clean.
References: moat-prep refs leg returned 0 (backlog #1,
unnumbered author-year bibliography — eighth meeting) ->
named fallbacks written fresh for this paper's
parenthesized-year dialect (extract_refs_fallback.py /
frontier_fallback.py): 29 references; frontier 0
in-queue, 0 probable (one surname collision — Hendrycks:
the reference is his MATH dataset, the queue's rank 37
his MMLU paper; hand-checked entire and rejected on title
overlap 0.2 < 0.25), 29 new (would-be ranks 625-653). Two
fallback keys carry extraction debris in titles ('07
2021', '08 2021b') — cosmetic, recorded at the leg. House
check: 7 harness declarations + verify_tables.py hand
work (23 checks); the tables arm extracted the work's one
table with every cell empty on this dialect (backlog #5),
so the numerics ran as named hand work and are recorded
as hand work at 90.1.3. Fallbacks exercised: refs,
frontier, tables (hand). Phase A arithmetic source:
extractor + moat-prep arith on ni-knight; split result as
above. Owned form corrections, both from compressed
recollection and both caught before Phase A: the first
integrate draft carried a concepts-insert marker the
builder does not contain (the marker lives on the
Foundations SECTION entry, not a 1.3.1 scroll) — the
script was rewritten against the actual integrate_p071.py
read first-hand, after which all 19 anchored operations
landed first try; and the nine chapter scrolls were first
drafted in a '(Paper 072)' heading form, then rewritten
in the house's canonical headed form read first-hand from
Chapter 89's files (chapter-title heading, short section
headings, questions as 'Q323, THE ... QUESTION.', the 3.1
scroll as the bibliographic References record) and
swapped into the builder by a count-asserted fixup
(drafts preserved at p072/texts_draft1/). One substantive
slip of the same kind rode in a draft — Chapter 88 said
to have filed five of the work's authors where seven is
the count — corrected in the same fixup round. Steps:
snapshot -> census -> checks -> drafting ->
pre-registration -> integration (17 anchored edits +
concepts insert + chapter insert) -> chapter-form fixup
-> Phase A extraction -> regen -> final build ->
paragraph rule -> TLUF -> phextura conversion -> replay
-> shadow advance -> validation -> mastery -> queue ->
tasks -> this distillation.

What surprised the pass: the paper's fame is figure-borne.
The result this work is cited for everywhere — a judged
6B standing where a finetuned 175B stands — has no number
anywhere in its text; the body prints exactly four
percentages, none of them a solve rate, and the largest
model's curve is a single run. A work can be exact in
every number it prints and still rest its reputation on
the numbers it doesn't. And inside the work, the
token-level judge: a complete instrument for verdicts
inside a generation — trained, measured, plotted — built
by authors who then never spent it, leaving the book's
standing boundary its cleanest possible test case: the
crossing's shape now has a name, a chapter, and a question
(Q323), and the instrument that would cross it has been
sitting in Appendix F since 2021.
