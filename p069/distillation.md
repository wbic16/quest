# Paper 069 — distillation (leg 30 of the network walk)

Ting Chen, Ruixiang Zhang & Geoffrey Hinton, 'Analog
Bits: Generating Discrete Data using Diffusion Models
with Self-Conditioning', arXiv:2208.04202v2 (v1 submitted
2022-08-08; v2 revised 2023-03-01, the ICLR 2023 text =
version of record; Google Research, Brain Team; Zhang's
work done as a student researcher at Google) — queue rank
33, cited by Chapter 56. NETWORK stratum, NON-SAMPLE, no
seal. Filed as Chapter 87.

## The filing

Cluster AV EXTENDED — its fourth paper. Residence follows
the construction filed: a denoising trajectory entire —
continuous diffusion carried over a bit encoding of
discrete data, the trajectory's own previous estimate fed
back as a second conditioning input. AT kinship recorded
for the appendix self-guidance device only (1.2.852): the
founding text's combination algebra of the leg before,
with a memory in place of a prompt — residence follows
the paper's construction, AV, because the device is an
appendix construction inside a trajectory paper.

Five concepts 1.2.849–1.2.853: analog bits (the bit
encoding that lets a continuous trajectory carry discrete
cargo, the rounding threshold standing inside the cargo's
own definition); self-conditioning (the trajectory
remembering its own previous estimate — a measured gain
in every cell of its ablation, named by the authors their
most important design choice); asymmetric time intervals
(the input read at a noisier time than the target it
predicts, buying the low-step regime where the headline
numbers live); self-guidance (the appendix's combination
of a self-conditioned and an unconditioned estimate);
the priced order (the work's own ranking of its design
choices by measured worth, borne out by its tables
entire). One foundation, 1.3.381: the bit — the book had
spent sixty-eight papers encoding discrete things without
defining the unit. Questions Q311–Q314: the concentration
question (is the concentration the construction banks on
a property of trained networks or of bit encodings?); the
inversion question (why do more sampling steps make the
categorical encoding strictly worse?); the memory
question (does the memory's worth survive the trajectory
it was measured on?); the transfer question (does the
priced order transfer off the ground it was priced on?).
Two stated machines (Bit Diffusion training, Algorithm 1;
Bit Diffusion sampling, Algorithm 2) → 263 held (226
stated, 37 inferred).

NO HELD CONCEPT REVISED — the first leg in several where
the new paper stood beside the old ground and moved none
of it, though its appendix re-derives the founding
text's central combination from its own construction.

Cluster J weighed a 16th time and NOT joined: the
conditioning signal is the judged object's own previous
estimate — inside the object along time, not a reference
distinct from it — and it is spent as steering, not as a
verdict; the work's one threshold reads the finished
sample after the computation and judges nothing. The
weighing testifies on Q288 as narrowed at Chapters 84
and 85: locus and verdict both absent. 1.2.716 remains
J's only resident mechanism.

No restructure due: 853 concepts < 860 (next trigger
Paper 075 or 860 concepts).

## House check (87.1.3, True/verified)

