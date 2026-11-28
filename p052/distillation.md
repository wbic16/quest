# Paper 052 — distillation (leg 13 of the network walk)

Queue rank 16 of ~/workspace/thirst-quest/network/queue.jsonl:
{"rank": 16, "key": "w:opencompass|2025|aime 2025", "title":
"AIME 2025", "authors": "OpenCompass", "year": 2025,
"arxiv_id": null, "cited_by_chapters": [56], "status":
"queued"} — marked filed in place (Paper 052, chapter 70,
filed_date 2026-11-24); the file keeps its 624 lines.

## Identification and held material

The record carried no identifier; identified by title +
organization in one search as the Hugging Face dataset
opencompass/AIME2025 — the American Invitational Mathematics
Examination 2025, sittings I & II, transcribed as data.
Held entire, in ~/workspace/thirst-quest/p052/:
- README.md (448 B, sha256
  43ac9ef26311be77671372031a242d031858ba836a6d79f323a1bac748e012ac)
- aime2025-I.jsonl (5,764 B, sha256
  b91b3c96f05d9635d2a0692b124ebe023c1ff59cb19c074275e6c4b349d0659e),
  15 rows
- aime2025-II.jsonl (6,285 B, sha256
  16a2dcfbbf9db1b11f8a69a3ba5e4cac73e3641b19a37e2307e9c12240bbed5e),
  15 rows
- dataset_api.json (repo HEAD
  a6ad95f611d72cf628a80b58bd0432ef6638f958, lastModified
  2025-02-25, license MIT, 12,318 downloads at fetch)
Read entire. Before-state: research.phext sha256 verified
179489986a61cd4d44c09eb8ac9e594cbddb762506e5190762a8109046710b02
before copying to p052/before.phext; builder backed up as
build_research_phext.pre052.py.

## The filing (Chapter 70)

