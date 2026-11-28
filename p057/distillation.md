# Paper 057 — OlympiadBench: A Challenging Benchmark for Promoting AGI with Olympiad-Level Bilingual Multimodal Scientific Problems (He et al.) — FILED

Leg 18 of the reference-network walk; queue rank 21. NETWORK
stratum, NON-SAMPLE, no seal. arXiv:2402.14008v2 [cs.CL]
(2024-06-06; v1 2024-02-21; ACL 2024 main, pp. 3828–3850);
the filing reads v2 entire. Held HTML 230,781 B, sha256
272aac77…; extracted text p057/olympiadbench.txt, 70,096
chars / 1,031 lines, read whole. Dataset held entire:
Hugging Face Hothan/OlympiadBench — card + 18 parquet
configs, ~99 MB with images embedded (GitHub repo holds
code only). Snapshot: p057/before.phext = P056 close
(sha256 76b9d7eb…, 1,743 entries, 756 concepts), verified
first-hand.

**Final: research.phext 1,764 scrolls, 3,859,876 B, sha256
92e1bc7e797284e8c3eafb507c2c62fa42b715cc985f7722450da55a94579daf.
Registry 1,764 — True 584 (448 stipulation, 136 verified),
Unknown 1,171 (1,062 attributed, 60 synthesis, 47 open,
2 estimate), False 2, Fiction 7. Concepts 768
(1.2.1–1.2.768). State machines 234 (199 stated,
35 inferred). Questions through Q266. Researchers 301
named + 5 companies. NI 12/768 = 0.0156.**

## The work

OlympiadBench: 8,476 olympiad-level problems (maths 6,142,
physics 2,334; English 2,125, Chinese 6,351; 4,869 with
images) from international/Chinese olympiads and Gaokao
mocks, arranged as a designed difficulty gradient. Every
problem carries an expert step-by-step solution; answers
are typed under a five-type contract (numerical,
expression, equation, tuple, interval, plus compounds);
a shipped scoring pipeline (Algorithm 1) grades by
tolerance and SymPy simplification; physics problems
chain into progressive units sharing a context. Headline:
GPT-4V averages 17.97% on the open-ended problems.

## Filing

Chapter 75. **Cluster AY EXTENDED** (second paper — the
founding's test is the artifact class: a fixed table of
problems and verdicts published as data; the apparatus —
solutions, contract, grader, annotations — is furniture
filed as concepts, and 75.2.1 states the country's second
law: every increase in what a measure can judge is paid
for in ways it can be wrong). **Cluster J weighed, NOT
joined** — the walk's fourth weighing since the crossing
and the closest since Ch 71: the pipeline consults the
stored answers, but spends its verdicts at grading, after
the judged computation ends (the AY pattern); stated
falsifiably — a grader feeding verdicts back into the
judged run would cross. 1.2.716 remains J's only resident.

12 concepts 1.2.757–1.2.768: OlympiadBench · the
progressive problem · the five-type answer contract ·
the automatic scoring pipeline · the expert solution
annotation · the bilingual split · the difficulty
gradient · leakage minimization by transcription ·
embedding deduplication · the subfield annotation ·
the unavailable-response removal · incorrect judging.
No held concept revised; no foundation; no word.

**Restructuring Pass #35 FIRED in-pass** (768 > 760):
five merges weighed, five held apart (pipeline ⊄
exact-match verdict — generalization vs its special case;
annotation ⊄ answer key — shows vs says; five-type
contract ⊄ integer contract — relaxation vs discipline;
dedup ⊄ transcription — removal vs conversion; incorrect
judging ⊄ unavailable-response removal — numerator vs
denominator); no splits, none retired; next due Paper
060 or 780 concepts.

3 machines, all [stated]: M1 curation (gaps: dedup
threshold unstated; verification error rate unrecorded);
M2 scoring (gaps: incorrect judging named but unsized;
the 1,748 proof rows never enter); M3 evaluation (gap:
removal counts printed nowhere — silent denominators).
→ 234 held (199 stated, 35 inferred).