Thirteen declarations through the house pre-processor's
check harness, thirteen pass (the eight results tables'
shapes in the extraction, and the five named-cell
standings on the two tables whose cells the arm keeps);
forty-two hand checks (verify_tables.py), thirty-eight
pass, four designed negatives — filed as caveats at
87.1.4. (1) Figure 10's caption FIDs disagree with Table
1 for uint8 (3.71 vs 3.48) and gray (3.88 vs 3.86), while
DDPM and rand agree exactly — a caption half-synced to a
table revision. (2) Table 3's 5- and 10-step BLEU (31.5,
34.5) are not Table 4's row maxima (31.6, 34.6); the
operating time-difference is never stated (20/40 steps
agree exactly). (3) Table 2's headline row is
best-over-sweep cells from three different sampler/step
recipes — uint8 4.84 = DDPM@400; gray 5.14 = DDIM@1000;
rand 8.76 = DDIM@100, whose @1000 cell is 58.45 — a
construction the caption does not announce. (4) The
abstract's ImageNet state-of-the-art leg competes against
no other discrete method: only the authors' own
continuous DDPM, which beats every discrete encoding in
the table. Positives: token arithmetic exact (32×32×3 =
3072; 64×64×3 = 12288; ceil(log2 32000) = 15 bits, 64×15
= 960); Table 1's categorical section swept entire by BD
uint8(rand) 6.93 (vs D3PM uniform 51.27, absorbing 30.97,
AR 12.75); conditional uint8 2.72 beats the continuous
DDPM reproduction 2.95; Table 2's prose order exact (3.43
< 4.84 < 5.14 < 8.76); captioning 'competitive' measured
(BD20 BLEU-4 34.7 > AR 33.9, ROUGE-L 0.58 > 0.57, CIDEr
best 1.15 < 1.18 never reached); Table 4's td=0 worst in
every row, gains +13.7 to +17.0; Table 6's loss
sensitivity (rand logistic 49.29 vs ℓ2 6.93; one-hot ℓ2
46.32); Table 7's inversion strict (rand DDIM 8.76 @100 →
38.44 @400 → 58.45 @1000); Table 8's self-conditioning
improving all four cells; Table 9's default row equal to
Table 2 entire, and Figure 11's captions equal to Table 2
entire; the cosine γ schedule's endpoints computing as
stated (γ(0) = 0.99999990, γ(1) = 6.2e-9) and strictly
decreasing; the DDIM step (Algorithm 4) round-tripping
forward noising to 4.4e-16 over 2,000 draws; Algorithm
6's combination algebraically identical to 1.2.800's CFG
form. Attributed legs at 87.1.4: '1/3 of the model size'
and '<25% training cost' (the AR model size is nowhere in
the work); the concentration conjecture's only direct
evidence is Figure 7's histograms over 64 images. No
model was run from this desk; every generation score
stands attributed.

Author check #77 (87.1.6, True/verified): NO EVIDENCE on
all four legs. Held text: all nine charter terms zero
(67,596 chars). Tracker: 'Ting Chen' zero, 'Geoffrey
Hinton' zero (the surname Hinton zero entire), 'Ruixiang
Zhang' five standings — every one Paper 038's record.
Twitter archive: the new names and the work's phrases
zero; 'Geoffrey Hinton' four hits, all quoted Nobel-
coverage news. Web searched twice — no phext tie in
either. Chen and Hinton NEW to the book; Zhang RETURNS —
co-author of Paper 038, Chapter 56, the very chapter
whose bibliography queued this paper; his 1.5.6 novelty
line updated in place (True 1/Unknown 18 → True 2/Unknown
27). Researchers after: 369 named, 330 across 69 papers.

## Proof legs

Pre-registered split EXACT — ninth consecutive landing:
additions 15 (5 concepts Unknown/attributed + 1 foundation
True/stipulation + Chapter 87's nine: 87.1.1 attributed,
87.1.2 attributed, 87.1.3 verified override, 87.1.4
attributed, 87.1.5 open, 87.1.6 verified override, 87.2.1
attributed, 87.2.2 attributed, 87.3.1 attributed); no
revisions. Final registry 1,963 entries; True 614
(stipulation 454, verified 160); Unknown 1,340
(attributed 1,219, open 59, synthesis 60, estimate 2);
False 2; Fiction 7. Concepts 853. NI 5/853 = 0.0059.

TLUF solver (ni-knight): check ACCURATE / assumptions:
none; preserve ACCURATE / assumptions: none — 15
additions, 0 legal transitions, 1,948 unchanged. Paragraph
rule: 42/42 markers, on the Phase A build and again on
the final build.

