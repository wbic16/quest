# Paper 064 — Beyond Parameters: Exploring Virtual Logic Depth for Scaling Laws (Zhu et al.) — FILED

Leg 25 of the reference-network walk; queue rank 28. NETWORK
stratum, NON-SAMPLE, no seal. "Beyond Parameters: Exploring
Virtual Logic Depth for Scaling Laws" — Ruike Zhu, Hanwen
Zhang, Kevin Li, Tianyu Shi, Yiqun Duan, Chi Wang, Tianyi
Zhou, Arindam Banerjee, Zengyi Qin (University of Maryland;
University of Minnesota; UNC Chapel Hill; University of
Chicago; independent), arXiv:2506.18233v3 (submitted
23 Jun 2025; last revised 12 Oct 2025; under review at
ICLR 2026), cited by Chapter 56 (LoopCD). The queue record's
year was wrong (2023 for a paper of 2025) and stands
corrected at the marking; v1 stood under the title "The 4th
Dimension for Scaling Model Size" with six authors. Held
entire: the arXiv HTML (271,935 B, sha256
1a317a3c146e42a730faf6044235bfb5f6bd44c6fa6bfcdffc23504d59bdcc20)
and its text layer (67,674 B / 1,554 lines, sha256
6c1e39b671ae5c0a6be031f03beeefe314201b6dab86bc872c7eacee45894a63),
fetched once at human pace under the netizen rule (one failed
arXiv API call, one abs-page read, one curl of the HTML).
Tables read from the held HTML's extraction (12 tables; the
real seven at indices 5–11); the text layer carries none.

Final research.phext sha256
5eb1cbbe40d08cbfc18f507039e58c68f03a05c71b424c84c86eb22d71ded8dc
(4,150,892 B, 1,882 scrolls). Registry after: 1,882 entries —
True 601 (451 stipulation, 150 verified), Unknown 1,272
(1,156 attributed, 54 open, 60 synthesis, 2 estimate),
False 2, Fiction 7. Concepts 820. NI 4/820 = 0.0049.
Machines 250 (213 stated, 37 inferred). Researchers 332
named + 6 companies (293 across 64 papers). Author checks
72. EE 631.

## The work

The paper asks what a transformer gains when its layers are
run again — parameters fixed, compute spent on repetition —
and answers with a quantity, a split, and a measure. The
quantity is virtual logical depth (VLD): effective depth =
base layers × the reuse factor under the sequence pattern
(the paper's ×k counts ADDED passes — a ×2 reuse of 4 layers
is an effective depth of 12, not 8; the caveat is filed).
Three reuse patterns — sequence, cycle, inverse cycle — are
compared on iGSM arithmetic tasks: cycle strongest overall,
inverse cycle weakest, with the cycle ×3 dip at op15
(62.1 → 61.6) conceded in the prose. The split: knowledge
capacity does NOT grow under repetition at fixed parameters
(the 5M model's absorbed entropy flat across reuse factors;
the 20M model absorbing 2.6× the 5M's — capacity rides the
parameter axis), while reasoning DOES grow with effective
depth (iGSM accuracies rising from chance-level bases).
The measure is absorbed entropy, ΔH = H₁ − H₂ after
Allen-Zhu & Li 2024, the corpus engineered to carry 10M
bits = 2 bits/param × 5M. Placement: looping late layers
only (64.2) beats looping all (62.0), none (60.5), and
early-only (54.2, actively harmful). The real-world leg is
one model (LLaMA-3.2-3B), one pattern (cycle ×3 on the last
8 layers), one LoRA run: Math500 +5.00, GPQA +2.52,
AIME +3.34 (= one problem of 30), HumanEval +1.73,
MBPP +1.86.

## Filing

Chapter 82. Four concepts: 1.2.817 virtual logical depth;
1.2.818 the reuse patterns; 1.2.819 the capacity–reasoning
split; 1.2.820 the absorbed-entropy measure. NO foundation
laid (precedent: 1.2.807 filed as a concept at Paper 062;
the standoff stands on 1.3.281, 1.3.343, 1.3.129). No held
concept revised, no word coined. Questions Q291 (the
fixed-point question), Q292 (the placement question),
Q293 (the measure question), Q294 (the transfer question).
Machines: 3 stated (M1 the VLD scaling machine, M2 the
capacity-measurement machine, M3 the iGSM
reasoning-measurement machine).

Cluster: AT EXTENDED, 18th paper — a measurement filing at
the cluster's home ground (Chapter 56's bibliography is
the looped-transformer neighborhood), NOT through the
contrast line (nothing is contrasted; precedent Paper 055's
LoopLM laws, 1.2.734); the axis held at 1.2.658; the seven
shapes of reference stand. J weighed an 11th time, NOT
joined: no in-computation reference is consulted; the
work's verdicts (iGSM keys, benchmark labels) are spent at
grading after computation ends (the P057 shape); ΔH is a
difference of entropies spent in a table. Q288's ranking
mode remains the nearest approach; 1.2.716 remains J's
sole resident. AV held apart.

