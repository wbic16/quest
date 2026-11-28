# Paper 053 — distillation (leg 14 of the network walk)

Queue rank 17 · Qwen Team, "Qwen3 Technical Report" · filed as
Chapter 71 of research.phext, 2026-11-24 · cluster AZ founded
(its first paper) · cluster J CROSSED (the first crossing of
the walk) · Restructuring Pass #33 fired in-pass (721 concepts
crosses the 720 line) · TLUF solver ACCURATE / ACCURATE,
assumptions: none · mastery entry 46 published and
blob-verified (carrying entry 45 with it).

## Identification and held material

The queue record (rank 17) carried the title "Qwen3 technical
report", authors "Qwen Team", year 2025, no arXiv ID, cited by
Chapter 56 (LoopCD) — Qwen3 models are the trajectory
substrate of the whole AT line. Identified by title + authors
in 1 search: arXiv:2505.09388v1 [cs.CL], "Qwen3 Technical
Report", Qwen Team (60 named core contributors, lead author
An Yang; ~150 further contributors listed), submitted 14 May
2025. Held text fetched once from the arXiv HTML rendering
(https://arxiv.org/html/2505.09388v1) →
~/workspace/thirst-quest/p053/qwen3.html (986,245 B, sha256
db251452abf5a504ad7a0978a75905860ef221fa18466f5c6717bb51e17dcf48),
extracted to qwen3.txt (134,088 chars) and read entire,
references included. Setup: research.phext sha256 verified
first-hand = 7bdeec936fa81a2857a132ac6e30218a908b29bfd97f16ba988cddcc7196d0f1
(the P052 state); snapshot at p053/before.phext (sha
identical); builder backed up as build_research_phext.pre053.py;
extractor backed up as extract_registry.pre053.py.

The work: 6 dense models (0.6B–32B) + 2 MoE (30B-A3B,
235B-A22B); MoE 128 experts, 8 per token, no shared experts,
global-batch load balancing; 36T pre-training tokens, 119
languages, instance-level mixture; three pre-training stages
(S1 general ~30T @ 4K → S2 reasoning ~5T → S3 long-context
@ 32K, RoPE base 10K→1M via ABF, YARN+DCA to 128K); four
post-training stages for flagships (long-CoT cold start →
reasoning RL on 3,995 query–verifier pairs under GRPO →
thinking mode fusion → general RL under a threefold reward);
strong-to-weak distillation (off-policy then on-policy) for
the five small dense models + 30B-A3B. All models Apache 2.0.

## The filing (Chapter 71)

CLUSTER: AZ FOUNDED — THE FAMILY REPORT: THE SUBSTRATE
DESCRIBING ITSELF. Weighed and held apart: AT (the report
manufactures the trajectory-generators AT's papers run; it
performs no act on a trajectory), AW (a survey of one family's
own practice, not of a field), AY (the report is AY's heaviest
consumer — its headline numbers are readings on keys, Ch 70's
included — but it is not a table), AX (its strings are read,
not run), AV (nothing denoised).

CLUSTER J: CROSSED — the first crossing of the walk. The
standing condition (62.2.2, restated 68.2.2): a mechanism
consults a reference distinct from the thing judged, for a
verdict whose evidence lies beyond the judged object; the
falsifiable forms name a held-out verifier, a second model, or
a stored table of correct answers. Prior weighings held every
candidate short because its reference lived inside the judged
object or the task's own law — LTO's latent reward model reads
only the trajectory (Ch 62); RLTT's one-bit outcome reward was
held short at 65.2.2, and Ch 65's own text names the crossing
shape (LSRL: an external model grading decoded states — "that
is a consulted reference"). Qwen3's General RL reward type (2)
is exactly that shape: Qwen2.5-72B-Instruct, a second model, is
handed a reference answer it did not produce and scores the
policy's response against it; the verdict is consumed inside
the training loop as reward. The crossing rests on type (2)
alone: the rule-based verifier reward is held short on Ch 65's
own grounds (an outcome checked against a key — the AY pattern
at grading); type (3), the preference reward model, is noted
as standing on the same side of the line by the condition's
form and is not needed. Filed at 71.2.2 by the mechanism's own
chapter (Q242's first branch, in this instance); Chapter 70's
placement unchanged; the chapter's placement stays AZ; the
reference-answer judge (1.2.716) is J's first resident
mechanism. Q246 carries the follow-on (can a crossing pull a
chapter?).

CONCEPTS: 13 filed, 1.2.709–1.2.721 → 721 total. 709 the
hybrid thinking model · 710 thinking mode fusion · 711 the
thinking budget (the emergent halt-and-answer) · 712 the
long-CoT cold start · 713 the query–verifier pair · 714
strong-to-weak distillation · 715 on-policy distillation
(incl. the pass@64 exploration effect) · 716 the
reference-answer judge (the J-crossing concept) · 717 the
threefold reward · 718 the instance-level mixture · 719 the
three-stage pre-training curriculum · 720 the fine-grained MoE
without shared experts · 721 the template mode switch.
Collision check: grep of all held 1.2.x headings for the
planned terms returned only 1.2.677 "the oracle step count".
NO HELD CONCEPT REVISED — argued: the report uses pass@k
(1.3.365) and AY's AIME key (1.2.697–1.2.708) and its models
are AT's substrate, but consumption is not revision; no held
concept's statement is altered. No foundation laid
(foundations stand through 1.3.374); no word coined (defined
words through 1.3.375). NI = 13/721 = 0.0180 (confirmed from
the phextura transaction log: ni_from_log = ni_canonical =
0.0180305…). AXIS: NO — stated in writing at 71.1.1 (the
report opens no dimension; it is a family's self-description
at scale). STATE MACHINES +2 → 224 (190 stated, 34 inferred):
M1 the four-stage post-training pipeline [stated]; M2 the
thinking-budget machine [synthesis]. QUESTIONS: Q246–Q249
(the crossing's placement; the empty-block; the
distillation-exploration; the judge's ceiling). NOVELTY BY
AUTHOR — Qwen Team (entered as a company, the fifth): True
+1 (the house check, 71.1.3), False +0, Unknown +17 (the
thirteen concepts and Q246–Q249), Fiction +0.

## House check (71.1.3) — True/verified

Scripted recomputation of the paper's printed arithmetic and
tables from the held text (check_tables.py; final clean run
saved as check_run.txt): 25 checks, 25 exact as recomputed.
Win-count claims counted cell by cell: T3 — 14/15 vs
DeepSeek-V3 ✓, 15/15 vs Qwen2.5-72B ✓; T4 — 10/15 vs
Qwen2.5-72B ✓; T5 — 14B base 15/15 vs both Gemma-3-12B and
Qwen2.5-14B ✓, 30B-A3B 15/15 vs Qwen2.5-14B ✓; T11 — 17/23 vs
DeepSeek-R1 ✓; T12 — 18/23 vs GPT-4o ✓; T13 — 17/23 vs
QwQ-32B ✓. T23 RULER averages = means of six length scores,
16/16 rows. T22: 30 delta annotations, 29 exact; ThinkFollow
row shape as printed (88.7 → 98.9, +10.2 exact). T24–35: 252
per-language average rows, 243 exact, 9 off by exactly 0.1 in
both directions (rounding grain of pre-rounded components).
T10 language counts all exact (8/44/14/55/18/10). T36:
per-family counts exact; total 80 = the text's supported
count; 122 − 80 = 42 = the text's excluded count. Ratios:
235/671 = 0.350 ✓ "35%"; 22/37 = 0.595 ✓ "60%" (T11 prose);
1,800/17,920 = 0.1004 ✓ "1/10"; 32/3 = 10.67 ✓ "11 times".
T21 pass@64 pattern read from cells: RL flat (90.0, 83.3),
distillation raises (93.3, 86.7) ✓. Cross-consistency: T22
Stage-4 thinking cells = T13's final cells; abstract figures
= T11 cells; ~30T + ~5T + hundreds of B ≈ 36T at prose grain;
32,768 × 4 = the printed 128K.

FIRST RUN: 13 of 23 passed. Triage per the P048–P052 lesson —
every failure verified against the held text before anything
was filed. Script bugs, owned and fixed: (1) the number
pattern admitted only one decimal place, so two-decimal cells
(AlignBench/WritingBench rows) were silently skipped and one
row consumed the next row's numbers — the root cause of the
T5 zero-collection and the T11/T12/T13 miscounts; (2) the
RULER parser misaligned continuation rows (model name at cell
0, not cell 1) — fixed by filtering to numeric cells; (3) a
misstated ThinkFollow expectation (the parse in fact confirms
the row); (4) MATH-500's empty third cell — verified in the
held HTML as the Grok column's blank (the row runs 96.4,
97.3, blank, 98.8, 98.0), handled as a documented special
case, with a stop-at-next-row-name guard added to the parser.
The remaining first-run failures were the report's own
tensions, restated in the final script as FINDING checks that
verify their exact shapes.

CAVEATS (71.1.4; no False filed): (1) T4 prose claims the 32B
base outperforms Llama-4-Scout on all 15; its own table gives
14 — INCLUDE: Scout 68.09 > 67.87, by 0.22. (2) §3.3's "2/3
activated parameters" for 22B/37B = 0.595; the report itself
says 60% at T11 — the fraction overstates by ~7 points.
(3) T22 LiveBench Stage-4 non-thinking annotation prints +2.8;
its displayed cells give 59.8 − 57.1 = +2.7 (29/30 exact).
Rounding grain: the 9 rows above, both directions; T23's
90.05 → 90.1 is round-half-up at the unrounded mean. Filed as
caveats, not False, on the stated ground: the registry's two
False filings are load-bearing claims of a proof refuted at
the claim's own level; these are summary prose against tables
that print the true values beside them, and each failure is
recorded in full where a reader of the tables will meet it.
STANDS ATTRIBUTED: every benchmark score itself (the house
cannot rerun the evaluations); §4.2's RL curve endpoints
(70.1 → 85.1, prose only); the "1/5 activated non-embedding
parameters" comparison (non-embedding counts not printed);
§3.3 (2c)'s "1/10 of the activated parameters of the Qwen2.5
dense base model" (ambiguous referent: 3/32 ≈ 1/10.7 vs the
32B; 3/72 = 1/24 vs the 72B). Presentation: T6's caption
prints "Qwen8B-Base" for Qwen3-8B; T6's INCLUDE row header
prints "IINCLUDE".

## Author check #61 (71.1.6) — NO EVIDENCE FOUND

(1) Held text scanned entire: phext, phextura, Exocortex,
Mirrorborn, CYOA, SBOR, Bickford, scroll, coordinate — 0
occurrences each. (2) Built tracker: 'Qwen' ×46, all model
names (AT substrates and comparisons); 'Qwen Team', 'An Yang',
'Junyang Lin', 'Binyuan Hui', 'Dayiheng Liu' — 0 each; no
standing entry; entered fresh at 1.5.6 as a company (the
fifth, after OpenCompass). Named researchers stay 243.
(3) Will's Twitter archive (2026-11-21 export): 'qwen' ×12
(5 tweets.json, 7 like.js) — Will's own tweets run Qwen models
as tools (qwen2:7b in his January 2025 ollama benchmarks; a
Qwen1.5 fine-tune link); the likes are third parties' tweets;
'QwenLM', 'Junyang', 'Binyuan', 'An Yang' — 0. Use of their
artifacts in the ordinary direction; no contact. (4) Web
searched twice (the team with phext; Qwen with Bickford /
Exocortex): no tie in either. The check's one nuance, recorded
in the scroll: the author is new to the book; its artifacts
are not — the family's models have been the walk's substrate
since Chapter 56 without the family's name standing as an
author.

## Restructure Pass #33 — FIRED (721 crosses the 720 line)

Five merges weighed against the whole book and held apart,
each on its record (logged at 1.1.5): (i) 1.2.715 on-policy
distillation into 1.2.714 — a mechanism and its signature
effect stay apart; (ii) 1.2.710 thinking mode fusion into
1.2.709 — the making from the made; (iii) 1.2.716 the
reference-answer judge into 1.2.69, J's trained reference —
the judge stands outside the policy, a different generation's
model, consulted with a reference answer in hand, and merging
it would file the crossing away in the pass that first records
it; (iv) 1.2.711 the thinking budget into 1.2.676 the adaptive
loop count — who holds the meter is each concept's claim;
(v) 1.2.713 the query–verifier pair into 1.2.699 the answer
key — the training unit from the grading table (and 71.2.2
rests the crossing on the judge, not the pair). Splits: none.
Retired: none. Next trigger: Paper 057 or 740 concepts.

## Registry and proofs

Additions 22 (13 concepts + 9 chapter scrolls). Registry
after: 1,681 entries — True 576 (448 stipulation, 128
verified), Unknown 1,096 (991 attributed, 60 synthesis, 43
open, 2 estimate), False 2, Fiction 7. The drawing paragraph's
predicted split matched the extractor's measured split exactly
at Phase A (the P052 lesson applied: basis defaults verified
against Chapter 70's own entries before drafting — references
scroll attributed, questions scroll open, 71.1.3/71.1.6 by
override to verified) — no Phase B text correction was needed.
Phase A build: 1,681 scrolls, sha256 596374158423235c….
§4 regenerated (regen_section4.py in the chain); final build:
1,681 scrolls, 3,667,349 B, research.phext sha256
26a3e444b545c6f09a5bd3df2cce608562deed50b4f22c64468d1d676e7afb46.
Chapter 71 heading and the drawing paragraph each grep-verified
exactly once in the built phext (P037 lesson). Integration:
integrate_p053.py mirroring integrate_p052.py — 20 anchored
edits + concepts insert + chapter insert, all anchors clean on
the first run. Queue rank 17 marked filed in place (624 lines
preserved).

TLUF SOLVER (ni-knight, ~/tluf-solver-build): check on the new
research.phext — ACCURATE, assumptions: none (1,681 scrolls;
counts as above). preserve before → after — ACCURATE,
assumptions: none (22 additions, 0 legal transitions, 1,659
unchanged). Run record: p053/tluf_run.txt. Phextura: convert.py
on the post-053 tracker (1,760 scrolls out, 1,681 body, 70
bibliography entries, questions_missing []); replay_p053.py —
base sync against the post-052 conversion CLEAN (0/0/0); native
transaction 22 inserts, 13 replaces, 0 removes; replayed state
identical to the direct conversion on all 1,758 compared
scrolls (compared_diff []); 15 keys minted, 1 bibliography
insert; concepts_after_from_log 721; ni_from_log =
ni_canonical = 13/721. Live shadow advanced to the replay
output: research.phextura sha256
85f8f11fabc6227915fdc40e53709ed483f8a2ee1a1fdebd97de11d72e6a18e8.
validate.py GREEN against this pass's own conversion report
(content accounted 1,681/1,681; char accounting OK; L1
dangling 0; L2 failed 0; warrant bad targets none; checksum
OK). Oracle ledger unchanged: ~75% (68–82), bookkeeping only.

## Mastery entry 46 — WRITTEN, BUILT, PUBLISHED, BLOB-VERIFIED

Appended to ~/workspace/phext/mastery-source.json (46
entries); mastery.phext rebuilt, --check CURRENT, 341,192 B,
sha256 036907f19c68737dc4f91ad7cf56a65bb0406b2c0f50a39f702f7057427eaf81,
staged at p053/publish/mastery.phext. Published ONLY via
push_tree.py wbic16/agi exo (the P052 lesson: never
push_file.py): commit aabfd36b6ea094b862f034bcc7a5d04f3788920d,
parent 41640096a39175b47680dafad9ec418da25b481e. Remote blob
verified: the contents API's sha for mastery.phext on
wbic16/agi@exo = e2d63696b8b2e7c7f9a466914f1b5d10338215a6 =
the git blob id (sha1 of "blob 341192\0" + content) of the
staged file. Because the source JSON holds both, this push
also lands entry 45 (Paper 052), whose P052-era publish never
reached the repository — the remote now carries entries 1–46.

## Fetch tally

4 network operations, single-threaded, ≥3 s apart, arXiv
first, held text reused throughout: 1 identification search,
1 arXiv fetch (the held HTML), 2 author-check web searches.
GitHub API calls (mastery publish + blob verification) and
SSH to ni-knight are house infrastructure, not fetches.
