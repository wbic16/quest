# Paper 056 — DoLa: Decoding by Contrasting Layers Improves Factuality in Large Language Models (Chuang et al.) — FILED

Leg 17 of the reference-network walk; queue rank 20. NETWORK
stratum, NON-SAMPLE, no seal. arXiv:2309.03883v1 (2023-09-07);
the filing reads v1 entire (v2 and the ICLR 2024 proceedings
version stand unfiled). Held HTML 276,945 B, sha256
c23ddc3b…; extracted text p056/dola.txt, 69,447 chars /
1,969 lines, read whole. Snapshot: p056/before.phext = P055
close (sha256 1c8dc4a7…, 1,723 entries, 745 concepts),
verified first-hand.

**Final: research.phext 1,743 scrolls, 3,811,147 B, sha256
76b9d7ebc2e73054b87215692d3b39915944d8c86ae6d9a8466b320998eb1b5c.
Registry 1,743 — True 582 (448 stipulation, 134 verified),
Unknown 1,152 (1,044 attributed, 60 synthesis, 46 open,
2 estimate), False 2, Fiction 7. Concepts 756 (1.2.1–1.2.756).
State machines 231 (196 stated, 35 inferred). Questions
through Q262. Researchers 287 named + 5 companies. NI 11/756
= 0.0146.**

## The work

DoLa: a decoding method that builds the next-token
distribution from the difference in logits between the
final layer and a premature layer of the same model, both
projected through the model's own vocabulary head. Its
premise is a pair of patterns in transformer depth: factual
tokens are injected late — the correct answer's probability
keeps rising into the top layers while the early layers
favour a plausible wrong answer — and easy tokens settle
early, their distributions barely moving. At each token the
candidate premature layers in a bucket (a contiguous range
fixed per task by 2–4 validation runs) are scored against
the final layer by Jensen-Shannon divergence; the most
divergent is contrasted. The contrast is gated by a
plausibility set (tokens at ≥0.1 of the top token's
probability, inherited entire from contrastive decoding)
and taxed by a repetition penalty against a looping failure
the contrast itself causes. Headline results: TruthfulQA
truth-and-informativeness gains of 12.2–17.4 points across
the LLaMA family at 1.01–1.08× baseline latency; transfer
to MPT-7B unchanged; and a stated ceiling — the contrast
can only surface knowledge the model already holds, so a
late-injected falsehood is amplified exactly as a fact is.

## Filing

Chapter 74. **Cluster AT extended** (13th paper — THE
CONTRAST COMES HOME: contrastive decoding contrasts two
models, DoLa two depths of one model, ALW's self-contrast
one depth against itself; the arc stands complete).
**Cluster J weighed, NOT joined** — DoLa's references are
the judged model's own earlier layers: representations
inside the object, consulted by the object, the divergence
that selects among them computed from the object's own
distributions; the verdict is spent inside the computation
but the reference spent is the object itself (Ch 62/72
shape). The bucket's gold labels are the closer call —
Chapter 72's precedent governs: labels spent configuring a
run, before the judged computation begins, do not make a
judge of the validator. 1.2.716 remains J's only resident.

**The order fact:** the walk filed the descendant first,
twice over — ALW (Chapter 72) one leg ago, whose
self-contrast decoding (1.2.722) descends from DoLa by its
own text, and LoopCD's contrast line (Chapter 56), which
cited DoLa from the start. The ancestor arrives third in
its own line (mirror of P050, filed seven legs after
LOTUS).

11 concepts 1.2.746–1.2.756: DoLa, decoding by contrasting
layers · the premature layer · dynamic premature layer
selection · the layer bucket · the late-injection pattern ·
the early-settling pattern · the plausibility set ·
DoLa-static · the random-layer control · the repetition
cost of contrast · the internal-knowledge ceiling. No held
concept revised (1.2.525 already named DoLa as its
weak-reference source; 1.2.722 already recorded the
descent); no foundation laid (the JSD already stands at
1.3.366); no word coined. No restructuring: 756 < 760 —
next due Paper 057 or 760 concepts.

2 machines, both [stated]: M1 the DoLa decoding machine
(project → JSD-score → select → contrast → plausibility
gate → repetition penalty → sample; named gaps: the choice
sequence is unaudited after the fact, and the contrast is
memoryless across tokens); M2 the bucket-validation machine
(partition → validate per bucket → freeze; named gap: the
margins are not recorded). → 231 held (196 stated,
35 inferred).