RESTRUCTURE: the filing lands EXACTLY on 820 canonical
concepts — the Pass #37 trigger REACHED, not crossed (the
brief's STOP condition was crossing). The restructure pass
falls due at Paper 065; recorded in ch82 §82.1.1/§82.1.5
prose and in the path scroll's NEXT block.

Per author (each of the nine): True +1 (house check),
False +0, Unknown +8 (4 concepts + Q291–Q294), Fiction +0;
vectors drawn fresh at 1.5.6.

## House check (82.1.3, True/verified)

42 declarations, 42 PASS, 0 TENSION, 0 FAIL — p064.check
run on ni-knight through the moat-prep harness (record:
checkfile_run.txt). EVERY arith declaration written as a
two-term chain under the standing rule from leg 24 (the
harness's arith parser is positional; the rule is stated
in the scroll itself). Closures: Table 3 corpus sums
984.9 + 397.98 = 1,382.88, + 1,021.8 = 2,404.68M tokens;
Table 2's five deltas exact; Table 1's headline gain
70.7 − 46.3 = 24.4; Table 7's placement differences 2.2
and 6.3; design identities 640,000 × 15.6 = 9,984,000 and
2 × 5,000,000 = 10,000,000; LoRA ratio 0.001888.

Named hand work: verify_tables.py (record:
verify_tables_run.txt) — Table 1's monotonicity audit
(cycle op15: 54.9, 62.1, 61.6, 65.7, 70.7; SIX cells below
base: inverse cycle ×1 in all four columns, inverse cycle
×2 op21, sequence ×1 8-layer); exact entropy values
(log2(50257) = 15.6170; corpus H₁ = 9,994,904 bits);
Table 2's small denominators (AIME 1/30 → 2/30; Math500
152 → 177 of 500; GPQA consistent with the 198-question
diamond subset); both mod-23 worked examples (§3.2.1 and
Appendix E.2) exact at every step (answers 8 and 8) —
domain computation, named as such. refs_frontier.py —
50 references (48 parsed + Open R1 Team 2025 + MAA counted
by hand); in-queue: HumanEval rank 34, MBPP 35, GSM8K 36,
Chollet 2019 rank 591; probable tier hand-verified TRUE:
Dehghani 2019 (queued, rank 40), Yang et al. 2023 (filed,
Chapter 78); 44 new (would-be ranks 625–668).

Caveats (82.1.4): §4.3's "across all tested configurations"
fails against its own Table 1 (six below-base cells; falls
2.4, 4.4, 5.4, 7.2 unquoted); the corpus's printed "2.3
billion" against its table's 2,404.68M (+104.68M); §4.3
prose 62.05% vs Table 1's 62.1 for the same cell; the
surpassed baseline 61.15% figure-only (Figure 3a), in no
table; the split's capacity half Figure 4 only — no printed
numbers anywhere (filed attributed; reasoning half
verified); the ×k factor counts added passes; the
real-world leg is one model / one pattern / one LoRA run
(AIME gain = one problem). The training runs were not
rerun; unrerunnable scores attributed.

## Author check #72 (82.1.6, True/verified) — NO EVIDENCE

Four legs, all clean. (1) Held paper: phext / phextura /
scroll / Exocortex / Mirrorborn / CYOA / SBOR / Bickford
×0; 'coordinate' ×0. (2) Built tracker: all nine full names
×0 — the book's Tianyus are Tianyu Zheng (P042) and Tianyu
Zhang (P055), its Hanwen is Hanwen Du (P044); surname
counts Zhang 105, Zhou 46, Shi 41, Qin 17, Zhu 16 (all
others/bylines); 'Duan' and 'Banerjee' ×0 even as surnames.
(3) Twitter archive (~/workspace/twitter-archive/, export
2026-11-21): 77,512 texts (29,539 tweets + 47,973 likes) —
all nine names, the title, 'virtual logic depth' ×0;
surname hits are substrings of other words. (4) Web ×2:
no phext tie (first surfaces the paper, its arXiv record,
its ICLR 2026 review mirror, independent discussion; second,
unrelated same-name records entire). All nine authors NEW
to the book.

## Integration and the paragraph rule

integrate_p064.py mirrors integrate_p063.py line for line:
17 anchored edits, all ok on the first attempt; concepts
insert ok; chapter 82 insert ok; builder updated. Builder
backed up pre-integration (builder.pre064.py, 4,154,912 B,
size-verified); Phase A builder saved (builder.phaseA.py).
Phase A build: 1,882 scrolls, sha256 0392c1b2… — the
pre-registered count exactly. Paragraph rule:
verify_paragraphs.py, 41 markers (every anchored edit, the
chapter heading, 8 section headings, the drawing paragraph,
4 concept headings, 4 question headings, J's holding line,
the novelty index, the trigger note) — 41/41 on the Phase A
build and 41/41 again on the final build.

