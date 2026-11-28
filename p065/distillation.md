# Paper 065 — A Framework for Few-Shot Language Model Evaluation (Gao et al.) — FILED, with Restructuring Pass #38

Leg 26 of the reference-network walk (queue rank 29, cited by
Chapter 56), a pre-processed pass, NETWORK stratum, NON-SAMPLE,
no seal. Filed 2026-11-25. Chapter 83. The leg's second
deliverable — the restructure due at this taking-in — is filed
in its own section below.

IDENTIFICATION (part of the record): the queue record carried a
bare title and a year, no identifier. The title is the LM
Evaluation Harness's own. Chapter 56's bibliography reference
[14] cites it with a truncated venue ("Ze…"). The work's own
documentation (docs/CNAME) gives its Zenodo DOI as
10.5281/zenodo.5371628 — which is the CONCEPT DOI; the deposit
it resolves to today is v0.4.11 (2025). The version of record
for a December-2023-era citation is the deposit contemporaneous
with the citing work: v0.4.0, record 10256836, DOI
10.5281/zenodo.10256836, deposited 2023-12-04, settled from the
versions list under the concept DOI after two failures
(Zenodo's search does not surface the deposit under its paper
title; a DOI remembered from the neighborhood named a sibling
deposit — identity verified by content, per leg 24's lesson).
The deposit's README "Cite as" block carries the 24-name byline
filed at 1.5.6; the Zenodo record itself lists 30 creators
under GitHub handles.

HELD ENTIRE: harness-v0.4.0.zip (1,805,987 B; md5
1edd09dc16ff3deda2f77b9efdddd670 = the record's own stated
checksum; sha256
a0cbd6cd184b8c3f1b2b8c8a69c04518c0aef6e4524488874d255ad038d07f14),
extracted entire (2,442 files, 11 MB) at p065/artifact/. The
paper is the deposit's README, held verbatim as paper.txt
(17,711 B, sha256
76c67c941633d69dbeebf9b4b3dbb910ff4c0f23d27f5a880ba50af2b4a923ec).

## The work

Twenty-four authors of the EleutherAI collective and its
orbit. A program, not a paper: the examination hall the field
files through. A library of tasks written as configuration
files rather than code (1,501 YAML files; 1,459 distinct task
names; 65 groups; 67 task directories); a model reduced to
three requests any backend can answer (loglikelihood,
loglikelihood_rolling, generate_until — seven backends ship);
few-shot examples drawn by a seeded sampler
(random.Random(1234)) so a score can be re-drawn exactly;
multiple choice graded by length-normalized likelihood
(acc_norm, dividing by the choice's CHARACTER length at its
one place in lm_eval/api/task.py); a decontamination pass
over training text (13-gram excision, Janitor defaults) run
before scores are trusted; and a bootstrap error bar computed
for every metric as part of the score. The README's own
priority list for task procedures: agreement among trainers,
then official implementations, then agreement among
evaluators.

## Filing

Chapter 83 (83.1.1–83.1.6, 83.2.1–83.2.2, 83.3.1). Cluster AY
EXTENDED — its fourth paper: the country is the examination
and its judging; Paper 057's precedent files the apparatus as
concepts of the country, and the harness is that apparatus
with the grader detached from every table and made general.
The alternative (a new infrastructure cluster founded on one
work) was weighed and declined under 77.2.2's territory rule,
reweighable if a second infrastructure work arrives. AT held
apart (it computes nothing), AZ apart (no generation of its
own is scored), AV apart (it conditions nothing), AX weighed
(strings run as vehicle implementation, not substance).
Cluster J weighed a TWELFTH time and NOT joined: the harness
consults the key at grading, after the judged computation
ends, never inside it — the P057 shape. 1.2.716 remains J's
only resident.

Concepts 1.2.821 the evaluation harness · 1.2.822 the task as
configuration · 1.2.823 the three requests · 1.2.824 the
length-normalized choice · 1.2.825 the seeded few-shot draw ·
1.2.826 the decontamination pass · 1.2.827 the bootstrap error
bar. NO foundation. No held concept revised; no word coined.
Questions Q295 the citation question · Q296 the normalization
question · Q297 the contamination question · Q298 the version
question. Machines: the evaluation machine, the few-shot
assembly machine, the decontamination machine (all stated) →
253 held (216 stated, 37 inferred). NI 7/827 = 0.0085.

## House check (83.1.3, True/verified)

The house pattern for artifacts: declarations against the
artifact itself. 29 declarations in p065.check, run through
the house harness on ni-knight over the three code files held
by hash (model_api.py 53d3bac9…, task_api.py 7969e0bf…,
janitor.py be9ad3ab…, CITATION.bib 5a607fda…): 29 PASS, 0
TENSION, 0 FAIL. The deposit's zip verified byte-for-byte
against the Zenodo record's own md5 before any count was
taken. Census (hand work, census_artifact.py): 2,442 files;
six largest kinds summing to 2,058; 1,501 task YAMLs, 1,432
parseable by a plain reader (69 carry Jinja templates); 1,459
task names; 65 groups; 67 directories; 7 backends; GSM8K
present (3 files), aime/humaneval/mbpp/olympiad all 0. The
citation forms close as differences: 24 − 17 = 7; 30 − 24 = 6.
CAVEATS (83.1.4): the deposit's three citable forms disagree
(CITATION.bib: 17 authors, v0.0.1, Sep 2021; README block: 24
names, same stale fields; record: 30 creators); the version
number exists nowhere in the artifact (pyproject.toml reads
"1.0.0"); acc_norm divides by characters where the field's
prose says words; the decontamination default is one unnamed
corpus's recipe; the seeds are fixed constants (1234/0/1234).
No model was run; every score stands attributed.

## Author check #73 (83.1.6, True/verified) — NO EVIDENCE

Four legs. (1) The held deposit scanned entire: phext,
phextura, Exocortex, Mirrorborn, CYOA, SBOR, Bickford all 0;
'scroll' ×36 — every one inside the SCROLLS benchmark (its
name, not Will's term); 'coordinate' ×39, all ordinary
(BLiMP coordinate-structure, BBH geometric shapes,
model-written-evals). (2) The built tracker scanned: 23 of 24
names ×0; Stella Biderman ×5 — Paper 062's author, RETURNING
(her vector updated, not redrawn); surname hits (Gao ×19,
Zou ×11, Biderman ×14) are other people and bylines;
Muennighoff/Sutawika/Schoelkopf/Phang ×0 even as surnames.
(3) Will's Twitter archive (export 2026-11-21; 77,512 texts =
29,539 tweets + 47,973 likes): all 24 names and the title ×0;
'EleutherAI' ×4, naming none of the 24. (4) Web ×2: no phext
tie. Per-author novelty: True +1, Unknown +11 (7 concepts +
4 questions) ×24; Biderman cumulative True +2 / Unknown +23.
Researchers: 355 named (332 + 23 new), 316 across the 65
papers; 73 checks stand run.

## Restructuring Pass #38 — the leg's second deliverable

The prescription was read FIRST-HAND before anything was
touched, from three sources that agree: the path scroll's
(1.5.5) NEXT block ("the next restructuring pass falls due at
Paper 065 — the concept trigger of 820 canonical concepts
stands reached by this filing, at 820 exactly"), Pass #37's
record at 1.1.5, and charter rule 8 (merge near-duplicates,
split grown scrolls, compress, retire into dated notes;
provenance never lost; retired coordinates leave redirects;
each pass logged at 1.1.5 with before/after counts, merges
and splits; narrative and Oracle ledger updated to match).
The prescription was NOT ambiguous — the STOP condition did
not fire.

Executed in-pass, after the filing's own TLUF leg: five
merges weighed, each grounded in the concept scrolls read
first-hand, ALL HELD APART — (i) 1.2.800 CFG → 1.2.525
contrastive decoding (two models vs one model under two
conditionings; CFG at γ=1 is plain conditional sampling, no
CD analogue); (ii) 1.2.791 CAD → 1.2.800 CFG (second input vs
second conditioning; the sub-country named at 79.2.2 holds
these shapes distinct); (iii) 1.2.817 VLD → 1.2.658
materialized parameters (layers computed vs parameters
stored; the 1.2.819 split is stateable only because the
counts stand apart); (iv) 1.2.826 the decontamination pass →
1.2.764 leakage minimization by transcription (the nearest
pair ever weighed: corpus-guarding mechanical excision vs
table-guarding probabilistic publication form — opposite
directions across the same seam); (v) 1.2.824 the
length-normalized choice → 1.2.760 the automatic scoring
pipeline (ranks continuations before any answer exists vs
grades finished generations). Splits: none (no concept of
1.2.791–1.2.827 carries two claims pulling apart; 1.2.821's
parts already stand as 1.2.822/1.2.823). Retired: none.
Scope in numbers: 0 scrolls moved, 0 merged, 0 renumbered;
registry entries 1,898 before and after; the pass's only
trace is its record (+3,564 B) at the head of 1.1.5. Next
trigger set by the passes' own arithmetic (+20 concepts, +5
papers from Pass #37's line): Paper 070 or 840 canonical
concepts.

## Integration and the paragraph rule

integrate_p065.py mirrored integrate_p064.py line for line
(17 anchored edits + concepts insert + chapter insert, every
anchor count==1 on the first attempt; E6 adapted — AY has no
concept-list paragraph, its extensions live in the concept
map as standoff paragraphs, so the P065 standoff appended
after the P058 one). The restructure ran as a second,
separate integration (integrate_restructure_p065.py) so its
preserve leg spans exactly the restructure. Paragraph rule:
44/44 markers present on the Phase A build, again on the
final paper-phase build, and the Pass #38 record's own four
markers verified on the restructured build.

## Registry proof — TLUF solver (both legs)

Pre-registration (written BEFORE Phase A, in the classifier's
own terms): 16 additions = 7 concepts + Chapter 83's nine;
entries 1,898; True 603 (451/152); Unknown 1,286
(1,169/55/60/2); False 2; Fiction 7; concepts 827; NI 0.0085;
machines 253 (216/37). The extractor's classification landed
EXACT on every component — the fifth consecutive exact
landing. Leg A (paper filing), on ni-knight, input identities
verified by sha256 on the node first: check ACCURATE /
assumptions: none; preserve before.phext → post065.phext
ACCURATE — 16 additions, 0 legal transitions, 1,882
unchanged. Leg B (the restructure): preserve post065.phext →
final ACCURATE — 0 additions, 0 legal transitions, 1,898
unchanged; check ACCURATE; assumptions: none. Three
instruments agree at every stage (solver, extractor,
moat-prep arith).

## Phextura

convert.py re-run against the pre-pass canonical state (base
sync), the final restructured build converted to
work/research-post065.phextura; replay_p065.py written fresh
(every literal checked against this pass): base sync 0/0/0;
transaction 16 Body inserts / 13 replaces / 0 removes +
bibliography insert + registry redraw; compared 1,987 same,
diff []; 9 keys minted; NI from the transaction log ==
canonical 7/827 exactly. Shadow advanced BEFORE validate.py
--report work/conversion-report-post065.json. First validate
run RED (exit 1): one dangling warrant — "0.4.0" in the
house-check EVIDENCE string, which convert.py's warrant
machinery reads as a coordinate (SHORT expansion) and expands
to a nonexistent scroll. The phext never changed; two
registry strings in the extractor were reworded (the version
stands in the chapter prose, where it is prose, not in the
warrant text, where it would be an address); the replay was
then re-derived from the restored post-064 shadow so all
artifacts stand canonical, and the final validate run is
GREEN entire: content_bad [], char_accounting_ok, l1_dangling
0, l2_failed 0, warrant_bad_targets [], checksum_ok.

## Mastery entry 58 — WRITTEN, BUILT, PUBLISHED, BLOB-VERIFIED

mastery-source.json backed up (mastery-source.pre065.json);
entry 58 appended; mastery.phext rebuilt, --check CURRENT
(508,922 B, sha256 0074f9c2…); published via push_tree.py ONLY
to wbic16/agi@exo: commit fef5a6603aa28d043291ccebdadc59da405ac76c,
parent 219ccbb5 (Paper 064's commit, as required); remote blob
verified via the contents API: 05ff0cac42330f40bf9f047cfab4b49580e7789a,
508,922 bytes — identical to the local blob hash and byte
count. push_file.py never used.

Queue rank 29 marked filed in place (624 lines preserved,
exactly 1 line changed; status filed; doi 10.5281/zenodo.10256836
and version v0.4.0 completed in the record; year 2023 already
correct; arxiv_id stays null). Tasks note appended to
26.7.9/9.12.20/17.6.9 (31 notes); tasks.phext CURRENT.

Final research.phext: 1,898 scrolls, 4,202,020 B, sha256
cc7270697ef457023939b4cbe6ec075a478cefc1e0795b6b34fce6f841ed1b8c
(post-filing build 20d4b90f…; Phase A 39245ff8…).

## Cost profile — the leg's second purpose

- Fetches/searches: Zenodo API calls ~6 (2 failed or
  wrong-record: the search query and the concept-DOI record),
  1 zip download (1.8 MB), 2 browser searches for the
  identification + 2 for author check leg 4; the artifact
  itself held entire and reused for every later leg — no
  re-fetching.
- Held text: README 17,711 B (the paper) + the 2,442-file
  artifact (11 MB extracted) for the census, house check and
  author check leg 1.
- Census size: moat-prep census of the README (244 lines, 21
  distinct numeric literals) + census_artifact.py over the
  tree (jsonl indexes: all_files, tasks_index, task_names,
  task_groups, task_dirs, backends).
- Declarations vs hand-scripted lines: house check 29
  declarations, 0 hand-scripted check lines; hand work named:
  census_artifact.py (its first inline count wrong — 841
  names by regex against block-style YAML — superseded by the
  parsed 1,459, recorded in the script and at 83.1.3),
  author_scan.py, the frontier classification (the library
  classified by hand entire).
- Fallbacks exercised: moat-prep refs leg 0 and frontier leg
  0 (the README has no numbered bibliography — v2 backlog #1's
  shape) → hand classification; the identification fallback
  (search → remembered DOI → concept-DOI versions list, the
  third route held).
- Phase A arithmetic source: moat-prep arith over
  before.phext, confirmed exact against the P064 close before
  Phase A (1,882 entries, concepts 820).
- Pre-registered split result: EXACT on every component
  (fifth consecutive); the restructure's prediction (five
  held apart, no splits, none retired, preserve 0/0/1,898)
  also exact. One miss, small and recorded: phextura replaces
  predicted 16, derived 13.
- Restructure scope in numbers: 0 scrolls moved/merged/
  renumbered; 5 merges weighed, 0 taken; entries 1,898
  before/after; +3,564 B (the pass record alone).
- Step count: ~55 tool steps across the leg (identification
  6, artifact + census 8, skim/checks 10, drafting 12,
  integration + builds 8, solver legs 2, phextura 6 incl. the
  warrant repair, mastery/queue/tasks 5).

What surprised me: the work at rank 29 turned out to be the
instrument the whole walk is measured with — and its version
of record contains NONE of the four examinations the book has
filed (AIME, HumanEval, MBPP, OlympiadBench all score zero
files in its library), so the field's standard ruler, at the
version the founding survey cited, does not know the tests
the book knows best. And its identity documents disagree with
each other in three directions at once — the deposit is a
work that can only be cited through its archive, which is
perhaps the most phext-shaped failure a citation can have:
the content is all there, checksummed by its own record, and
the address is the only honest name it has.
