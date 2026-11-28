# Paper 068 — distillation (leg 29 of the network walk)

Jonathan Ho & Tim Salimans, 'Classifier-Free Diffusion
Guidance', arXiv:2207.12598v1 (submitted 2022-07-26; v1 the
only version = version of record; short version NeurIPS
2021 Workshop on Deep Generative Models and Downstream
Applications) — queue rank 32, cited by Chapter 56. The
queue record carried null title and authors; the paper was
identified from its arXiv record and the record's fields
completed at the marking. NETWORK stratum, NON-SAMPLE, no
seal. Filed as Chapter 86.

## The filing

Cluster AV EXTENDED — its third paper. Residence follows
the construction filed, by Chapter 80's own rule: the
founding construction is a denoising trajectory entire
(AV's founding object, 1.2.615), and AV's second resident
(autoguidance) is defined against this device — Chapter
77's guidance is this paper's combination with the
unconditional pole swapped for a weaker model's
conditional. AT kinship recorded at 86.2.2 as the mirror
of Chapter 80's filing (there AT residence with AV
kinship): the contrast line gains no shape — the shape
stands resident since Chapter 80 in the port's
construction — and this paper is the line's
ancestor-device.

Five concepts 1.2.844–1.2.848: conditioning dropout (the
training device — one network, two estimates, the null
token); the missing potential (the combination is in
general the gradient of no potential; the paper states
the warning twice, §3.2 and Appendix B, and the
descendants' literature declined to inherit it); the
negative term (the unconditional estimate spent as the
subtrahend — guidance as the direction away from the
generic); the guidance tradeoff (FID U-shaped, IS
monotone — one knob, two opposed behaviours); the small
slice (the unconditional branch is trained on the dropped
fraction alone, and at p_uncond = 0.5 that tenant is
dominated entire). One foundation, 1.3.380: the score —
AV's second foundation beside flow matching (1.3.372).
Questions Q307–Q310: the missing potential question; the
parity question (train the unconditional branch to parity
— Chapter 77's quality-gap diagnosis against §4.2's
small-slice law; decidable, unrun); the diversity price
question; the step-count question. Two stated machines →
261 held (224 stated, 37 inferred).

TWO REVISIONS IN PLACE, dated and sourced at the scrolls.
1.2.800: the founding diffusion construction stated
first, the language-model construction as its port — and
the strength's shifted zero recorded: the founding w
counts from 0 (guidance off = the pure conditional
model), the port's γ counts from 1, γ = 1 + w; three
years of citation across the two literatures never
remarked the off-by-one. 1.2.801: the implicit
classifier's identity qualified to exact scores, under
the founding paper's missing-potential warning.

Cluster J weighed a 15th time and NOT joined: the
reference is the judged object itself under its null
conditioning (no distinct reference), and the combination
steers the trajectory rather than rendering a verdict —
on the founding paper's own testimony it is no
classifier's verdict at all. The weighing testifies on
Q288 as narrowed at Chapters 84 and 85: locus and verdict
both absent. 1.2.716 remains J's only resident mechanism.

No restructure due: 848 concepts < 860 (next trigger
Paper 075 or 860 concepts).

## House check (86.1.3, True/verified)

Six declarations through the house pre-processor's check
harness, six pass (the two results tables' shapes in the
extraction — 18 and 21 rows — and four named-cell
standings); thirty-six hand checks (verify_tables.py),
twenty-nine pass, seven designed negatives. The paper's
summary sentence — FID monotonically decreasing in w —
FAILS in all six table columns: FID is U-shaped, minima
at w = 0.1 (64×64, all three p_uncond), w = 0.3 (128×128
at T = 256/1024), w = 0.4 (128×128 at T = 128). The claim
"at w = 0.3 outperforms ADM-G (2.97)" is true at T = 256
(2.43) and T = 1024, FALSE at the speed-fair T = 128
(3.04) — the paper's own §4.3 concedes the T = 128 leg
underperforms. Positives: IS strictly increasing in all
six columns; w = 4.0 beats BigGAN-deep at its best-IS
truncation (FID 25, IS 253) on both metrics at every T;
appendix Figures 6–7 caption values identical to table
cells, 6/6; p_uncond = 0.5 frontier Pareto-dominated
entire, IS lowest in every cell; T = 256 vs T = 1024 FID
curves within 0.21 over the sweep; §3.1's identity
(guidance w+1 unconditional ≡ w conditional) exact as
distributions to 2.2e-16 over 2,000 draws; Eq. 6's
log-space identity to 7.1e-15. Caveat at 86.1.4: Figure
5's legend reads T = 512 where §4.3 and Table 2 say 1024
— verified in the held HTML source itself, not an
extraction artefact. No model was run from this desk;
every generation score stands attributed (50,000 samples
per strength, as reported).

Author check #76 (86.1.6, True/verified): NO EVIDENCE on
all four legs. Held text: all nine charter terms zero
(45,078 chars). Tracker: both full names zero; 'Salimans'
five times, every one this queued work's own byline in
the book's prose (1.2.800, Chapters 79–81 frontier
records); surname 'Ho' a crowd of 497 substring standings.
Twitter archive (export 2026-11-21): the single 'Jonathan
Ho' hit is a mention of Jonathan Howard, a different
person; 'Tim Salimans' and 'classifier-free guidance'
zero. Web searched twice — no tie in either. Both authors
NEW to the book. Researchers after: 367 named, 328 across
68 papers.