Pre-registration (preregistration.txt, written before
Phase A in the classifier's own terms): 13 additions
predicted. Extractor Phase A classification landed EXACT
on every component — entries 1,882; True 601 (451 stip,
150 verified); Unknown 1,272 (1,156 attr, 54 open, 60 syn,
2 est); False 2; Fiction 7 — the FOURTH consecutive exact
landing. §4 regenerated (regen_section4.py — never
skipped); final build sha256 5eb1cbbe…; extractor re-pointed
and re-run, registry identical to Phase A.

## Registry proof — TLUF solver

Before-file identity verified by sha256 ON THE NODE
(9818e200…, the P063 close) before the preserve ran —
leg 24's lesson applied. check: ACCURATE / assumptions:
none (1,882 scrolls; counts as above). preserve: ACCURATE
— 13 additions, 0 legal transitions, 1,869 unchanged,
assumptions: none. moat-prep arith on the same pair agrees
exactly (NI 4/820 = 0.0049). Three instruments, one
registry. Record: tluf_run.txt.

## Phextura

Conversion of the post-064 tracker
(work/research-post064.phextura +
conversion-report-post064.json; PYTHONPATH at the user
site-packages for xxhash). replay_p064.py written fresh,
every literal checked against this pass. Base sync CLEAN
(0/0/0). Transaction: 13 Body inserts / 13 replaces /
0 removes (concepts 4, chapter-record 5, author-check 1,
synthesis 1, questions 1, standoff 1 inserted; narrative,
source-index, oracle-ledger, concept-map, detection-list,
registry ×3, area ×5 replaced) + 1 bibliography insert +
registry redraw; 6 keys minted. compared_diff EMPTY
(1,970 scrolls compared same). NI from the transaction log
= canonical 4/820 exactly. Shadow advanced BEFORE the
validating run (research.phextura and
work/research-post064.phextura.shadow byte-identical to
the replay output); validate.py run with the explicit
--report work/conversion-report-post064.json — all-clean
report (content_bad [], char_accounting_ok, l1_dangling 0,
l2_failed 0, checksum_ok) = GREEN. Record: validate_run.txt.

## Mastery entry 57 — WRITTEN, BUILT, PUBLISHED, BLOB-VERIFIED

Entry 57 appended to ~/workspace/phext/mastery-source.json
(backup: mastery-source.pre064.json); mastery.phext rebuilt
(492,828 B, sha256 17ae4ee7…), --check CURRENT. Published
via push_tree.py ONLY to wbic16/agi@exo: commit
219ccbb50d5eb5381036c8d0876e2586c6371a53, parent
57baada263a92483fcb2932fddda619244af7048. Remote blob
verified via the git trees API: mastery.phext blob
fdd6f39c008d0a651a5f0689c967829990904074, 492,828 bytes —
identical hash and byte count. Record: push_mastery.txt.

Queue: rank 28 marked "filed" in place, year corrected
2023 → 2025, 624 lines preserved (backup queue.pre064.jsonl).
Tasks: Paper 064 note appended to 26.7.9/9.12.20/17.6.9
(30 notes); tasks.phext rebuilt, --check CURRENT
(sha256 7f18127a…).

## Cost profile — the leg's second purpose

Fetches/searches: 1 arXiv API call (failed, 0 bytes), 1
browser.open of the abs page, 1 curl of the HTML, 2 web
searches (author check) — 5 network operations total.
Held text 67,674 B against a 25-line / 1,485 B census
(205 distinct numeric literals). House check: 42
declarations, 42 PASS, 0 hand-scripted check lines — every
arith declaration a two-term chain (partial sums declared
separately: Table 3's three-term sum as two declarations).
Hand work named: verify_tables.py (monotonicity audit,
exact entropies, small denominators, both worked examples)
and refs_frontier.py (50 references; probable tier
hand-verified entire). Fallbacks exercised: refs/frontier
legs returned 0 on the unnumbered author–year bibliography
(v2 backlog #1) → named local scripts; tables read from
the held HTML extraction (the text layer carries none).
Phase A arithmetic source: moat-prep arith on the node +
the extractor's own classification; pre-registered split
(13 additions) landed EXACT on every component. Steps:
~40 tool calls across the pass. Process notes: local exec
writes degraded intermittently mid-pass (overwrites of
earlier-generation files refused; node pulls landing
0-byte) — routed around via the file tools, stdout pulls,
and node-side copies, every critical artifact verified by
size or hash after landing; SSH from exec needs
StrictHostKeyChecking=accept-new on every call (known_hosts
does not persist between exec sessions).
