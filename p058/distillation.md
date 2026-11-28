# Paper 058 — AIME 2024 (HuggingFaceH4) — FILED

Leg 19 of the reference-network walk; queue rank 22. NETWORK
stratum, NON-SAMPLE, no seal. The benchmark artifact for the
2024 American Invitational Mathematics Examination:
huggingface.co/datasets/HuggingFaceH4/aime_2024, repo HEAD
2fe88a2f1091d5048c0f36abc874fb997b3dd99a, last modified
2025-01-26. Held entire: README.md (932 B, sha256
c1d82f78…) and data/train-00000-of-00001.parquet (81,670 B,
sha256 26139847…), with the repo's API record held beside
them (42,925 downloads at the held state); extracted text
p058/aime2024.txt, 140,516 chars / 1,507 lines, read whole.
Snapshot: p058/before.phext = P057 close (sha256 92e1bc7e…,
1,764 entries, 768 concepts), verified first-hand.

**Final: research.phext 1,780 scrolls, 3,897,894 B, sha256
bcdefb07cf317e32352a7664109a6cb200cd07c717b5052a53bc36bacca22442.
Registry 1,780 — True 586 (448 stipulation, 138 verified),
Unknown 1,185 (1,075 attributed, 60 synthesis, 48 open,
2 estimate), False 2, Fiction 7. Concepts 775
(1.2.1–1.2.775). State machines 236 (199 stated,
37 inferred). Questions through Q270. Researchers 301
named + 6 companies. NI 7/775 = 0.0090. EE 614.**

## The work

Not a paper but a benchmark artifact: the MAA's AIME of
February 2024, sittings I and II, thirty problems, published
by HuggingFaceH4 — Hugging Face's in-house research team —
as the 2024 slice of AI-MO's aimo-validation-aime (ninety
problems, AIME 2022–2024), a validation set re-issued as a
test. Every row carries its problem, its worked solution,
its Art of Problem Solving source url, its year, and an
identifier inherited from the parent set (ids 60–89). The
sittings stand in one file, told apart by their urls. The
key's strings are zero-padded to three digits, seven of the
thirty. The book had reported scores against this set
(Chapters 56, 71, 73) without ever filing it.

## Filing

Chapter 76. Seven concepts (1.2.769–1.2.775): the derived
benchmark · the solution-carrying row · the row's
provenance · the zero-padded key · the year pair · the
validation set · the one-file sittings. **Cluster AY
extended — its third paper, and the country's first year
pair**: the founding's test passed identically (a fixed
table of problems and verdicts, published as data); 76.2.1
states the pair's law — the pair separates
examination-invariant content (sittings, contract, grain,
answers) from transcription-layer choices (publisher,
format, row furniture, answer-string form, licence).
**Cluster J weighed and NOT joined** (the walk's fifth
weighing since the crossing): the artifact contains no
mechanism; its key is consulted at grading, after the
judged computation ends — the AY pattern. 1.2.716 remains
J's only resident. Two state machines, both [synthesis]/
inferred (the scoring machine over a furnished key; the
derivation machine, wiki → validation set → slice). No
foundation, no word coined. No restructuring pass due
(next: Paper 060 or 780 concepts; the filing lands on 775).
Questions Q267–Q270: the padding question · the completed
audit question · the parent question · the validation
question. HuggingFaceH4 entered as a company — the sixth
in the book; named researchers unchanged at 301.

## House check (76.1.3, True/verified)