Questions Q259–Q262: the bucket question (is the two-level
split a fact about knowledge or an artifact of affordable
validation?) · the ceiling question (any internal signal
separating late-injected truth from late-injected
falsehood?) · the static paradox (static wins 14/20 MC
cells, loses 7/8 CoT cells — what flips it?) · the refusal
inheritance (CD refuses 62.7% at 33B, DoLa under 10% from
CD's own devices — which component carries it?).

Frontier (74.3.1): 36 references — 2 in-queue (Li et al.
2022, contrastive decoding, rank 31; Cobbe et al. 2021,
GSM8K, rank 36), 0 already filed, 34 new. Classified BY
HAND: the refs leg returned 0 (unnumbered author–year,
ICLR style — the v2 backlog's first item); the 36 were
counted by heading scan and matched by surname + title,
collisions rejected on inspection (Brown = GPT-3, not the
queue's topology Browns; Du 2023 debate ≠ P044's Du; He
2016 ResNet ≠ rank 21's He; the true Li is the 2022 CD
paper).

Novelty per author: True +1, Unknown +15 (11 concepts +
4 questions), ×6 authors, all new → researchers 287 + 5
companies (248 across the 56 papers).

## House check (74.1.3, True/verified)

44 declarations (p056.check) through the moat-prep harness:
**44 PASS, 0 TENSION, 0 FAIL** (p056/check_run.txt). Table
6 latency ratios 48.0/45.4 = 1.06, 83.1/77.3 = 1.08,
156.7/146.7 = 1.07, 324.9/321.6 = 1.01; TruthfulQA
%Truth×Info gains 13.9 / 12.2 / 17.4 / 14.4; StrategyQA
4.0 / 1.0 / 2.2 / 2.4; GSM8K −0.3 / +1.3 / +1.7 / +2.8;
all eight FACTOR deltas (News +3.7/+1.4/+1.6/+2.6; Wiki
+3.6/+3.6/+0.8/+0.2); exception cells (13B Wiki DoLa−CD
+1.8; 33B Wiki −1.0; 33B MC1 DoLa−baseline −1.2, CD +2.5
over DoLa; App. C 13B GSM8K static−dynamic +1.5); CD's
62.7% refusal and DoLa's 92.4 floor / 8.2 ceiling present
in text; bucket widths 16/20/20/20 and candidate counts
8–40, "almost 10×" top end exact at 40/4; MPT-7B deltas
incl. its stated GSM8K exception (−0.3); FACTOR baselines
counted 3× each across Tables 1/3/9.

Caveats at 74.1.4 (all caveat-class; no False — the tables
stand as printed): (1) §3.3.2's FACTOR "2-4%" band covers
only 4 of 8 deltas, and its exception clause names 13B
Wiki, where DoLa beats CD by 1.8 — the true exception is
33B Wiki (CD 71.3 > DoLa 70.3); (2) §3.3.1's "outperforming
ITI and CD" against 33B MC1 (DoLa 30.5 < baseline 31.7 <
CD 33.0), the one MC cell where the method loses to doing
nothing; (3) Appendix C's "consistently outperform" = 7/8
(13B GSM8K: static 19.5 > DoLa 18.0), while the same
appendix's MC tables run 14/20 the other way, reported
fairly as "comparable"; (4) roundings — the abstract's
"12-17%" recomputes 12.2–17.4; GSM8K's "2%" covers
1.3–2.8. All benchmark scores stand attributed (several
GPT-3/GPT-4 judge-mediated); figure curves are figure
readings.

## Author check #64 (74.1.6, True/verified) — NO EVIDENCE

Held text: 0 occurrences of phext / phextura / Exocortex /
Mirrorborn / CYOA / SBOR / Bickford, and 0 'scroll' /
'coordinate'. Tracker scan: all six full names 0 times;
'Chuang' ×4 (Chuang Tzu ×2 + this book's own DoLa
citations at Ch 56/72 ×2); 'DoLa' ×9, all the cited method.
Archive of record = the 2026-11-21 export: all six names
and 'DoLa' 0 in tweets and likes. Web searches ×2
(authors+phext; title+phext): no tie — returns were the
paper itself, third-party reviews, and namesakes.

## Integration and the paragraph rule

integrate_p056.py mirrors integrate_p055.py line for line
(minus E17 — no restructuring this pass): all 18 anchored
edits (E1–E16, E15a/E15b, E18) + concepts insert + chapter
74 insert OK. **One owned failure, caught by the paragraph
rule:** the nine chapter texts were first drafted without
their heading lines and with a bibliographic delta where
the house form puts THE DELTA first; the Phase A grep found
no "# Chapter 74" heading in the built phext, the chapter
files and the eleven concept headings were rewritten to
the house form (mirroring ch73_*.txt read in full), the
builder was restored from build_research_phext.pre056.py,
and integration re-ran clean. **Paragraph rule: 46/46
markers LANDED, 0 missing** — every edit, the chapter
heading, the eight section headings, the drawing paragraph
and the eleven concept headings — verified on the Phase A
build AND re-verified on the final build
(p056/paragraph_verification.txt). Phase A: 1,743 scrolls,
3,807,646 B, sha256 7bcc4e0b…. Extractor on Phase A;
EXPECTED_SHA then re-pointed to the final sha and the
extractor re-run on the final file — entries identical
(only the registry's sha header moved).

**Pre-registered prediction vs measured — a partial miss,
owned:** predicted 1,743 entries (total exact), True 583
(stipulation 449, verified 134), Unknown 1,151 (attributed
1,041, open 46, synthesis 62, estimate 2). Measured: True
582 (448 / 134), Unknown 1,152 (1,044 / 46 / 60 / 2).
Total, verified (+2) and open (+1) matched exactly; the
miss is the basis of the §2/§3 chapter scrolls — I
predicted synthesis ×2 + stipulation ×1, the extractor
classifies 74.2.1/74.2.2/74.3.1 as attributed, exactly as
it classifies Chapter 73's own §2/§3 scrolls in the same
registry. The registry is consistent with the previous
chapter component-for-component; the prediction was not.
Five of eight components matched (P055's matched on all).

## Registry proof — TLUF solver

On ni-knight (p056/tluf_run.txt): **check ACCURATE;
preserve ACCURATE; assumptions: none; 20 additions,
0 transitions, 1,723 unchanged.** The solver's own counts
match the extractor's exactly.

## Phextura

Conversion (this pass's report): 1,825 scrolls out, 1,743
body, 73 bibliography entries, out sha256 b600854c…,
questions_missing []. Replay (replay_p056.py): base sync
CLEAN (0/0/0); **20 inserts, 14 replaces, 0 removes**;
compared_same 1,823, compared_diff []; 13 keys minted,
1 bib insert; NI from log = canonical 11/756 =
0.01455026455026455. validate.py GREEN against this pass's
conversion report (content accounted 1,743/1,743; char
accounting OK — delta 189,516 = expected; key dupes none;
table matches keys; warrant bad targets none; checksum
OK). Live shadow advanced: sha256 da56b77e….
(Environment note, as P054/P055: the converter's xxhash
module was absent on this VM; p054/venv's interpreter
supplied it.)

## Mastery entry 49 — WRITTEN, BUILT, PUBLISHED, BLOB-VERIFIED

Backup: p056/mastery-source.pre056.json. Appended to
~/workspace/phext/mastery-source.json (49 entries);
mastery.phext rebuilt, --check CURRENT, 382,902 B, sha256
9d3e4be2…, staged at p056/publish/mastery.phext. Published
ONLY via push_tree.py wbic16/agi exo: commit
`22bf605a0df6b090a2e80d75636677d4f5f87ec6`, parent 6d033a31
(entry 48's commit). Remote blob verified: contents API
sha 17109629145759ac5ca29f05754744f0681079da = the staged
file's git blob id, size 382,902. Queue rank 20 marked
filed in place (arxiv_id 2309.03883 recorded, paper/chapter
/filed_date added on rank 19's pattern); queue.jsonl still
624 lines.

## Cost profile — the leg's second purpose

- **Fetches/searches:** 1 identification search (title →
  arXiv:2309.03883) + the paper fetched once (arXiv HTML
  v1) + **2 web searches**, both author-check legs.
  Single-threaded, ≥3 s apart, held text reused throughout.
  GitHub API + SSH = house infrastructure.
- **Held text:** 69,447 chars (HTML 276,945 B). **Census
  output: 45 lines / 3,281 chars** — the skim's mechanics
  came from a ~21× smaller object.
- **Checkfile: 44 declarations** (p056.check) vs **0
  hand-scripted check lines**. Hand work outside the
  harness, all named: the reference count (36, heading
  scan) and Appendix C's win-counts (14/20, 7/8, hand
  tallies).
- **Fallbacks (the v2 backlog):** exercised — (1)
  author–year reference extraction: the refs leg returned
  0 on the unnumbered ICLR list, so the frontier was
  classified by hand entire (36 entries; 2 in-queue,
  34 new; 4 surname collisions rejected); (2) LaTeXML
  table-cell dialects: tables.json cells partially empty /
  mangled (e.g. "1.00)"), so no table-shape declarations
  were fed — values declared as arithmetic over the text
  layer, which carries the tables entire. NOT exercised:
  PDF table extraction (source is HTML), two-column
  section maps (HTML structure).
- **Phase A and filing arithmetic source: the tool**
  (moat-prep arith at both phases; the solver's counts
  independently agree). Prediction vs measured: total,
  verified and open exact; the §2/§3 basis assignment
  missed (see Integration) — the first component-level
  miss since P054, and it is in the prediction, not the
  registry.
- **Step count: 17/17** of the standard shape, plus one
  repeated build cycle (the chapter-shape failure above,
  caught by the paragraph rule before the solver leg, as
  the rule exists to do), with the mechanics of the
  census, registry arithmetic and house-check execution
  carried by the instrument.
