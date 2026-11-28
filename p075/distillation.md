# Paper 075 — distillation (leg 36 of the network walk)

WinoGrande: An Adversarial Winograd Schema Challenge
at Scale — Keisuke Sakaguchi, Ronan Le Bras, Chandra
Bhagavatula and Yejin Choi. arXiv:1907.10641v2
(submitted 2019-07-24; v2 2019-11-21; AAAI 2020,
Outstanding Paper Award). Queue rank 39 of the
reference frontier, cited by Chapter 56. The queue
record carried the title, the byline and the year
with its arXiv identifier null; identified from the
record itself, filed under the second version, the
record completed at the marking. NETWORK stratum,
NON-SAMPLE, no seal. Filed as Chapter 93.

## The filing

Cluster AY (the examination country) extended to its
eleventh paper. The work: the Winograd schema — 273
expert-crafted twin-sentence pairs turning on one
word — manufactured at scale. 38k twins crowdsourced
around anchor words drawn from randomly assigned
WikiHow articles (twins of 15-30 words, at least 70%
overlap), validated by three workers under a majority
key at a 68% survival rate, and debiased by AfLite,
the adversarial filter the book held from Paper 074's
use of it — founded here, and its held concept
(1.2.884) revised in place with the founding form:
RoBERTa embeddings, 64 linear classifiers on random
partitions, top 500 at ensemble agreement >= 0.75
removed per phase; label separation KL 2.53 -> 0.12
(lexical PMI filtering reaches only 2.42). The
debiased release holds 12,282 problems; the full
release, 43,972, readmits the filter's 31,690 discards
as training data, and the headline models train on
the union. Humans 94.0; best model 79.1.