Phextura: conversion of the final post-regen build
(2,058 scrolls, body 1,963, bibentries 86, questions 94/94
keyed); base sync vs the post-068 conversion CLEAN
(0/0/0); native transaction 15 inserts + 14 replaces, 0
removes (concept class: 5 inserts, 0 replaces — the
replaces run two fewer than the leg before because no
held concept was revised); compared_same 2,056,
compared_diff []; 8 keys minted, 1 bibliography insert;
NI from the transaction log == canonical 5/853 =
0.005861664712778429 exactly. Shadow advanced BEFORE
validating (research.phextura == replay output; snapshot
research-post069.phextura.shadow). validate.py GREEN
against this pass's own conversion report
(conversion-report-post069.json): content_bad [], char
accounting exact (222,000 = 12 × 18,500 rewrites), L1
20,773 refs 0 dangling, L2 881 refs 0 failed, warrant
edges clean (stipulation 454, measurement 2), checksum
verified. No false start this leg: the validator was
pointed at this pass's report from the first run (leg
29's lesson, applied).

Mastery entry 62 published via push_tree.py ONLY to
wbic16/agi@exo: commit
cafcf003f7640ad44ca4ba1967536daabfb14c2e, parent f4ddaef8
(Paper 068's commit); remote blob verified — 0e98a992,
546,061 B, identical to local. push_file.py never used.

Queue rank 33 marked filed in place (624 lines preserved;
version 'v2', filed_as 'Paper 069, Chapter 87'; the
record's title and authors already stood). Tasks note
appended to 26.7.9/9.12.20/17.6.9 (36 notes); tasks.phext
CURRENT (sha256 3d61808e…).

Final research.phext: 1,963 scrolls, 4,397,420 B, sha256
3c0656dc16c78a43cd73b6ed12278c709a0b6f4c540999f9c6c77a4f9ad5a5ce.
Pre-pass snapshot p069/before.phext verified at sha256
65f3ec89f4dbe4f10c929681e80c0c5489e07c6c8c7f8f2a6084a74f25455224.

## Cost profile

Fetches: arXiv record ×1 via text fetch (the API returned
empty; the abs page answered), arXiv HTML ×1, web searches
×2 (author check). Single-threaded, ≥3 s between fetches,
held text reused throughout. Held text: 67,596 chars
(paper.txt 67,999 B, sha256 4b955260…; paper.html 397,821
B, sha256 c4b1763c…). Census (moat-prep): 270 distinct
numeric literals. References: moat-prep refs leg returned
0 (backlog #1, unnumbered author–year bibliography) →
named fallbacks (extract_refs_fallback.py /
frontier_fallback.py, adapted fresh from the leg before):
65 references; frontier 1 in-queue (rank 32, Ho & Salimans
2021 — filed as Paper 068 the leg before), 3 probable ALL
hand-verified and rejected as surname collisions (Ho et
al. 2020 DDPM and Ho et al. 2022 Cascaded against rank
32's Ho; Li et al. 2022 Diffusion-LM, arXiv:2205.14217,
against rank 31's Li = Contrastive Decoding,
arXiv:2210.15097), 61 new (would-be ranks 625–685). House
check: 13 harness declarations + verify_tables.py hand
work (42 checks); the tables arm kept five of the nine
results tables' cells and emptied others on this dialect
(backlog #5), so the numerics ran as named hand work and
are recorded as hand work at 87.1.3. Fallbacks exercised:
refs, frontier, tables (hand). Phase A arithmetic:
extractor + moat-prep arith on ni-knight; split result
EXACT (see above). Steps: snapshot → census → checks →
drafting → pre-registration → integration (22 anchored
operations, every anchor count-asserted unique; two
anchor wraps repaired in flight before any write) → Phase
A extraction → regen → final build → TLUF → phextura
conversion → replay → shadow advance → validation →
mastery → queue → tasks → this distillation.

What surprised the pass: the walk filed the citing work
one leg after the cited — Analog Bits cites Ho & Salimans
2021, queue rank 32, filed as Paper 068 immediately
before — and its second author was already a researcher
of the book, as co-author of Chapter 56, the chapter whose
bibliography queued both papers: the frontier's edge was
drawn by a hand already inside the book. And inside the
paper that extends the trajectory widest stands Table 7's
inversion — more sampling steps strictly worse, sevenfold,
on the categorical encoding — a result the paper prints
without remark, now standing open as Q312.
