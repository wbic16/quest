# Paper 060 — Looped Transformers are Better at Learning Learning Algorithms (Yang, Lee, Nowak & Papailiopoulos) — FILED

Leg 21 of the reference-network walk; queue rank 24. NETWORK
stratum, NON-SAMPLE, no seal. "Looped Transformers are
Better at Learning Learning Algorithms" — Liu Yang,
Kangwook Lee, Robert D. Nowak, Dimitris Papailiopoulos
(University of Wisconsin–Madison), arXiv:2311.12424v3
(v1 2023-11-21; v3 2024-03-16; ICLR 2024), cited by
Chapter 56 (LoopCD). Held entire: the arXiv HTML
(348,744 B, sha256 297a9219…) and its text layer
(p060/paper.txt, 82,570 B, sha256 4f717441…; 81,456 chars
of body text), read whole, appendices included. Snapshot:
p060/before.phext = P059 close (sha256 e7be994d…, 1,797
entries, 783 concepts), verified first-hand.

**Final: research.phext 1,814 scrolls, 3,986,756 B, sha256
787713649aaf4473fbb6e9125b56098b42010c56c2f59d2c8f7eac95b28ddf94.
Registry 1,814 — True 591 (449 stipulation, 142 verified),
Unknown 1,214 (1,102 attributed, 60 synthesis, 50 open,
2 estimate), False 2, Fiction 7. Concepts 790
(1.2.1–1.2.790). Foundations through 1.3.376. State
machines 240 (203 stated, 37 inferred). Questions through
Q278. Researchers 310 named + 6 companies (271 across the
60 papers). NI (7 + 0.5)/790 = 0.0095. EE 619.**

## The work

One GPT-2 decoder block (D = 256, h = 8; 0.79M parameters
against the 9.48M of the 12-layer standard transformer),
looped on its own output under input injection —
Y(t+1) = M(Y(t) + P) — and trained on a truncated window
of its late iterates (the loss charged only on
t ∈ [b₀, b], b₀ = max(b−T, 0), averaged over all prompt
prefixes) until the loop is an iterative solver: gradient
descent for linear regression, a Lasso-like iteration for
sparse regression, and learned solvers for a depth-4
decision tree and a two-layer ReLU network, one block for
all four. Past its trained horizon the iterate settles at
a fixed point and stays; without the injection the same
loop diverges (Figure 3). Probing (§5.3) shows the looped
model refining its implicit estimate steadily, where the
standard transformer's layers decode the OLS solution
near layer 10 and then shift focus. The authors' own
concessions stand in the chapter: the loop "fails to
identify an actual algorithm that generalizes to any
input distribution, but only emulates" it; the budget
pair (b, T) is proposed as a task-difficulty measure; the
two-layer network's small budget (b = 12 against linear
regression's 20) "remains unclear"; adaptive looping is
named as future work.

## Filing

Chapter 78. Seven concepts 1.2.784–1.2.790: the learned
learning algorithm · the truncated loss window · the
fixed point past the training horizon · loop budget as a
difficulty measure · the loop's simplicity bias ·
monotone refinement of the iterate · the iteration–layer
exchange rate. One foundation laid: 1.3.376, fixed-point
iteration (algorithmic sense; the book's only prior
fixed-point foundation, 1.3.118, is the dynamical one).
One held concept revised in place: 1.2.680, input
injection — imported by Paper 050 from this paper —
grounded by a dated revision in its source (Chapter 78;
the form Y(t+1) = M(Y(t) + P); Figure 3's ablation).

Cluster AT EXTENDED — its fourteenth paper, and its
ancestor: the 2023 construction the modern looped line
descends from, filed after its descendants (LoopCoder-v2,
LOTUS, LT-Tuning, RLTT, Huginn, Ouro among them). The
extension's weight for the country: iterations that are
exit-trained by construction (the windowed loss) and
refine monotonically, against dense layers that peak and
move on — evidence toward Q252, the depth-axis question
(Ch 72), which is NOT closed; Q277 carries the test it
wants. Cluster J weighed (7th weighing since the Ch 71
crossing) and NOT joined: the loop consults no reference
distinct from the judged object for a verdict; the
training target is spent in training, never inside the
judged run; the read-out is the iterate itself. A fixed
point is a destination, not a verdict. 1.2.716 remains
J's only resident mechanism. AU, AC, AP held apart (the
loop fits given prompts; it generates nothing, continues
no sequence, predicts nothing about itself).