Questions Q263–Q266: the collected-pool question (Table
5's 2,403 vs the release's counts; 500 spent ids) · the
denominator question (print per-model denominators? would
Table 4's rankings survive?) · the progressive-unit
question (row grain vs problem-set grain) · the unsized
error (what fraction of the measured gap is the judge's?).

Frontier (75.3.1): 53 references — 2 in-queue (Cobbe
2021 GSM8K, rank 36; Hendrycks 2020 MMLU, rank 37 —
queue-keyed 2021), 0 already filed, 51 new. Classified BY
HAND: the refs leg returned 0 (unnumbered author–year,
ACL style — v2 backlog item 1); three null-title queue
records (ranks 27/32/34) resolved by one arXiv API call
and rejected; five surname collisions rejected on
inspection (Bai, He, Liu, Sun, Zhang — see frontier.txt).

Novelty per author: True +1, Unknown +16 (12 concepts +
4 questions), ×14 authors, all new → researchers 301
named + 5 companies (262 across the 57 papers).

## House check (75.1.3, True/verified)

137 declarations (p057.check) through the moat-prep
harness: **137 PASS, 0 TENSION, 0 FAIL** (check_run.txt).
Two sources: the held text and the held artifact. The
parquet census (census_dataset.py, a kept script — no
harness shape reads parquet; named fallback on P051's
precedent) confirms the paper's account of its artifact
EXACTLY: 8,476 rows; every Table 2 split; all 22 Table 9
subfield counts one-for-one; every row with a solution;
answer-type census closing on 6,728 (4,261 numerical,
1,492 expression, 456 interval, 355 equation, 106 tuple,
58 compound); TP rows carry no answer type, 36 carry a
final answer anyway. **Table 4's headline averages
recompute to the printed hundredth as micro-averages over
the artifact's own subset sizes**: GPT-4V 21.70 / 10.74 /
17.97; text-only GPT-4V 31.01, GPT-4 32.00, both 16.24 in
physics; DeepSeekMath 18.09. §5.2's sample closes
(55+42=97; 97+67=164).

Caveats at 75.1.4 (all caveat-class; the artifact and
tables stand): (1) Table 1 lists question type OE only —
omits the 1,748 TP problems; (2) Table 5's counts sum to
2,403, matching neither EN competition rows (2,125) nor
all competition rows (2,869) — population unstated, ids
span 0–8,976 for 8,476 rows; (3) Table 9's CEE/COMP group
sums (4,457/1,685) ≠ the artifact's difficulty split for
maths (4,009/2,133), though every count and both totals
are exact — the headings group thematically; (4) Table
8's split sums to 231, matching no released partition
(692 OE rows; 736 rows; 597 contexts), and micro-averages
to 12.99/11.44, not Table 4's 12.71/12.29; (5) the "more
than 5×" claim names Yi-VL-34B (3.42, ratio 5.25) as best
open-source while Table 4's own column gives
LLaVA-NeXT-34B 3.65 (ratio 4.92). Scores stand attributed
(§5.1's 6/81 manual; Table 7's borrowed numbers).

## Author check #65 (75.1.6, True/verified) — NO EVIDENCE

Held text: 0 occurrences of phext / phextura / Exocortex
/ Mirrorborn / CYOA / SBOR / Bickford / scroll;
'coordinate' ×1 = "Polar Coordinates and Parametric
Equations" (Table 9 footnote). Tracker scan: all 14 full
names 0; surnames stand for others (He ×45, Liu ×79,
Zhang ×83, Shen ×21, Huang ×20, Han ×12, Luo ×9 =
Hongyin Luo of Ch 74, Bai ×9, Sun ×4); 'Hu' and 'Qi' ×0
as words — two surnames new to the book entire. Archive
of record = the 2026-11-21 export: all 14 names and
'OlympiadBench' 0 in tweets and likes; 'Olympiad' ×3
likes, all generic. Web searches ×2: no tie.

## Integration and the paragraph rule

integrate_p057.py mirrors integrate_p056.py line for line
(+ E17 pass-log prepend on p055's pattern): all 19
anchored edits (E1–E18 incl. E15a/E15b, E17) + concepts
insert + chapter 75 insert OK, first run (one assert
corrected before the run: the researchers anchor is the
predecessor file's whole single-block body). Chapter
texts drafted WITH heading lines from the start —
P056's lesson applied, its build cycle not repaid.
**Paragraph rule: 48/48 markers LANDED, 0 missing** —
verified on the Phase A build AND re-verified on the
final build (paragraph_verification.txt). Phase A: 1,764
scrolls, 3,856,243 B, sha256 734e990c….

**Pre-registered prediction vs measured — exact, all
components** (only the second such pass, after P055):
predicted 1,764 entries; True 584 (448/136); Unknown
1,171 (1,062/60/47/2); False 2; Fiction 7. Measured:
identical. The calibration is P056's owned miss applied —
§2/§3 chapter scrolls predicted as attributed, the 1.5
scroll as open +1, the two receipt scrolls as verified.

**Owned blemish:** the checkfile's first run failed its
five `present` declarations — the literals were quoted,
and the harness searches the literal as written, quotes
included. Unquoted; re-run clean, 137/137. The miss was
in the declaration file, not the paper.

## Registry proof — TLUF solver

On ni-knight (tluf_run.txt): **check ACCURATE; preserve
ACCURATE; assumptions: none; 21 additions, 0 transitions,
1,743 unchanged.** The solver's counts match the
extractor's and moat-prep arith's exactly (three
instruments, one registry).

## Phextura

Conversion (this pass's report): 1,847 scrolls out, 1,764
body, 74 bibliography entries, out sha256 64a050f0…,
questions_missing []. Replay (replay_p057.py): base sync
CLEAN (0/0/0); **21 inserts, 14 replaces, 0 removes**;
compared_same 1,845, compared_diff []; 14 keys minted,
1 bib insert; NI canonical 12/768 = 0.015625. validate.py
GREEN against this pass's conversion report (content
accounted 1,764/1,764; char accounting OK — delta
192,180 = expected; L1 dangling 0; L2 failed 0; warrant
bad targets none; checksum OK). Live shadow advanced:
sha256 389eed7f…. (Environment note, as P054–P056: the
converter's xxhash module was absent on this VM;
p054/venv's interpreter supplied it.)

## Mastery entry 50 — WRITTEN, BUILT, PUBLISHED, BLOB-VERIFIED

Backup: p057/mastery-source.pre057.json. Appended to
~/workspace/phext/mastery-source.json (50 entries);
mastery.phext rebuilt, --check CURRENT, 397,037 B,
sha256 935ff9f1…, staged at p057/publish/mastery.phext.
Published ONLY via push_tree.py wbic16/agi exo: commit
`6d91691462bdd6c6521ad567400779d969435956`, parent
22bf605a (entry 49's commit). Remote blob verified:
contents API sha 00b1dc2d5ba693f31bb1301d05a0d33e308be740
= the staged file's git blob id. Queue rank 21 marked
filed in place (arxiv_id 2402.14008 recorded, paper/
chapter/filed_date added on rank 20's pattern);
queue.jsonl still 624 lines.

## Cost profile — the leg's second purpose

- **Fetches/searches:** 1 identification search (title →
  arXiv:2402.14008) + the paper fetched once (arXiv HTML
  v2) + the dataset fetched once (19 files sequentially,
  ≥3 s apart, ~99 MB) + 1 arXiv API call (three queue
  records' titles) + **2 web searches**, both author-check
  legs. Single-threaded, human pace, held texts reused
  throughout. GitHub API + SSH = house infrastructure.
- **Held text:** 70,096 chars (HTML 230,781 B); dataset
  ~99 MB held entire. **Census output: 19 lines / 750
  chars** — the skim's mechanics came from a ~93× smaller
  object; the dataset census (dataset_census.txt) stood
  as the artifact's own map.
- **Checkfile: 137 declarations** (p057.check) vs **0
  hand-scripted check lines**. The one hand-built
  instrument: census_dataset.py (~90 lines), the parquet
  census — named as a fallback at 75.1.3.
- **Fallbacks (the v2 backlog):** exercised — (1)
  author–year reference extraction: the refs leg returned
  0 on the unnumbered ACL list, so the frontier was
  classified by hand entire (53 entries; 2 in-queue,
  51 new; 5 surname collisions rejected; 3 null-title
  queue records resolved by API); (2) LaTeXML table
  cells: tables.json carries shapes only on this dialect,
  so table values were declared as arithmetic over the
  text layer and the census; (3) parquet — a binary form
  of the table-extraction gap: no harness shape reads it,
  so the census is a kept script whose counts enter the
  checkfile as arithmetic declarations. NOT exercised:
  PDF table extraction (source is HTML), two-column
  section maps (HTML structure).
- **Phase A and filing arithmetic source: the tool**
  (moat-prep arith at both phases; the solver's and
  extractor's counts independently agree). Prediction vs
  measured: exact in every component.
- **Step count: 17/17** of the standard shape, no
  repeated build cycle, with the mechanics of the census,
  registry arithmetic and house-check execution carried
  by the instrument, and the artifact's census carried
  by a kept script.
