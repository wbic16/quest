# Paper 077 — distillation (leg 38 of the network walk)

Zellers, Holtzman, Bisk, Farhadi & Choi, "HellaSwag: Can a
Machine Really Finish Your Sentence?", arXiv:1905.07830v1 —
the only version (submitted 2019-05-19 23:57:23 UTC), ACL
2019 (anthology P19-1472, pp. 4791–4800). Queue rank 41,
cited by Chapter 56 (Paper 038, CCD), whose bibliography
queued ranks 37–41. NETWORK stratum, NON-SAMPLE, no seal.
Snapshot EE 671; pre-registration EE 673; tasks note EE 675
(all computed from the formula at stamping).

Identification by content, on the P065/073 precedent: the
queue record's arXiv ID was null; its title field carries
the ACL 2019 proceedings line, its byline and year stand as
printed. The work is identified from the record's fields
and the citation context; v1 is the version of record
because no later version exists.

## The filing

Chapter 95. CLUSTER AY EXTENDED — its twelfth paper, on the
country's own definition (a fixed table of problems and
verdicts, published as data): 70,000 four-way problems in
validation and test splits, each split halved again into
in-domain and zero-shot parts. The infrastructure founding
was reweighed under Chapter 84's restated condition and
declined a ninth time — the procedure exists to build the
table; the center of mass is the table and its hardness.