Seven concepts filed (1.2.889-1.2.895): the twin
schema; the trigger word; the broken twin (about a
third of the debiased questions lost their twin to
the per-instance filter); the residue release; the
wrong-reasons score (the work's founding suspicion,
turned on its own transfer gains); the seeded topic;
the polarity pattern. Five questions opened
(Q335-Q339): the ten problems (DPR's split); the
residue question; the extrapolation question (118K);
the broken-twin question; the transfer question (the
work's own closing question, filed as it left it).
Four stated state machines (93.1.2) -> 282 held (245
stated, 37 inferred).

Cluster calls, on the record at 93.2.2: AY extended,
eleventh paper (two releases of one table: debiased
12,282 + full 43,972). Infrastructure founding
declined an eighth time under Chapter 84's restated
condition — the apparatus exists to build the table;
AfLite's founding filed as a held concept's revision,
not a new country. Cluster J weighed a twenty-second
time, not joined: AfLite's ensemble verdicts are spent
at construction, before any judged computation exists
(Chapter 89's before-the-run form, now at the filter's
founding); the validation majority and the human vote
are the key itself; the fill-in scorer consults no
reference (the examined's own likelihoods compared at
grading). Testifies on Q288 as narrowed; Q323
untouched; 1.2.716 remains J's only resident.

Two authors return from Paper 074 (Le Bras, Choi) —
their novelty vectors drawn in the researchers entry
on Paper 072's precedent: True 1, False 0, Unknown 23,
Fiction 0 each. Sakaguchi and Bhagavatula are new.
Researchers after: 455 named, 425 across 75 papers.

## House check (93.1.3)

48 harness declarations, 48 PASS (p075.check) + 23/23
hand checks (verify_tables.py). Two designed
negatives: (1) "77k questions (i.e., 38k twins)" —
2 x 38,000 = 76,000, the printed total 1,000 above its
own parenthetical's derivation; (2) DPR's split:
stated 1,332 = 1,200 + 122 claimed, parts sum to
1,322, ten unaccounted (-> Q335). Counting closes
where exact figures are printed: debiased
9,248+1,267+1,767 = 12,282; full 40,938+1,267+1,767 =
43,972; residue 31,690 (printed "31k"), training-only
(both releases share dev/test entire); AfLite subset
5,000+1,000 = 6,000, 53,000-6,000 = 47,000 embedded.
Human gaps: 94.0-79.1 = 14.9 (printed ~15),
94.0-59.4 = 34.6 (printed ~35). Winogender:
RoBERTa-WG's four cells (97.5, 96.7, 96.7, 97.5)
average exactly the abstract's 97.1; all ten printed
Table 7 gender gaps recompute. Table 4's XL row is
identical to Table 3's RoBERTa row (79.3/79.1) — the
headline model trains on the full 40,938. The
abstract's five SOTA claims stand in Table 6, and the
two unclaimed tables are rightly unclaimed (PDP: this
work's 87.5 < HNN's daggered 90.0; SuperGLUE-WSC:
85.6 < ensemble 89.0).

Caveats filed at 93.1.4: the abstract's low end 59.4
is RoBERTa-DPR's DEV cell (its test cell is 58.9) —
the headline range mixes splits, section 4.2's own
account being the dev learning curve (59% at 800
instances; 2% of 40,938 = 818.76); footnote 9: trained
on the debiased 9,248 alone, both BERT and RoBERTa
showed only chance-level performance — while the
headlines train on the residue-included union; the
118K-to-human-level figure is an extrapolation beyond
the largest trained size (40,938) with no functional
form stated (-> Q337); 68% of 77k derives 52,360 vs
the printed 53k, and the AfLite pool accounting closes
only at round grain (47,000-12,282 = 34,718 removed vs
31,690 released; the 3,028 difference stands six
adrift of dev+test's 3,034); the human score is the
majority vote of the same three-worker instrument
that validated the questions.

Tables-arm gaps (backlog #5): Table 3's RoBERTa row
scores dropped entire and its DPR rows' name cells
dropped; Table 5's two subscripted WinoGrande name
cells dropped; Tables 6/7 mangled layouts — all
dropped cells read against the held text by hand.

## Author check #83 (93.1.6)

NO EVIDENCE on all four legs. Leg 1: held text (47,815
chars) — all nine charter terms zero. Leg 2:
Sakaguchi 0 standings, Bhagavatula 0 (both new);
Le Bras 3 standings, Choi 4 — every standing of either
is Paper 074's filing entire (both returning as its
co-authors); raw 'Choi' strings otherwise inside
'Choice'/'Choir'. Leg 3: Twitter archive (export of
2026-11-21; 168,563,526 chars) — none of the four
names; not 'winogrande', 'winograd', 'winograd
schema'. Leg 4: two web searches — authors+work
surfaces the paper, its arXiv record, its AAAI 2020
proceedings form and the award notice; authors+phext/
exocortex/mirrorborn ties no author (hits are other
people/fields, incl. a different Sakaguchi, an
immunologist).

## Proof legs

Pre-registered split (written before Phase A, itemized
per scroll, summary recomputed from the itemization):
sixteen additions (7 concepts attributed; 93.1.1,
93.1.2, 93.1.4, 93.2.1, 93.2.2, 93.3.1 attributed;
93.1.5 open; 93.1.3 and 93.1.6 verified override) plus
one revision in place (1.2.884), no status transition
— landed EXACT, the fifteenth consecutive landing:
final registry 2,059 entries; True 626 (stipulation
454, verified 172); Unknown 1,424 (attributed 1,297,
open 65, synthesis 60, estimate 2); False 2; Fiction
7. Concepts 895. NI 7.5/895 = 0.0084.

TLUF solver (ni-knight), in the house's order —
extraction -> regen -> final build -> TLUF: check
ACCURATE / assumptions: none; preserve ACCURATE /
assumptions: none — 16 additions, 0 legal transitions,
2,043 unchanged. Paragraph rule: 45/45 markers, on the
Phase A build and again on the final build.

Phextura: conversion of the final post-regen build
(2,160 scrolls, body 2,059, bibentries 92, questions
94 keyed, none missing); base sync vs the post-074
conversion CLEAN (0/0/0 — the live shadow verified
against the direct conversion before the transaction
was derived); native transaction 16 inserts + 14
replaces, 0 removes; compared_same 2,158,
compared_diff []; 9 keys minted, 1 bibliography
insert; NI from the transaction log == canonical
7.5/895 (its single concept replace is the 1.2.884
revision, standing exactly where the canonical count
puts it); shadow advanced BEFORE validating;
validate.py GREEN against this pass's own conversion
report (content_accounted 2,059, content_bad [], char
accounting exact at 235,680, L1 0 dangling, L2 0
failed, warrant targets clean, checksum verified).

Mastery: entry 68 published to wbic16/agi@exo via
push_tree.py ONLY — commit
fd23577ea092730e45484cf2cd557049dabf40bb, parented on
Paper 074's correction commit 99a3326e; remote blob
verified byte-identical (597,324 B, sha256
33892dbcde45df2af5278ee4045d6bcc1e9c961ffac6b0f1a8
549fe5c2ffe339).

Final build: 2,059 scrolls, 4,690,444 B, sha256
0ec7658d827c06238d1488a42e76e8256bb096f65b2bf16d399
468473ca84125. Phase A build: 2,059 scrolls,
4,686,586 B, sha256
f7c8df543bf187f6d0fdabcb503ae2ae9b2334bd466cae77888
c1532b116bb71.

## Cost profile

Fetches/searches: the arXiv API fetch returned 0
bytes once; identification and text proceeded from
the abs page and the HTML v2, each fetched once and
held (paper.html 199,502 B; extracted text 47,815
chars); two web searches (author check leg 4); no
other fetches — the queue, the predecessor chapter
and all machinery read from held files. Census: 220
distinct numeric literals; section map clean on this
dialect. Declarations vs hand work: 48 harness
declarations (p075.check) + 23 hand checks
(verify_tables.py) + the author scan's local legs by
script. Fallbacks exercised: tables (backlog #5, as
itemized above — dropped cells read against the held
text); refs — NONE needed: the bibliography is
year-bracketed and the moat-prep refs leg returned
all 40 references entire (backlog #1 not met on this
dialect), frontier 0 in-queue / 0 probable / 40 new,
would-be ranks 625-664, hand-verified at the two
surname collisions (queue rank 41 is HellaSwag, not
this bibliography's SWAG; rank 362 is a mention-tier
Turing node, not 'Computing Machinery and
Intelligence'). Phase A arithmetic source: extractor +
moat-prep arith on ni-knight; split result as above.
RAM estimate for the pass's dispatched legs: under
1 GB local text work; the node legs (moat-prep, TLUF)
run in the binaries' standing footprints on ni-knight.
Step count: the pass ran across a compaction boundary;
the post-checkpoint continuation closed in 14 exec
steps (extractor edit + Phase A extraction, regen +
final build, final extraction + TLUF, conversion,
replay, shadow advance + validation, mastery build,
push, remote verification, queue marking + tasks note,
tasks rebuild, this distillation).

Owned slips inside the pass, all caught and corrected
with the record kept: (1) the first harness run's
single FAIL — a tables-contains declaration for 79.1
in Table 3, where the tables arm had dropped the
RoBERTa row entire; the declaration was moved to
Table 4 (where the arm kept the value) with the reason
commented in p075.check, and the hand check carries
Table 3's 79.1 from the held text; re-run 48/48 PASS.
(2) verify_tables.py's first run failed on its own
expectations (it had assumed the extraction kept
Tables 3/5 entire) — rewritten against the extraction's
actual form, dropped cells read against the held text;
23/23 PASS. (3) The integration's E13 researchers
anchor missed on wrapping — the builder's actual text
wraps "The author check (#82,\n92.1.6) finds no evidence
of use\nwithout naming for any of the\nfive." where the
predecessor script's form differed; caught by the
count-assert before any edit landed, corrected from
the builder's own text, re-ran clean. (4) The first
arXiv API fetch returned 0 bytes; identification
proceeded from the abs page. (5) ch93_16's first draft
carried the held text as 47,818 characters (the
extractor's pre-strip count); corrected to the file's
true 47,815 before integration.

What surprised me: the filter's founding paper is
more honest about its own instrument than the paper
that borrowed it. PIQA filed AFLite as a name and a
borrowed procedure; WinoGrande files the procedure,
its constants, its measured effect against two
baselines (PMI and random reduction), and — in a
footnote — the result that its own debiased training
split teaches nothing at all, chance-level for both
baselines tried. The headline number of the paper
trains on the union that readmits everything the
filter removed; the footnote says so, in so many
words, one page from the end. The book's most
interesting artifact this leg is that footnote: the
examination country's founding suspicion — scores
that price the table's leaks — stated by the table's
own makers, against their own headline, in print.