## Proof legs

Pre-registered split EXACT — eighth consecutive landing:
additions 15 (5 concepts Unknown/attributed + 1 foundation
True/stipulation + Chapter 86's nine: 86.1.1 attributed,
86.1.2 attributed, 86.1.3 verified override, 86.1.4
attributed, 86.1.5 open, 86.1.6 verified override, 86.2.1
attributed, 86.2.2 attributed, 86.3.1 attributed); 2
revisions, no count change. Final registry 1,948 entries;
True 611 (stipulation 453, verified 158); Unknown 1,328
(attributed 1,208, open 58, synthesis 60, estimate 2);
False 2; Fiction 7. Concepts 848. NI (5 + 0.5×2)/848 =
0.0071.

TLUF solver (ni-knight): check ACCURATE / assumptions:
none; preserve ACCURATE / assumptions: none — 15
additions, 0 legal transitions, 1,933 unchanged (both
revisions inside unchanged). Paragraph rule: 44/44
markers, on the Phase A build and again on the final
build.

Phextura: conversion of the final post-regen build
(2,042 scrolls, body 1,948, bibentries 85, questions 94/94
keyed); base sync vs the post-restructure-39 conversion
CLEAN (0/0/0); native transaction 15 inserts + 16
replaces, 0 removes (concept class: 5 inserts + 2
replaces); compared_same 2,040, compared_diff []; 8 keys
minted, 1 bibliography insert; NI from the transaction
log == canonical (5 + 1)/848 = 0.007075471698113208
exactly. Shadow advanced BEFORE validating
(research.phextura == replay output; snapshot
research-post068.phextura.shadow). validate.py GREEN
(exit 0): content_bad [], char accounting exact (219,912
= 12 × 18,326 rewrites), L1 20,587 refs 0 dangling, L2 870
refs 0 failed, warrant edges clean, checksum verified.
One false start owned: the first validate run read the
validator's default stale conversion report and flagged
char_accounting_ok false (expected 47,412 against the
measured 219,912); re-run against this pass's own report
(conversion-report-post068.json) is GREEN — the corpus
was never wrong, the report pointer was.

Mastery entry 61 published via push_tree.py ONLY to
wbic16/agi@exo: commit
f4ddaef874cdc5f212aa4ea536b8324c650fa689, parent 50dfe4fd
(Paper 067's commit); remote blob verified — ff761862,
538,893 B, identical to local. push_file.py never used.

Queue rank 32 marked filed in place (624 lines
preserved; title 'Classifier-Free Diffusion Guidance',
authors 'Jonathan Ho and Tim Salimans', version 'v1',
filed_as 'Paper 068, Chapter 86'). Tasks note appended to
26.7.9/9.12.20/17.6.9 (35 notes); tasks.phext CURRENT
(sha256 3234c685…).

Final research.phext: 1,948 scrolls, 4,350,420 B, sha256
65f3ec89f4dbe4f10c929681e80c0c5489e07c6c8c7f8f2a6084a74f25455224.
Pre-pass snapshot p068/before.phext verified at sha256
09b027900c2fdfc7e8bf02c36a3e9086dca985932738e968658431e6a3931f30.

## Cost profile

Fetches: arXiv record ×1 (identification), arXiv HTML ×1,
web searches ×2 (author check). Single-threaded, ≥3 s
between fetches, held text reused throughout. Held text:
45,078 chars (paper.txt 45,295 B, sha256 e6c4a585…;
paper.html 254,295 B, sha256 6d3ece883…). Census
(moat-prep): 266 distinct numeric literals, 714 lines.
References: moat-prep refs leg returned 0 (backlog #1,
unnumbered author–year bibliography) → named fallbacks
(extract_refs_fallback.py / frontier_fallback.py, adapted
for lettered years '2021a'): 23 references; frontier 0
in-queue, 0 probable, 23 new (would-be ranks 625–647) —
no probable tier arose, so no hand-verification of
probables was owed. House check: 6 harness declarations +
verify_tables.py hand work (36 checks); the tables arm
returned the two results tables with cells shifted and
emptied on this dialect (backlog #5), so all table
numerics ran as named hand extraction and are recorded
as hand work at 86.1.3. Fallbacks exercised: refs,
frontier, tables (hand). Phase A arithmetic: extractor +
moat-prep arith on ni-knight; split result EXACT (see
above). Steps: snapshot → census → checks → drafting (16
scroll files) → pre-registration → integration (24
anchored operations, every anchor count-asserted unique;
one anchor — the §4-evidence tail — first matched 3
formulaic endings and was lengthened before any write)
→ Phase A build → paragraph rule → extractor edit +
registry extraction → §4 regen → final build → TLUF legs
→ conversion → replay → shadow advance → validation →
mastery → queue → tasks → this distillation.

What surprised the pass: the founding paper warns twice,
in its own words, that its device is not what its name's
second half claims — the 'implicit classifier' has no
potential; the guided combination is the gradient of
nothing — and the descendants' literature, which cites
the paper thousands of times, inherited the name and
dropped the warning entire. The book had repeated the
classifier reading for five chapters before the founder's
own text corrected it. Second: the strength's zero moved
in the port — w from 0, γ from 1 — a silent off-by-one
between two literatures quoting each other's numbers,
visible only when the founding construction and the port
are filed side by side.