Six concepts, 1.2.902–1.2.907: the Goldilocks zone (the
generation length where machine text is ridiculous to
humans and plausible to models); the co-evolving benchmark
(built to be re-filtered against each new solver
generation, mortal by its makers' declaration); the
zero-shot category split (whole categories withheld from
training, a part of every split); the context-free control
(ending-only keeps all but 11.9 points of the predecessor's
86.7; shuffled loses under ten); adversarial transfer
(hardness filtered against one model holds against the
rest — the victim strongest at 47.3 test, human 95.6); the
generated negative (machine-written wrong answers admitted
only where the discriminator cannot tell them from truth).

One held concept revised in place: 1.2.884 (the adversarial
filter) now stands on its parent form from the primary
source — 80/20 re-splits each iteration, the discriminator
(BERT-Large) re-initialized from its pretrained checkpoint
and finetuned per pass, k=9 assigned negatives per
ActivityNet question and k=5 per WikiHow question,
hyperparameters randomized per iteration (Appendix D),
convergence-stopped replacement, multi-way training
subsampled to four-way, non-convergence leaving questions
unreassigned. The parent stands between SWAG's stylistic
ensemble and AfLite; the gap narrowed (the hand is
re-rolled per pass, within one model family), not closed.

Four questions, Q344–Q347: Q344 THE FIVE ENDINGS (Appendix
F hands evaluators five endings and calls it the models'
task; the models' task is four-way); Q345 THE CONVERGENCE
GRAIN (the filter's halting word is nowhere defined; the
hardness cannot be recomputed); Q346 THE BILLION HOURS
(10^9 GPU-hours from a straight line through five points —
the arithmetic closes, the model is unexamined); Q347 THE
TRANSFER OF HARDNESS (no experiment separates the filter's
portrait of its victim from the generator's habits).

Four stated state machines (the AF machine in parent form;
the human validation machine; the zero-shot split machine;
the four-way scoring machine) → 289 held (252 stated, 37
inferred).

Cluster J weighed a 24th time, not joined. Three candidate
spendings, each missing at a different clause of the
standing condition (62.2.2/68.2.2): the discriminator's
verdicts are spent at construction, before any judged
computation exists — Chapter 89's before-the-run form, now
at the founding of the parent algorithm itself; the
validation verdicts are spent the same way; the human
majority vote is the key, not a verdict spent inside a
computation. The four-way scorer consults no reference.
The weighing testifies on Q288 as narrowed at Chapter 84;
Q323's shape is untouched. 1.2.716 remains J's only
resident.

Novelty (the book's stated-total convention): increments
True +1, Unknown +10 per author. Zellers True 1 / Unknown
21; Bisk True 1 / Unknown 21; Holtzman True 1 / Unknown 22;
Choi updated in place True 2 / Unknown 33; Farhadi new,
undrawn. Researchers after: 460 named, 430 across 77
papers.

## House check (95.1.3)

44/44 declarations PASS under the moat-prep check-harness
on ni-knight (p077.check; run record checkfile_run.txt) +
26/26 hand checks PASS (verify_tables.py) = 70 checks.
The harness's first run was 40 PASS / 5 FAIL — all five
failures were `present` declarations whose wording came
from memory of the PDF rather than the held text (e.g.
"absolute points"; the held caption reads "the gap is over
45% on in-domain categories, and 50% on zero-shot
categories"). Corrected to exact single-line fragments of
the held text and re-run clean. The lesson is the standing
one: declarations quote the held text, never recollection.

Designed items standing in the filing: the Appendix F
negative (above, Q344); a designed residual — LSTM+ELMo's
validation overall prints 31.7 while its split parts
(33.2, 30.4) average 31.8, a full grain below both the
split mean and the source-weighted mean, where every other
checked row closes within 0.05; the Figure 5 caption vs
§4.2 tension (caption: one-sentence endings converge to
random; text: 35 percent when converged). Closures of
record: Table 1's overall column as split mean (BERT-Base
V exact 39.5; ESIM V exact 33.6; Human V exact 95.7) and
source-weighted (BERT-Base T exact 40.5; Human V exact
95.7; BERT-Large V 46.676→46.7, T 47.345→47.3); the freeze
ablation's 4.3 closes on test (40.5−36.2), validation gives
3.6; the transfer section's 12 points close by derivation
(46.7−34.6 = 12.1); 10^9 GPU-hours = 114,155 GPU-years at
8,760 h/yr, over the printed 100k. Caveat at 95.1.4: "OpenAI
GPT outperforms BERT on WikiHow" holds only against
BERT-Base (37.7 T) — against BERT-Large, GPT trails on both
folds and both sources.

## Author check #85 (95.1.6)

NO EVIDENCE on all four legs. Leg 1: held text clean, all
nine terms zero. Leg 2 (before.phext): Zellers returning
(P074), Holtzman returning (P067), Bisk returning (P074),
Choi returning (P074 + P075); Farhadi NEW entire — the only
new author. Leg 3: the Twitter archive's 'swag' standings
are the slang word entire, never the dataset. Leg 4: two
web searches tie no author to phext/exocortex/mirrorborn.

## Frontier

The refs leg returned 0 (backlog #1 — unnumbered
author–year bibliography); the fallback was written fresh
(extract_refs_fallback.py; bibliography headings carry
non-breaking spaces — normalize \xa0 before matching).
All 19 references NEW to the queue, hand-verified entire
(no exact, no probable; surname hits are substring
accidents). Would-be ranks 625–643, in citation order,
from Belinkov & Bisk 2018 to Zhu et al. 2015 (BookCorpus);
SWAG (Zellers et al. 2018) stands at 642, classified new at
P075's frontier too and still unwalked.

## Instruments and owned slips

- Tables arm (backlog #5): Table 1's BERT-Large row cells
  EMPTY and BERT-Base's row SHIFTED in the arm's output;
  arm tables 2–11 (the example tables) dropped entire. The
  held text governed every spent cell.
- Form fix-up (owned): the six concept scrolls and eight
  chapter scrolls were first drafted BEFORE the predecessor
  chapter files were re-read in full, and deviated from the
  current house form (95.1.1 is the delta scroll; 95.1.2 the
  machines scroll; 95.2.1 the synthesis opening
  "[synthesis]"; 95.2.2 cluster placement; 95.3.1 the
  references scroll; concept scrolls close "(Paper 077,
  Chapter 95.)" with neighbors in prose). All fourteen were
  redrafted from the actual p075/p076 files and swapped
  into the builder by fixup_forms_p077.py before
  extraction; statuses and counts unaffected. The standing
  lesson — read the predecessor's files first-hand BEFORE
  drafting — bit the hand that carried it in the brief.
- Harness invocation: the SPEC's name for the leg is
  check-harness; the binary's verb is `check`, run from the
  workdir (`moat-prep check <checkfile>`).
- TLUF invocation: ~/tluf-solver-build is a directory; the
  binary is ~/tluf-solver-build/target/release/tluf-solver
  (p076's run_tluf.sh resolves it by glob). The first
  combined run's arith leg printed the expected counts and
  the solver leg failed on the path (exit 126); re-run
  direct with the resolved path, inputs hash-verified on
  the node. Not a data event — a path event, recorded.
- known_hosts wiped mid-pass (the standing ~2 h VM
  replacement pattern); repaired per call with
  StrictHostKeyChecking=accept-new.

## Proof legs (in the house's order)

Extraction → regen → final build → paragraph rule → TLUF →
phextura → mastery → queue → tasks.

- Pre-registration (p077/preregistration.txt, EE 673,
  before Phase A): 15 additions + 1 revision, itemized per
  scroll; predicted 2,089 entries, True 630 (454/176),
  Unknown 1,450 (1,321/67/60/2), False 2, Fiction 7,
  concepts 907, NI 6.5/907.
- Phase A extraction: EXACT LANDING — the seventeenth
  consecutive (P061–P077). Final extraction identical to
  Phase A, entry for entry.
- Final build: 2,089 scrolls, 4,790,253 B, sha256
  1c09997b26d9af665b055755fa6fb4bb45a3d3c60a796ce7d7215831dfafd61c
  (p077/post077.phext; also the live research.phext).
  Entry snapshot sha256 fc821869… (2,074 scrolls).
- Paragraph rule: 33 markers, ALL PRESENT on Phase A and
  re-verified ALL PRESENT on the final build.
- TLUF (ni-knight, inputs sha-verified on the node): check
  ACCURATE / assumptions: none; preserve ACCURATE /
  assumptions: none — 15 additions, 0 transitions, 2,074
  unchanged. Arith after: 2,089 entries, concepts 907.
- Phextura: conversion of the final build (2,192 scrolls;
  bibentries 94; questions 94 keyed, none missing;
  keyed objects 1,590); base sync vs the post-#42
  conversion CLEAN (0/0/0); native transaction 15 inserts +
  14 replaces, 0 removes; compared 2,190 same, diff [];
  8 keys minted, 1 bibliography insert; NI from the
  transaction log == canonical 6.5/907 exactly; shadow
  advanced BEFORE validating; validate.py GREEN against
  this pass's conversion report (content_accounted 2,089,
  content_bad [], char accounting exact at 240,276, L1
  22,474 refs 0 dangling, L2 907 refs 0 failed, warrant
  targets clean, checksum verified).
- Mastery: entry 70 published to wbic16/agi@exo via
  push_tree.py ONLY — commit
  556e0c712b316b57c7aee0b53b85c851f84fbde4, parented on
  entry 69's ffa1ab4a; remote blob verified byte-identical
  (git blob 7098a2084faf097b92b63f708e90d54889651a99,
  615,744 B; verified via tree metadata + locally computed
  blob sha — the contents API's base64 exceeds the helper's
  output cap). Entry text drawn from the LIVE Chapter 95.
- Queue: rank 41 marked filed in place (624 lines
  preserved; arXiv ID 1905.07830 and version v1 completed
  at the marking; filed_as "Paper 077, Chapter 95").
- Tasks: note appended to 26.7.9/9.12.20/17.6.9 at EE 675
  (computed from the formula at stamping); tasks.phext
  rebuilt and CURRENT.

No restructure falls due: 907 concepts stand below Pass
#42's trigger of 920, and Paper 090 is not reached.

## Cost profile

Fetches: 3 (arXiv abstract page, arXiv HTML v1, and the
abs-page reuse) + 2 web searches (author check leg 4).
Held text: 53,951 B text / 169,894 B HTML (sha256
57384a7d… / 4551909a…). Census: 854 lines; 197 distinct
numeric literals (text) / 432 (HTML). Checks: 44 harness
declarations + 26 hand-scripted checks (verify_tables.py).
Fallbacks exercised: refs fallback entire (19 references
classified by hand); tables hand fallback for Table 1's two
damaged rows and the example tables entire; author scan
scripted fresh. Phase A arithmetic source: moat-prep
arith-before at entry (registry confirmed at 2,074) +
the house extractor at Phase A. Pre-registered split:
EXACT (17th consecutive). Steps: ~120 tool calls across
the pass, incl. the form fix-up and the two invocation
corrections, each recorded above.

What surprised me: the parent algorithm of the walk's most
borrowed device was sitting in the appendices of the
twelfth examination all along — the book had filed AF's
lightest descendant as a founding and its borrower as a
use, and the founding itself arrived third, at the end of
the queue's first bibliography, carrying constants
(k=9/k=5, the re-initialized discriminator, the randomized
hyperparameters) that neither descendant's paper prints.
The revision did not just add a source; it re-ordered the
device's genealogy — and the work that supplied it is the
same work whose own appendix miscounts the endings it
hands its human judges.