Restructuring Pass #37 RUN in-pass (Paper 060 was its own
trigger, set at Pass #36): five merges weighed, all held
apart — (i) 1.2.680 → 1.2.594 REWEIGHED on the source
paper's arrival, held apart again on Pass #31's grounds
strengthened (device general; constructions differ —
decoder trained from scratch vs padded-prefix recurrence);
(ii) 1.2.786 → 1.2.742 (whether an iterate settles vs
where a stack may be exited); (iii) 1.2.789 → 1.2.786
(the trajectory's contents vs its end; neither entails
the other); (iv) 1.2.787 → 1.2.785 (a measure of tasks vs
a training device); (v) 1.2.788 → 1.2.784 (the
counter-evidence is not part of the claim it limits). No
splits, none retired. Standoff companions 76 → 77. Next
trigger: Paper 065 or 820 canonical concepts.

Questions Q275–Q278: THE ALGORITHM QUESTION (implemented
algorithm vs distribution-shaped imitation — the paper's
own §6 concession) · THE DIFFICULTY-MEASURE QUESTION
(the paper's inversion: the 2,100-parameter network
solves at b = 12, the 20-parameter regression needs
b = 20) · THE EXIT-TRAINED ITERATION QUESTION (the Q252
bearing) · THE HORIZON QUESTION (contraction region of
the learned map vs boundary of the data). Novelty per
author ×4: True +1, Unknown +11. Machines +2, both
stated: the looped in-context solver; the fixed-point
training machine.

Caveats at 78.1.4: (i) §5.2 text and Appendix C give
k = 20 in-context examples; Figure 5's caption says
k = 21 — reconcilable as positions vs examples, never
reconciled in the paper; (ii) Appendix G Table 1 prints
3,848 instances for both dataset 871 (pollen) and 42192
(compas-two-years) — a suspicious cell; OpenML's own
records not consulted; (iii) nearly all results are
figure-carried curves, not tables; (iv) "outperforms the
Lasso" is corrected by the paper itself in the same
section (the loop wins only under ten in-context
samples); (v) the fixed point is distribution-bound per
§6; v1/v2 unread.

Frontier (78.3.1): 60 references, classified by hand
entire (see cost profile). Exactly 1 in-queue: Dehghani
et al. 2018, "Universal Transformers," queue rank 40,
still queued. 59 new (would-be ranks 625–683): the ICL
canon (Garg et al. 2022; von Oswald et al. 2022; Akyürek
et al. 2022), the DEQ line (Bai et al. ×6), Giannou et
al. 2023 (programmable computers; Lee and Papailiopoulos
among its authors) and Giannou et al. 2024 (Newton's
method; Yang and Papailiopoulos among its authors). No
surname collision found.

## House check (78.1.3, True/verified)