- Cluster AY FOUNDED — "THE ANSWER KEY: THE MEASURE AS A
  FIXED TABLE", first paper. AT held apart (the artifact
  performs no act; it is the yardstick AT's papers report
  against — the citing Chapter 56 is AT's founding paper).
  O weighed and held apart (the key is the held-out material
  O's criteria consume, not a criterion). AV, AW held apart;
  AX held apart (its strings run; these are compared); AK
  brushed.
- Cluster J weighed from the reference's side: NOT CROSSED.
  The key is literally the third device 68.2.2's falsifiable
  statement names, but the crossing condition governs
  mechanisms inside a work; this work has none. The seam now
  has a reference-side resident; Q242 keeps it open.
  Falsifiable restatement: a mechanism consulting such a
  table mid-computation, rather than at grading, crosses.
- 12 concepts, 1.2.697–1.2.708: the benchmark artifact; the
  integer answer contract; the answer key; the exact-match
  verdict; the two sittings; the transcribed examination;
  the measure's half-life; the measure as training data
  (receipt: violetxi/single-turn-eval-meta_feedback carries
  this artifact's rows as scored RL training samples, 32
  generations per problem); the thirty-problem grain; the
  bare row; the sitting order; the key's borrowed authority.
- No held concept revised (argued: the book used measures
  for 51 papers and filed none; 1.3.365 pass@k is used, not
  revised). No foundation laid, no word coined. Axis: NO.
- NI = 12/708 = 0.0169.
- State machines +2, both [synthesis] → 222 (189 stated,
  33 inferred): the scoring machine (EXTRACT → COMPARE →
  COUNT; gaps: unextractable right answer, malformed key
  row); the circulation machine (FRESH → CIRCULATING →
  ABSORBED; no transition back; absorption invisible from
  the artifact).
- Questions Q242–Q245: the seam question; the malformed-row
  question; the decay question; the unrecomputed question.
- Caveats (70.1.4): II-5's stored answer string is
  `336^\circ` — the only one of 30 not a bare integer, its
  numeric content verified; eight answers stand attributed
  (I-12, I-13, I-14, II-6, II-12, II-13, II-14, II-15); no
  solutions or per-row provenance; the artifact is a living
  repo, not a versioned preprint; the sittings' parity is
  the examination's claim; the downloads figure is the
  platform's counter.

## House check (70.1.3) — True/verified

check_answers.py; clean run record check_run.txt. 29
checks, 29 exact: 7 structural (rows 15+15; keys exactly
{question, answer}; 29 bare-integer answers in [0,999]; 30
distinct questions; repo inventory exactly
{.gitattributes, README.md, two .jsonl}; card configs + MIT
license; Chapter 57's case-study answer 821 found standing
in the tracker, matching sitting I's pairing problem) plus
22 of 30 answers independently re-derived from the problem
statements, all exact (I: #1–11, #15; II: #1–5, #7–11).
Highlights: I-2's sin θ = 6/13 falls out of the given
quadrilateral area 288; I-11's 35 intersection ordinates
sum exactly to (1+5√185)/68 → 259; II-9 turns on sin(5x)=0
having nine roots in the interval, not ten (n=139, t=10 →
149); II-11's diameter step contributes exactly one
matching (total 113); II-5's arcs compute to 336.0.

The script's first run failed 4 checks — all four the
script's own bugs (II-7's probability denominator 2^15−1
instead of 2^15; II-9's negative-sine branch missing its
period offset, −6 roots; II-11's s=12 step counted as 2^12
matchings instead of 1; I-11's sum extraction dropping the
constant term), corrected against the problems and re-run
clean, per the P048–P051 lesson. Owned plainly: the clean
re-run overwrote the first run's check_run.txt; the four
failures survive only as enumerated here and at 70.1.3.

## Author check #60 (70.1.6) — NO EVIDENCE FOUND

Held material scanned (no phext term of Will's; "coordinate"
×4 in file I, all ordinary mathematics); built tracker
scanned — "OpenCompass" occurs 0 times before this chapter
(the artifact entered the queue from Chapter 56's paper's
held bibliography, not the chapter scrolls); Will's Twitter
archive searched entire (29,539 tweets; likes, follower,
following, DMs, community tweets — 0 occurrences); two web
searches — no tie. The one "Bickford" in the returns is
Freddie Bickford Smith (Oxford ML researcher), a different
person, recorded apart. OpenCompass entered at 1.5.6 as a
company (the fourth); named researchers stay 243. Novelty
by author — OpenCompass: True +1, False +0, Unknown +16,
Fiction +0.

## Restructure Pass #32 — FIRED (708 crosses the 700 line)

Merges NONE — five weighed and held apart: 1.2.704 into
1.2.703 (decay is passive; absorption is an act with an
agent and a receipt); 1.2.699 into 1.2.69 (J's reference is
trained/frozen/inside the computation, the key
authored/published/outside it — the distance is the seam
itself); 1.2.700 into 1.3.365 (pass@k is a statistic over
verdicts; the verdict is the single trial's rule); 1.2.705
into 1.2.111 (the grain is a property of one set's size,
not the hold-back procedure); 1.2.701 into 1.2.706 (form is
not partition). Splits NONE; retired NONE. Next trigger:
Paper 057 or 720 canonical concepts.

## Registry and proofs

- Predicted split at first build was wrong by one in each
  direction (I had 70.3.1 as True/stipulation and 70.1.5 as
  Unknown/attributed; the extractor's defaults give the
  references scroll attributed and the questions scroll
  open — verified against Chapter 69's own entries).
  Drawing paragraph corrected at Phase A and rebuilt; the
  paragraph in the phext carries the measured numbers.
  Entry total (1,659) was right from the first build.
- Registry after: 1,659 entries — True 574 (448
  stipulation, 126 verified), Unknown 1,076 (972
  attributed, 60 synthesis, 42 open, 2 estimate), False 2,
  Fiction 7. Additions 21 (12 concepts + 9 chapter scrolls).
  Phase A and Phase B extractions identical.
- research.phext sha256 after:
  7bdeec936fa81a2857a132ac6e30218a908b29bfd97f16ba988cddcc7196d0f1
  (1,659 scrolls, 3,619,058 bytes). Drawing paragraph and
  Chapter 70 heading each grep-verified exactly once.
- TLUF solver (ni-knight, run record tluf_run.txt): check
  ACCURATE; preserve ACCURATE (21 additions, no transitions,
  1,638 unchanged); assumptions: none — both as printed.
  Note: the first transfer attempt failed on SSH host-key
  verification (this VM's known_hosts had been wiped); the
  repair per TOOLS.md was one -o
  StrictHostKeyChecking=accept-new connection, after which
  the mirrored script ran clean.
- Phextura: conversion work/research-post052.phextura
  (sha256 10db366f…; 1,659 body scrolls; questions_missing
  []); replay_p052.py — base sync clean 0/0/0 against
  work/research-post051.phextura; transaction 21 inserts /
  14 replaces / 0 removes; compared_diff []; 14 keys
  minted, 1 bibliography insert; NI from the transaction
  log = canonical 12/708 = 0.0169. Live shadow advanced to
  the replay output, sha256
  3c89db49c8a0e5576079c3d930321377489ccefc199663bac9434601b799ac97.
  validate.py GREEN entire against this pass's own
  conversion report (char accounting exact, 0 dangling, L2
  0 failed, checksum recomputed equal). The phextura
  scripts run under the house venv
  (~/workspace/research-tracker/phextura/.venv) — the system
  Python lacks xxhash.
- Singular audit: residual 0, no admissions needed.

## Mastery entry 45 — WRITTEN AND BUILT, PUBLISH NOT LANDED

Entry 45 appended to ~/workspace/phext/mastery-source.json
(45 entries); mastery.phext rebuilt and --check CURRENT,
sha256 e9c759c72e8247544af616cbf6e8ae1220878c39c7aaea5c1e74bb95087c9ea1,
staged at p052/publish/mastery.phext. The publish leg did
NOT land from this subagent session: two runs of the
house push helper (custom.github/bin/push_file.py, exo,
mastery.phext, force disabled) each reported success with
a self-consistent commit chain (4dc1ca76… on parent
b6433253…, then bf96c11b… on parent 4dc1ca76…), yet
wbic16/agi@exo still stands at Paper 051's commit
8fcbfccc75dca21dfabfe6efe281e774eb173d4b, the mastery blob
there is still the P051 blob (315,365 bytes, eeac8a07…),
and neither reported commit resolves through the API
(404). The write path's reported success does not reach
the branch as read back — consistent with the connector's
surrogate-credential writes being simulated rather than
executed in this subagent context; the mechanism was not
established beyond that observation. To land it, re-run
from the main agent context:

  cd ~/workspace/custom-connectors/custom.github/bin
  python3 push_file.py exo mastery.phext ~/workspace/thirst-quest/p052/publish/mastery.phext "Mastery entry 45 — Paper 052: AIME 2025 (OpenCompass), leg 13 of the network walk; cluster AY founded; the key re-derived by the house"

then verify: fetch mastery.phext@exo and check sha256 =
e9c759c7… (326,023 bytes), parent = 8fcbfccc….

## Fetch tally

7 network operations: 1 identification search + 1 HF API
fetch + 3 file fetches + 2 author-check web searches.
Single-threaded, ≥3 s between fetches, held text fetched
once. (GitHub API calls for the mastery leg and SSH to
ni-knight for the solver leg are house infrastructure, not
fetches of the work.)
