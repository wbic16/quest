# Paper 078 — distillation (leg 39 of the network walk)

Clark, Cowhey, Etzioni, Khot, Sabharwal, Schoenick &
Tafjord, "Think you have Solved Question Answering? Try
ARC, the AI2 Reasoning Challenge", arXiv:1803.05457v1 —
the only version (submitted 2018-03-14). Queue rank 42,
cited by Chapter 56 (Paper 038, CCD). NETWORK stratum,
NON-SAMPLE, no seal. Snapshot EE 675; tasks note EE 678
(computed from the formula at stamping).

Identification from the record itself: unlike the recent
ranks, this queue record carried its arXiv identifier,
title, byline and year entire; the version of record is
v1 because no later version exists. Chapter 56's citation
context was verified against it first-hand: the citing
chapter's scrolls spend the 1,172 ARC-Challenge
questions, which is v1's Challenge test cell exactly.

## The filing

Chapter 96. Cluster AY EXTENDED — its thirteenth paper
and its earliest-dated member: a fixed table of problems
and verdicts published as data (7,787 questions with
keys, Challenge/Easy partitions, train/dev/test splits).
The infrastructure founding was weighed a tenth time
under Chapter 84's restated condition and declined a
tenth time (the corpus is a companion, the baselines
demonstrations; the center of mass is the table).