**56 checks, 56 exact, 0 failures.** 41 by kept script
(check_answers.py, check_answers2.py, check_answers3.py;
run record check_run.txt): 11 structural (30 rows; columns
id/problem/solution/answer/url/year; ids 60–89 gapless;
sittings 15+15 by url; all 30 answers bare integers in
[0,999]; seven zero-padded; every row carrying solution +
AoPS url) and **all 30 answers independently re-derived**
— the first benchmark key in the book audited entire
(Chapter 70's audit stopped at 22/30). Instruments: exact
algebra and whole enumeration for 27; field-exact
enumeration in Q(√2,√3) for II-7 (315 rectangles over the
66 vertex-pair lines); a 4M-point root count cross-checked
from the other graph for I-4 (385 = 384 sign changes + the
endpoint root; 6 flagged near-tangencies each verified
adjacent to a genuine crossing, 0 isolated); a numeric
two-angle solve for II-11 (side reads 80.0000 from all
three sides). 15 further checks by declaration through the
moat-prep harness (p058.check, 15/15 PASS): the year-pair
census — sums 8,762 (2024: I 4,573 / II 4,189) vs 8,344
(2025: I 4,383 / II 3,961), means 292.07 vs 278.13, medians
207.5 vs 220.5; 104 twice in the 2024 key (both sitting I),
no repeat in 2025's; four values shared {104, 113, 204,
468}. Caveats at 76.1.4: II-14's stored problem text says
"outside" for BOTH resting cases while its own solution
computes internal (33/4) and external (33/7) — defective
as stored, cannot yield its key read literally; I-14's
stored text underdetermines its figure (the row's resting
side BC nowhere named) — both configurations were read
from the artifact's own solutions, the derivations
themselves independent; the seven zero-padded strings (a
raw-string scorer fails unpadded extractions on 7/30 rows
for every model, uniformly — the Q243 shape scaled); no
licence stated (2025's card said MIT); the parent set's
other 60 problems (2022/2023, ids 0–59) unaudited.

## Author check #66 (76.1.6, True/verified) — NO EVIDENCE

Held material: all phext terms 0; 'coordinate' ×17, all
ordinary mathematics. Built tracker: 'HuggingFaceH4' 0×;
'AIME 2024' 5×, all as the benchmark's name in citing
chapters. Twitter archive (2026-11-21 export) searched
entire: team/set names 0 in tweets and likes; 'HuggingFace'
5× in likes, all generic platform mentions. Web searched
twice: no tie — the one Bickford returned is Douglas
Bickford, a different person, recorded apart.
HuggingFaceH4 = Hugging Face's in-house team → sixth
company in the book. Vector: True +1, Unknown +11.

## Integration and the paragraph rule

18 anchored edits + concepts insert + chapter 76 insert,
all anchors unique (integrate_p058.py mirrors
integrate_p057.py minus E17, no pass falling due). First
run stopped at the E13 assert — P057's researchers file
separates its author paragraphs without blank lines, so
the split-based anchor missed; re-cut to the final
author's paragraph (Maosong Sun) and re-run clean; the
builder is written only at the script's end, so no partial
state existed. Phase A sha 91d28e01…; **paragraph rule:
37/37 markers present** on the Phase A build and again on
the final (verify_paragraphs.py) — every edit, the chapter
heading, the eight section headings, the drawing
paragraph, the seven concept headings.

## Registry proof — TLUF solver

check: **ACCURATE / assumptions: none** (counts match the
extractor's and moat-prep arith's exactly — three
instruments, one registry). preserve: **ACCURATE /
assumptions: none** — 16 additions, 0 transitions, 1,764
unchanged: exactly the pre-registered 16.

**Pre-registered split result:** totals and every status
count EXACT (1,780; True 586 = 448 stip + 138 verified;
Unknown 1,185; open 48; estimate 2; False 2; Fiction 7).
One component pair off by two: attributed 1,075 vs
predicted 1,073, synthesis 60 vs predicted 62 — the
prediction counted 76.1.2 and 76.2.1 as synthesis; the
extractor's standing heading rule files a chapter scroll
as synthesis only when its heading carries the label, as
Chapters 70 and 75 were likewise filed attributed. The
miss is in the prediction's model of the classifier;
owned here and in mastery entry 51.

## Phextura

Conversion (this pass's report): 1,864 scrolls out, 1,780
body, 75 bibliography entries, out sha256 630bfac7…,
questions_missing []. Replay (replay_p058.py): base sync
CLEAN (0/0/0); **16 inserts, 14 replaces, 0 removes**;
compared_same 1,862, compared_diff []; 9 keys minted,
1 bib insert; NI from log = canonical 7/775 = 0.009032.
validate.py GREEN against this pass's conversion report
(content accounted 1,780/1,780; char accounting OK — delta
194,460 = expected; L1 dangling 0; L2 failed 0; warrant
bad targets none; checksum OK). Live shadow advanced:
sha256 22d967e8…; the pass's shadow copy kept as
p058/research-post058.phextura.shadow. (Environment note,
as P054–P057: the converter's xxhash module was absent on
this VM; p054/venv's interpreter supplied it.)

## Mastery entry 51 — WRITTEN, BUILT, PUBLISHED, BLOB-VERIFIED

Backup: p058/mastery-source.pre058.json. Appended to
~/workspace/phext/mastery-source.json (51 entries);
mastery.phext rebuilt, --check CURRENT, 407,874 B, sha256
b52bcf99…, staged at p058/publish/mastery.phext. Published
ONLY via push_tree.py wbic16/agi exo: commit
`6ddde81c379f20561866590ed20df8b1ca53154f`, parent
6d916914 (entry 50's commit). Remote blob verified:
contents API sha df1b1acd84ff96adc8a51aae7d8aa2026eebaa3b
= the staged file's git blob id. Queue rank 22 marked
filed in place (paper/chapter/filed_date added; 624 lines
preserved).

## Cost profile — the leg's second purpose

- **Fetches/searches:** 1 identification search (title +
  team → the HF dataset) + **3 HF fetches** (README,
  parquet, repo API record) + **2 web searches**, both
  author-check legs. Single-threaded, human pace, held
  texts reused throughout. GitHub API + SSH = house
  infrastructure.
- **Held text:** 140,516 chars (the parquet's text dump;
  artifact bytes 82,602 held entire). **Census output:
  7 lines / 200 chars** — the skim's map some **703×**
  smaller than the territory.
- **Checkfile: 15 declarations** (p058.check) vs the
  derivations in **3 kept hand scripts** (41 scripted
  checks) — domain computations outside the harness's
  shapes, named as such at 76.1.3 on Paper 052's
  precedent: the harness carries the census arithmetic;
  the competition problems themselves are the hand work,
  as they were for Chapter 70.
- **Fallbacks (the v2 backlog):** refs extraction —
  returned 0 because the artifact has **no bibliography**
  (not a tool failure): its only outward pointers are the
  30 per-row AoPS urls, classified by hand from the held
  rows; no queue record touched. Table extraction: the
  artifact carries no tables. Two-column section maps:
  no prose source. NOT exercised: the probable-tier
  frontier (no reference list to tier).
- **Phase A arithmetic source: the tool** (moat-prep
  arith before; extractor + arith + solver after — three
  instruments agreeing). Prediction vs measured: totals
  and all status counts exact; the attributed/synthesis
  pair off by two, owned above.
- **Step count:** the standard shape complete, with one
  integrate run restarted before any write (the E13
  anchor, above) and no repeated build cycle; the chapter
  texts were drafted with heading lines from the first
  draft, the predecessor's chapter files (70 and 75) read
  in full before drafting.