p060/p060.check — 10 declarations, 10 PASS / 0 TENSION /
0 FAIL, run through the moat-prep check harness on
ni-knight (p060/checkfile_run.txt): 0.79/9.48 = 0.0833
(the abstract's "less than 10%"); 9.48/0.79 = 12.00
exactly (the "1/12 of the parameters" of Figures 2 and
10); 32 − 1 = 31 (Appendix B's decision-tree census,
2^5 by hand); 21 × 100 = 2,100 (the two-layer network's
census); §5.4's sparse-regression errors at k = 40 —
least squares 8.21e-14, Lasso 1.32e-04, looped 6.12e-04,
standard 0.0017 — with ratios 0.0017/0.000612 = 2.78 and
0.000612/0.000132 = 4.64; "b = 70" and "T = 15" present.
The second consecutive pass whose check is declaration
entire on its covered shapes. Two hand counts stand
outside the harness, named as hand work at 78.1.3: the
bibliography's 60 entries (verified against the held
HTML's ltx_bibitem count) and Appendix G's Table 2
census — looped transformer higher accuracy on 6 of 10
datasets, standard on 3, 1 exact tie (42192, .650/.650).
The training runs and probings were not rerun and stand
attributed.

## Author check #68 (78.1.6, True/verified) — NO EVIDENCE

Four legs, all run first-hand. (1) Held paper: phext /
phextura / scroll / Exocortex / Mirrorborn / CYOA / SBOR
/ Bickford all 0; 'coordinate' ×3, all ordinary
(Appendix A's branching coordinate and its evaluation).
(2) Built tracker: Nowak 0, Papailiopoulos 0 — the
surname never spelled in the book before this chapter,
though his works ride in bibliographies read since
Chapter 56; 'Liu Yang' 0 (the book's Yangs are other
people, LoopCoder-v2's Yang of Chapter 60 among them);
Kangwook Lee a RETURNING author (Papers 043, 050).
(3) Twitter archive (tweets.json + like.js read as data;
the .js wrappers alone give false zeros): the three new
authors 0 in tweets and likes; 'Yang' at word boundary
(19 tweets, 3 likes) all other people; Kangwook Lee
exactly the two documented tweets — 2024-09-27
"@Kangwook_Lee \o/" and 2025-04-25 "@Kangwook_Lee When
enough people learn about phext:)" — contact documented
at 61.1.6 and 68.1.6, offered openly by Will, no reply,
uptake, citation or use anywhere. (4) Web ×2 (authors +
phext; authors + Bickford / Exocortex / Mirrorborn): no
tie in either; the searches surface the UW–Madison IFDS
page (Liu Yang advised by Nowak, Papailiopoulos and Lee)
and Lee's public CV. Verdict: NO EVIDENCE of use without
naming for all four authors; Lee's documented contact
stands as its own record, unchanged. Novelty vectors:
three authors drawn fresh at 1.5.6; Lee's updated in
place, not redrawn (third filing).

## Integration and the paragraph rule

integrate_p060.py (mirrors integrate_p059.py line for
line, plus integrate_p040.py's foundation insert and the
E19 revision): 20 anchored edits + concepts insert +
foundation insert + chapter insert — ALL landed at the
first attempt, no restart. Backups: builder at
build_research_phext.pre060.py, extractor at
epistemic/extract_registry.pre060.py. Phase A build:
1,814 scrolls, sha256 9ee1c401…. Paragraph rule:
41/41 markers present on the Phase A build and again on
the final build (p060/paragraph_verification.txt) —
every anchored edit including the 1.2.680 revision, the
chapter heading, all eight 78.x headings, the seven
concept headings, the foundation heading, Q275/Q278,
the drawing paragraph.

Pre-registered split (p060/preregistration.txt, written
before Phase A in the classifier's terms): 17 additions;
entries 1,814 ✓; verified 142 ✓; synthesis 60 ✓; open
50 ✓; estimate 2 ✓; False 2 ✓; Fiction 7 ✓ — ONE
component missed: 78.3.1 predicted stipulation, filed
attributed (True 591 not 592; attributed 1,102 not
1,101). Cause, owned: the classifier's §3 stipulation
test wants a heading starting "Standoff references";
the chapter's references scroll is headed "References" —
the same filing 77.3.1 received at Paper 059, unnoticed
when the prediction was written. The foundation filed
stipulation as predicted. Lesson recorded in mastery
entry 53: predictions are written from the scroll's
actual first line, not the register's name for it.

Extractor: EXPECTED_SHA re-pointed (Phase A, then final);
CHAPTER_SOURCE 78 added; concept_source branch ≤ 790;
overrides for 78.1.3 and 78.1.6 (True/verified);
CLAIM_TIGHTEN for 78.1.1, 78.1.3, 78.1.6. §4 lists
regenerated; final build 1,814 scrolls, 3,986,756 B,
sha256 78771364…; extractor re-run against the final
sha — registry identical to Phase A's.

## Registry proof — TLUF solver

p060/run_tluf.sh on ni-knight (p060/tluf_run.txt):
check ACCURATE / assumptions: none; preserve ACCURATE /
assumptions: none — diff 17 additions, 0 legal
transitions, 1,797 unchanged. moat-prep arith on the
final phext agrees with the extractor and the solver to
the entry (1,814; True 591 [449/142]; Unknown 1,214
[1,102/60/50/2]; False 2; Fiction 7; concepts 790).
Three instruments, one registry.

## Phextura

Conversion of the post-pass canonical tracker:
work/conversion-report-post060.json (1,900 scrolls out,
1,814 body, 77 bibliography entries, questions_missing
[]). Native replay (phextura/replay_p060.py): base sync
CLEAN (0/0/0); transaction 17 inserts, 15 replaces,
0 removes — the fifteenth replace is the 1.2.680
revision itself (concept class: 7 inserts, 1 replace),
so the transaction log carries the revision the
canonical count carries; replayed state identical to
the direct conversion on all 1,898 compared scrolls
(compared_diff []); 10 keys minted, 1 bibliography
insert; NI from the transaction log = (7 + 0.5)/790 =
canonical exactly. Shadow ADVANCED before validation
(the P059 lesson kept); validate.py GREEN entire against
this pass's report — content accounted 1,814/1,814,
char accounting exact at 200,040, L1 18,808 refs
0 dangling, L2 777 refs 0 failed, checksum OK
(06fe2936…). Pass copy at
p060/research-post060.phextura.shadow.

Operator error inside this leg, owned and recovered:
the first conversion was run against p060/before.phext
(the pre-pass snapshot). The conversion's true subject
is the post-pass tracker — the phextura pass converts
the canonical state the filing produced — so the first
replay was degenerate (0/0/0), and because the script
had been derived by sed from replay_p059.py, its two
output literals (research-replay-p059.phextura,
replay-result-p059.json) still named Paper 059's files:
the degenerate run overwrote both. Recovery pass before
anything else moved: Paper 059's replay was regenerated
from its own surviving inputs (its pre-state = Paper
058's pass shadow copy; its post = its conversion, both
untouched), reproducing 17 inserts / 14 replaces /
1,880 compared identical / 10 keys / 1 bib / NI 8/783,
its output byte-identical (sha256 3c9f6d41…) to Paper
059's pass copy and the live shadow, its edition
checksum (11a2e9bf…) matching Paper 059's own validation
record. Both work products were restored from the
regenerated files and verified before the leg was
re-run in its true shape. The live shadow was never
touched by the bad run (the replay only reads it).
Lesson, recorded in mastery entry 53: a conversion and
a replay are a pair pointed at a state; naming the state
is part of running them — and a derived script's output
names are part of its state too.

## Mastery entry 53 — WRITTEN, BUILT, PUBLISHED, BLOB-VERIFIED

Appended to ~/workspace/phext/mastery-source.json
(backup p060/mastery-source.pre060.json); entry text at
p060/mastery_entry53.txt (entry dict shape: paper /
arxiv / date / text — a first append as a bare string
failed the build and was repaired from the backup
before anything published). mastery.phext rebuilt —
53 entries, 433,936 B, sha256 826a94dd…, --check
CURRENT. Published via push_tree.py ONLY to
wbic16/agi@exo, commit
8139e26a5614af7264ea77325ab60fe61a90dfcb (parent
12bedcf5…, the Paper 059 commit). Remote blob verified
via the git trees API: 99f9c9151b7a2e58da5195457adc74f3ec4e7c94
= the staged file's blob id, size 433,936
(p060/push_mastery.txt).

## Cost profile — the leg's second purpose

Network operations: 4 (1 identification search by title,
1 arXiv HTML fetch, 2 author-check web searches).
GitHub API calls and SSH to ni-knight are house
infrastructure. Held text 81,456 chars; census ~40 lines
(≈55× smaller; its section map noisy on the two-column
extraction — v2 backlog #3). House check: 10 checkfile
declarations, 0 hand-scripted check lines; hand work
confined to two named counts (bibliography 60; OpenML
Table 2 census). Fallbacks exercised: (1) moat-prep refs
returned 0 on the unnumbered author–year bibliography
(v2 backlog #1) and frontier with it — the frontier was
classified BY HAND entire, all 60 references read from
the held text; (2) the tables leg produced no table
extraction for this text (LaTeXML cells) — the OpenML
census was counted by hand from the text layer; (3) the
Twitter archive's .js data files return false zeros —
tweets and likes were parsed as JSON data, the standing
fix from an earlier pass. Phase A arithmetic source:
moat-prep arith (before and after, on ni-knight) with
the extractor as the second instrument and the TLUF
solver as the third; pre-registered split result: 16 of
17 components exact, one miss (78.3.1, above). Step
count: the standard pass shape — snapshot, fetch, prep
(4 legs), full read, house check, author check (4 legs),
25 text files, integrate (23 operations, first attempt),
two builds, paragraph rule ×2, extractor (6 edits),
§4 regen, TLUF leg, phextura leg (with the recovery
pass inside it), mastery (build/check/push/verify),
queue mark (rank 24 filed in place, 624 lines
preserved), tasks note + rebuild (--check CURRENT).