Six concepts, 1.2.908–1.2.913: the failure partition
(two fixed solvers' joint failure, one pass, both halves
published; difficulty solver-relative, the grade profile
nearly identical across the halves); the harvested
examination (the third authorship mode — items written
for real human tests and gathered, beside 1.2.856's
hand-written and 1.2.861's crowd-written sets); the
tie-credit rubric (1 for the key, 1/k for a k-way tie
including it; the defining solvers score 1.02/2.03 on
the set defined by their failure; guess-all is the
rubric's fixed point at exactly 25.02); the companion
corpus (the examination ships its own library: 14M
sentences, ~100 templates × 80 topics, use optional);
coverage without retrievability (the corpus mentions
knowledge relevant to ~95% of Challenge questions while
the IR solver over it scores 20.26, below random; the
work's diagnosis is chaining); the entailment
conversion (question + option → fill-in-the-blank
assertion; max entailment over retrieved premises;
options priced in separate passes, no key consulted).
No held concept revised. Five stated state machines
(294 held: 257 stated, 37 inferred). Four questions:
Q348 THE TWO OR THREE MODELS, Q349 THE DUPLICATED WORD,
Q350 THE SIXTY-ONE PERCENT, Q351 THE ATLAS'S SIZES.

Cluster J weighed a twenty-fifth time, not joined. The
partition's filter verdicts are spent at construction —
Chapter 89's form at the country's founding. The
entailment conversion is the nearest approach in a new
dress: its scores are spent inside the answering run on
evidence retrieved from beyond the judged pair (the
locus clause met), but the premises are evidence for a
candidate assertion, not a reference answer; no key is
consulted; the entailment model is the examined itself.
The reference clause fails. Testifies on Q288 as
narrowed; Q323 untouched; 1.2.716 remains J's only
resident. The conversion also stands in Q334's
neighborhood (options priced separately, never against
each other).

## House check (96.1.3)

37/37 harness declarations PASS (run record
checkfile_run.txt), hand checks beside them all passing.
Table 1 closes entire under every decomposition
(2590 + 5197 = 7787 by rows, columns and splits).
Table 2's counts close entire; all 14 percentages
recompute from the counts to the printed grain with
zero deviation (columns sum 99.9 / 100.0). Table 7
closes entire (21 + 21 counts; Mercury 1762 + 3366 =
5128 = 65.85% of the set). The corpus example closes
(360 × 2 = 720 queries). Table 6 by hand: Challenge
column ascending as printed; max excess over guess-all
25.02 among non-defining systems is DGEM's +2.09,
inside the printed 95% CI ±2.5 — the abstract's claim
holds on the work's own interval; one score falls below
the band (IR over the companion corpus, 20.26 —
underperformance, not excess). Designed items: §1's
"two baseline neural models" against "Three neural
baseline models, DecompAttn, BiDAF, and DGEM" in the
same breath (both fragments verbatim; → Q348);
footnote 3's list at 11 tokens / 10 distinct, Quickgrow
counted exactly 2, the 99.8% claim surviving either
reading (99.826 / 99.842; → Q349); the bibliography's
32 entries for 31 distinct works (Khashabi et al.
entered as both 2018a and 2018b). Caveats at 96.1.4:
the Easy "generally between 55% and 65%" excludes
TableILP 36.15 and BiDAF 50.11 below and the defining
pair above; "up to 61%" against Table 6's 62.55
(→ Q350); DGEM-OpenIE described with no printed score;
Tables 4/5's category sizes figure-borne only
(→ Q351); all Table 6 accuracies and the sample-borne
95%/75% figures attributed, not verified.

## Author check #86 (96.1.6)

NO EVIDENCE on all four legs. Leg 1: the held text
(46,687 characters as scanned) — all nine house terms
zero. Leg 2: all seven authors' full names AND surnames
occur zero times in the built tracker before this
filing — even as citations; all seven are new to the
book entire, undrawn, no returning vectors (the
researchers entry takes the capsule form). The queue's
road here ran through Chapter 56's bibliography
extraction, not its prose: the book spent the Challenge
Set as an instrument for forty chapters without holding
its makers' names. Leg 3: Will's Twitter archive
searched entire as data — no author name in any form,
not the work's name in either form; its ARC standings
are the other ARC entire (the abstraction corpus, its
prize, and the word itself; 65 exact-case standings
sampled). Leg 4: two web searches — no tie in either;
the surfaces are the work's own record and the authors'
scholarly profiles. Researchers after: 467 named, 437
across 78 papers.

## Frontier

The pre-processor's refs and frontier legs return 0 on
the unnumbered author–year bibliography (backlog #1),
re-confirmed on the verified held text after
re-staging. A fallback written fresh for the dialect
(heading lines "Surname (year)" / "et al." / "and",
year-letter suffixes admitted; block ending at Appendix
A) parsed 32 headings; every entry classified by hand
against queue.jsonl entire — all 32 NEW, 31 distinct
works, would-be ranks 644–675 in citation order. The
surname scan's accidents were hand-rejected entire
("jia" inside filed papers' longer names; "church" at a
null-titled rank; clark/khot/schoenick matching rank 42
itself). Gururangan et al. 2018 and Jia & Liang 2017,
new at Paper 077's frontier, remain unwalked and
classify new again.

## Instruments and owned slips

- The staged-text impostor (the leg's sharpest event):
  the check harness's first run failed all eight
  present/count declarations while every arith, ratio
  and tables declaration passed. The file on ni-knight
  under this paper's name (~/p078-paper.txt, sha256
  6c1e39b6…, 67,674 B) proved to be the raw arXiv HTML
  of a different work (arXiv:2506.18233v3). Mechanism,
  owned: an unverified namesake (~/paper.txt, a leftover
  staging of that other work) was copied over the staged
  text by this pass's own hand before the check ran.
  The pre-processor's census had run on the verified
  text before the overwrite (its sha stands in
  prep-census.txt), and the refs fallback and the entire
  frontier classification ran locally on the verified
  held text — no filed number ever rested on the
  impostor. The verified text was re-staged by hash
  (6bf55f96…) and the harness re-run clean, 37/37. The
  standing rule — verify every input by content or hash,
  not by name — was the instrument that caught it; the
  slip was treating a filename as an identity.
- The section-scroll form fix-up: 96.2.1 and 96.3.1
  were integrated without the headed form the house
  gives section scrolls. The classifier reads basis
  from the heading; with "[synthesis]" as the scroll's
  first line, Phase A extraction showed a one-entry
  shift against the pre-registration (synthesis 61 /
  attributed 1,332 against the predicted 60 / 1,333).
  Caught at Phase A, before the solver leg; repaired by
  fixup_forms_p078.py under builder-hash assertion (the
  p077 precedent), re-built, re-extracted to the exact
  landing. The summary's compressed description of the
  predecessor's form ("opens '[synthesis]'") was the
  proximate cause; the predecessor's files themselves,
  read first-hand, carry the heading line.
- Two integration anchors (E12 path, E13 researchers)
  missed on the predecessor files' wrapping, which
  differs from the builder's standing text; both
  anchors were re-derived from the builder itself and
  counted before replacing. No edit was ever applied
  against an unverified anchor.
- The hand script's first Table 6 band check read the
  printed ±2.5 interval two-sided; the claim it tests
  ("none significantly outperform") is one-sided. The
  check was corrected to the one-sided form (max excess
  +2.09) with the below-band score recorded as
  underperformance, and re-run.
- TLUF, phextura, mastery, queue and tasks legs ran
  without incident; known_hosts did not wipe this pass.

## Proof legs (in the house's order)

Extraction → regen → final build → TLUF → phextura →
mastery → queue → tasks.

- Pre-registration (p078/preregistration.txt, before
  Phase A): 15 additions, 0 revisions, 0 transitions,
  itemized per scroll; the summary recomputed from the
  itemization.
- Phase A extraction: EXACT LANDING — the eighteenth
  consecutive (P061–P078). Final extraction identical to
  Phase A, entry for entry.
- Final build: 2,104 scrolls, 4,827,699 B, sha256
  9b3c9e2ecd86052e2661a6d6f9ef9855a364c426043a464f1fa04b74091af0f2
  (p078/post078.phext; also the live research.phext).
- Paragraph rule: 33 markers verified on the final
  build, each present; the single double-count is the
  Section-4 list's own line for 96.2.2 echoing its
  scroll's opening, the standing pattern.
- TLUF: check ACCURATE / assumptions: none; preserve
  ACCURATE / assumptions: none — 15 additions, 0 legal
  transitions, 2,089 unchanged. Inputs hash-verified on
  ni-knight before the run.
- Phextura: conversion of the final build (2,208
  scrolls out; 95 bibliography entries); base sync
  against the post-077 conversion CLEAN (0/0/0); native
  transaction 15 inserts + 13 replaces + 0 removes;
  compared_diff empty over 2,206 compared scrolls;
  NI from the transaction log 6/913 = the canonical
  figure exactly; shadow advanced before validating;
  validate.py against THIS pass's conversion report —
  content_bad [], char_accounting_ok, 0 dangling L1,
  0 failed L2, checksum_ok.
- Mastery entry 71: wbic16/agi@exo commit
  408cb28602f976a085e1d47e485efa7196844acb (parent
  556e0c71, entry 70's commit); remote blob verified by
  tree metadata — sha 5824b53d…, 626,077 B, byte-identical
  to the local mastery phext. Published via push_tree.py
  only.
- Queue: rank 42 marked filed in place (624 lines
  preserved), completed with version "v1" and filed_as
  "Paper 078, Chapter 96".
- Tasks: note appended to 26.7.9/9.12.20/17.6.9;
  tasks.phext rebuilt to CURRENT.
- No restructuring falls due: 913 concepts stand below
  Pass #42's trigger of 920, and Paper 090 is not
  reached.

## Cost profile

Fetches: 2 (arXiv abstract page; arXiv HTML v1 — fetched
once, held, reused entire) + 2 web searches (author
check leg 4). Held text: 46,690 characters / 47,218 B
text; 183,111 B HTML (sha256 6bf55f96… / 3dec8200…).
Census: 1,253 lines text / 1,895 HTML; 170 distinct
numeric literals (text) / 427 (HTML); 8 tables. Checks:
37 harness declarations + the hand script's checks
(verify_tables.py: Table 2's 14 percentages and 2 column
sums; Table 6's 20 scores located, ordering, one-sided
band, Easy exceptions, non-retrieval maximum; footnote
tokens/distinct and both ratios; the bibliography
duplicate; two shares). Fallbacks exercised: refs
fallback entire (32 references classified by hand);
tables hand fallback for Tables 4/5 entire (emptied by
the arm) and Table 6's two dropped rows; author scan
scripted fresh. Phase A arithmetic source: moat-prep
arith-before at entry (registry confirmed at 2,089) +
the house extractor at Phase A. Pre-registered split:
EXACT (18th consecutive). Steps: ~95 tool calls across
the pass, incl. the impostor recovery, the form fix-up
and the two anchor re-derivations, each recorded above.

What surprised me: the book had been spending this
work's Challenge Set as a measuring instrument since
Chapter 56 — forty chapters of the walk — without
holding a single one of its seven makers' names, not
even as a citation, because the queue's road here ran
through a bibliography extraction rather than prose. And
the work itself supplied the metaphor for its own
filing: a corpus can mention the knowledge relevant to
95 percent of an examination and still leave the
examined at chance, because retrieval favors the
sentence that looks like the question over the set that
jointly answers it. The tracker held the fact of ARC
the way the ARC Corpus holds its science — present,
addressed, and unspendable until this leg built the
retrieval: the partition, the rubric, and the diagnosis,
filed at last from the primary source.
