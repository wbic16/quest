# Restructuring Pass #52 — distillation

Run EE 783–784, 2026-11-25. Standalone pass — no taking-in.
Trigger: the concept-count arm set by Pass #51 (Paper 130 or
1,100 canonical concepts); Paper 101's filing brought the
ledger to 1,106, crossing 1,100 at that filing.

Verdict: five merges weighed on the record, all held apart;
no splits; nothing retired; the registry's standing is
unchanged (2,505 entries before and after). No area repair
this pass: the rule 16 audit found the path complete and
its three earlier repairs standing, and records two tally
observations, neither repaired, each with its falsifier
named. Next trigger: Paper 130 or 1,120 canonical concepts
(Pass #53).

## The prescription, read first-hand before the pass began

Three sources, agreeing: (1) the path scroll 1.5.5's NEXT
block in the built phext — "NEXT: the next restructuring
pass (Pass #52) falls due now, at 1,106 canonical concepts;
the next paper is Paper 102; questions stand open at
Q461."; (2) Pass #51's record at the head of 1.1.5, closing
"Next restructuring pass due at Paper 130 or 1100 canonical
concepts" — the paper arm reads Paper 130 and the walk
stands at Paper 101 filed, so the concept arm fired;
(3) charter rule 8.

## Entry state, verified first-hand

- research.phext sha256
  729b8b004d14812ff8342e0b3e941257d746501b986796fa34a64cdbde1f57fd
  — matches the brief; snapshot copied to
  restructure-52/before.phext, snapshot hash verified
  identical after copying.
- The unedited builder (live sha256
  384b59e6f479022e192b1bd64e5b0bacfa5ae8007560fcab4ca0ac863624b35a;
  a pre-pass copy stands at restructure-52/builder.pre52.py)
  reproduced the entry hash byte-for-byte in scratch: 2,505
  scrolls, 5,948,986 bytes.
- Registry extraction run on the snapshot with the LIVE
  epistemic extractor copied fresh (its EXPECTED_SHA set in
  the copy to the entry hash): totality OK, scrolls ==
  entries == 2,505; True 679 (455 stip / 224 verified);
  Unknown 1,817 (1,642 attr / 91 open / 82 syn / 2 est);
  False 2; Fiction 7 — every figure matches the brief's
  itemization exactly. (The Pass #51 extractor copy, tried
  first, disagreed by exactly four entries — verified 220
  against 224, attributed 1,646 against 1,642: its source
  branches end at Paper 099 and its overrides predate the
  two newest chapters. Set aside unused; the live extractor
  supplied the copy that ran — Pass #48's owned item, the
  same shape.)
- Census extracted from the snapshot's bytes into
  restructure-52/census_*.txt and read entire: the record
  head (1.1.5), the path (1.5.5), the areas (1.5.2, 1.5.3,
  1.5.4, 1.5.6), 1.2.884, Chapters 118's and 119's synthesis
  scrolls, the new concepts 1.2.1086–1.2.1106 with
  foundation 1.3.382, and the held bands 1.2.481/483/492
  and 1.2.495/507/935/947/1008/1012/1047.

## Candidate selection

The candidate ground was the newest filings' twenty-one
concepts (1.2.1086–1.2.1098 from Paper 100; 1.2.1099–
1.2.1106 from Paper 101, with foundation 1.3.382) against
the held band, against each other, and — the two filings
against each other: disjoint countries (the
comparison-theorem country and the Airy/KPZ country); no
pair crosses, and none was weighed. Five pairs were weighed
(below). Considered and not weighed, each with its ground:

- 1.2.1089 → 1.2.495: the comparison under the spectral
  assumption against the proved theorem — 1089 is the
  conditional engine (the four-isomorphism chain, the
  Verma dévissage, Lemma 5.5's tower propagation) whose
  output 1090 assembles; the overlap with 495 is weighed
  at (i) on 1090's side, where the assembled claim stands.
- 1.2.1092 → 1.2.1047: the canonical Bernstein-Zelevinsky
  filtration against the Jacquet module — the derivative
  functors are twisted Jacquet descendants, but 1092 holds
  the filtration's layer computation, the depth, the
  highest derivative, and Conjecture 3.23, none of which
  1047's contents-level filing touches; the Jacquet
  neighbourhood is weighed at (iii) on 1096's side.
- 1.2.1086 → 1.2.507: the algebraic complete category
  against the functor that lands in it — a category
  definition with its finiteness theory (Definition 4.1,
  Lemma 4.4, the ℰ(𝔭) characterization, Corollary 4.26)
  against the completion functor itself; Chapter 118's own
  weighing held 507 for revision on this ground.
- 1.2.1097 → 1.2.507: transitivity against the functor —
  a composition theorem about the functor (CJ_V ∘ CJ_U ≃
  CJ_N, the standard objects respected, the Grothendieck
  basis consequence) is not the functor's definition;
  Pass #51 weighed the warrant-against-functor shape at
  (considered) 1071 → 507 and the line stands.
- 1.2.1091 → 1.2.1089: the spectral decomposition against
  the comparison it powers — the decomposition holds the
  layer structure and its boundary (1.2.1098); the
  comparison holds the chain that spends it. Engine
  against theorem, inside one paper.
- 1.2.1098: stands alone — a counter-example filed as a
  boundary marker (the spectral sequence's failure without
  nuclearity); no held scroll resembles it, and its whole
  content is the failure it records.
- 1.2.1087 → 1.2.1086: the globalization equivalence
  against the category it globalizes — construction
  against its domain, inside one paper.
- 1.2.1099 → 1.2.481: the association of the Airy_1
  process against the process itself — a dependence
  property, with its proof route, against the object's
  definition and one-point law; Chapter 119's weighing
  held 481 for revision on this ground.
- 1.2.1100 → 1.2.1099: the transfer against the property
  it delivers — the three legs (the heat equation's
  association, preservation under limits, the fixed-point
  read-off) and Remark 3.3's second route stand in 1100
  alone; Proposition 3.2's Airy_2 companion stands in
  1099 alone.
- 1.2.1102 → 1.2.1101: the characteristic-function
  inequality against Newman's inequality — adjacent tools
  from one source [23], pricing different things (a joint
  law's distance from independence against covariances of
  readouts), spent on different theorems (the CLT and the
  Poisson limit against ergodicity).
- 1.2.1103 → 1.2.483: ergodicity and the CLT against the
  Gumbel theorem — limit theorems for different
  observables of the same process (spatial averages
  against the maximum's fluctuations).
- 1.2.1106 → 1.2.1105: the Airy_2 maximum bounds against
  the Airy_1 law — the bracket that did not stand (its
  upper end proved by [4]) against the exact constant;
  different processes, and 1106 holds the bracket's
  failure and Q458, which 1105 nowhere holds.
- 1.3.382: a foundation — association, a level-zero
  definition; foundations do not merge with concepts, and
  no held foundation states it.
- Pass #51's five pairs re-checked against Papers
  100–101: (1074→1058), (1066→935), (1069→1047),
  (1083→1000), (1080→497). Paper 100's 1093 is a second
  exactness theorem in 935's category — weighed fresh at
  (ii) on 1093's side; it does not move the (1066→935)
  separation (a property of an ideal against a property of
  two functors). Paper 100's 1096 stands in 1047's family
  as a twisted descendant — weighed fresh at (iii); it
  does not move the (1069→1047) separation (coinvariants
  without closure against the book's closure quotient).
  Paper 101 touches none of the five. Their weighings
  stand. Pass #50's five pairs: untouched by Papers
  100–101; their weighings stand.

## The five weighings (all held apart)

The full evidence is on the record at 1.1.5; the separating
claims, one line each:

(i) 1.2.1090 (the comparison conjecture for GL_n and the
even orthogonal groups) → 1.2.495 (Casselman's comparison
theorem) — the nearest pair. One conjecture in two filings
whose scopes overlap: 495 proves it for real linear
reductive groups entire (with the cohomological form,
Corollary 1.2, and every differential's image closed);
1090 proves it for GL_n at every parabolic and for
quasi-split O_{2n} at the P_t, by a different route —
through the spectral assumption ♠, the maximal-parabolic
criterion, and Wu-Zhang's verification of ♠ — and stands
as testimony on Q180. GL_n sits inside 495's stated class,
reached there under the founding chapter's own hypotheses;
the O_{2n} cases, the ♠ machinery, and the question's
standing account stand in 1090 alone; the general
statement and its cohomological form in 495 alone.

(ii) 1.2.1093 (exactness of the derivative functors) →
1.2.935 (the Artin-Rees lemma for Casselman-Wallach
representations). Two exactness theorems on one category:
935's are the Casselman-Jacquet functors, proved by
transfer of the classical Artin-Rees lemma through
globalization, carrying Remark 1.5's boundary (no
Artin-Rees lemma for Rep^{∞,F} in general); 1093's are
the Bernstein-Zelevinsky derivative functors on CW_{GL_n},
landing in smooth mirabolic modules, proved through the
spectral decomposition, settling affirmatively the
question [AGS15a, §3.1, (3)] left open. The settled
question stands in 1093 alone; the marked boundary in
935 alone.

(iii) 1.2.1096 (the twisted Jacquet functor at an open
orbit) → 1.2.1047 (the Jacquet module of an admissible
(𝔤,K)-module). 1047 files the untwisted functor at the
book where its ground form stands — coinvariants by the
closure of 𝔫's action, Chapter 4's engine, ancestor of
1.2.507 and 1.2.962, filed from the printed contents with
no theorem statements. 1096 files a theorem about the
twisted functor for Fréchet representations of Nash
groups: Hausdorff, and exact under a closedness
hypothesis, proved directly against the belief that it
coincided with du Cloux's construction. The Hausdorff
property stands in 1096 alone; the ancestry and the
chapter architecture in 1047 alone.

(iv) 1.2.1101 (Newman's inequality) → 1.2.492 (mesoscopic
anti-clustering). The inequality entire, in both forms —
the pair form (2.1) and the multivariate Lipschitz form
(2.2) — against the construction that spends the pair
form by name in one clause: the mesh at M^{−4}, the
oscillation event and its bound, the range arithmetic of
χ³ > 1/2. The multivariate form stands in 1101 alone;
the mesh, the event, and the range in 492 alone. A
warrant is not the construction it warrants.

(v) 1.2.1105 (the first-order law of the maximum) →
1.2.483 (the Gumbel limit theorem). The law at its source
— the exact constant (1/2)(3/2)^{2/3}, Proposition 6.1's
tail rate, Lemma 2.1's joint bound, and the recomputed
identity tying 483's γ to this constant — against the
fluctuation theorem that presupposes the law as an input:
the Gumbel convergence, its centering and scale, its
block machine, its second route. The law's engine stands
in 1105 alone; the Gumbel theorem in 483 alone.

## Splits and retirements

Splits: none among the twenty-one new concepts (Paper
100's thirteen are its architecture — category, functors,
filtrations, theorems, and one counter-example, each
distinct; Paper 101's eight are its limit theory, each a
distinct statement; 1.3.382 is a foundation). The declined
split of 1.2.884 was re-weighed: its text is unchanged
since Paper 077 (verified in the census — the scroll's
last revision block is Paper 077's, Chapter 95) and Papers
100–101 touch nothing in it — stands declined, no new
evidence. Retired: none.

## Areas audit

The three earlier repairs were audited and stand in the
live bytes: Paper 093's numbered head in the path (Pass
#50) stands between entries 22 and 24; Papers 097's and
098's entries (Pass #51) stand entire between entries 26
and 29; and the concept map's walk paragraphs stand in the
order leg 63 restored them (verified at Pass #51; the
scroll's changes since are the two filings' own records
and this pass's predecessor records). The path's entries
for Paper 100 (entry 30) and Paper 101 (entry 31) stand
present and correctly formed, the numbered entries
consecutive through 31, and the NEXT block announced this
pass. Areas otherwise current: 1.5.3's tally passage
("# 1.6.5 — The tally at Paper 101") carries the registry
at 2,505 with the full split, 1,106 canonical concepts
over 382 foundations, and 368 state machines; 1.5.2
carries the machines of Chapters 118 and 119 by name;
1.5.4's standoff companions run "and so on to 119.3.1"
(118 of them); 1.5.6 carries 498 named researchers and six
companies, with Paper 100's and Paper 101's check entries
standing in it.

Two observations stand on the record, neither repaired:

1. THE MACHINES' SPLIT. The tally passage carries 368
   held (331 stated, 37 inferred). This pass's brief
   carried 330 stated / 38 inferred in its summary. The
   bytes govern: Pass #51 verified 329 stated at 366 held;
   Paper 100's machine (the completion-and-globalization
   passage of diagram (4.3)) and Paper 101's (the
   association transfer) are each entered at 1.5.2 as
   stated in their papers — 331 stated / 37 inferred is
   the areas' own drawing, and the brief's summary split
   was the slip (the Pass #45 shape: the itemization
   stands, the summary was wrong). The total, 368, is
   unaffected, and no filed number changes.
2. THE RESEARCHERS' SECONDARY COUNT. 1.5.3 carries "470
   stand across the 101 papers"; 1.5.6's count carries
   "468 across the 101 papers and Fringe F001". The two
   areas disagree by two on a figure the registry
   extraction does not enumerate, and no instrument this
   pass runs settles which is right. Recorded, not
   repaired: a repair requires knowing the true count,
   and guessing would file a number without evidence. Its
   falsifier is a full recount of 1.5.6's entries.

## Integration

integrate_restructure52.py, mirroring Pass #51's script:
the builder's sha256 asserted at the script's head against
the entry hash (384b59e6…) and re-verified immediately
before the build; two anchored edits, each anchor counted
exactly once before replacing — E1 the record at the head
of 1.1.5 (anchor: the Pass #51 record's head), E2 the
pass's path entry replacing the standing NEXT block (the
one-line form legs 64/68 left). Builder sha256 after
integration:
f3677f2434abec677025f05850981ee9f76e752344b44993e3b317a8fbb15770.
Build: 2,505 scrolls, 5,960,379 bytes, sha256
9b00a19eb9daf62cda4ac0061c7041038c39775fa605ed849f6ea1b36c3d9486;
copied to restructure-52/after.phext, hash verified; the
live research.phext is that build (the builder writes
beside itself). Scroll diff before → after: exactly two
scrolls changed — 1.1.5 (+9,406 chars) and 1.5.5 (+1,912
chars); none added, removed, or renumbered. Paragraph
rule: 18/18 markers PASS, including the record head
present exactly once and ahead of Pass #51's, entries
30/31 present exactly once each in order, the old NEXT
block's count 0, and the new NEXT operative as the path
scroll's last block.

## TLUF (the closing proof)

Run on ni-knight against the entering snapshot and the
restructured build, inputs hash-verified on the node
(729b8b00… / 9b00a19e…), binary
~/tluf-solver-build/target/release/tluf-solver:

- check (restructured): "counts: True 679 (stipulation
  455, verified 224); False 2 (refuted 2); Unknown 1817
  (attributed 1642, open 91, synthesis 82, estimate 2);
  Fiction 7 (construction 7); verdict: ACCURATE;
  assumptions: none" — exit 0.
- preserve (before → after): "diff: 0 additions, 0 legal
  transitions, 2505 unchanged; verdict: ACCURATE;
  assumptions: none" — exit 0.

## Phextura (dual maintenance)

- convert.py run on the restructured build with the
  registry drawn from the entering snapshot (the live
  extractor's registry.json, written beside this pass's
  extractor copy; source sha 9b00a19e…; conversion report
  work/conversion-report-restructure52.json): 2,632 scrolls
  out, body 2,505, bibentries 118, keyed objects 1,838.
- replay_restructure52.py written fresh for this pass
  (syncbase work/research-post101.phextura): base sync 0
  added / 0 changed / 0 removed — the shadow's live
  post-101 state is the post-101 conversion's Body entire.
  Transaction derived from the Body diff: 0 inserts / 2
  replaces / 0 removes (1.1.5 concept-map, 1.5.5 area); 0
  keys minted; bibliography inserts 0; concepts after from
  log 1106; NI none (no filing). Compared against the
  direct conversion: 2,630 same / diff []; 2,632 scrolls
  both sides.
- The shadow was advanced (research.phextura := the replay
  output; the entering shadow preserved at
  work/research-shadow-pre-restructure52.phextura) BEFORE
  the validating run, and validate.py was run against this
  pass's own conversion report: GREEN — 2,632 scrolls
  (Body 2,505 / bib 118 / object table 1 / warrant 1 /
  supplements 2 / metadata 5); content accounted 2,505,
  content_bad []; char accounting exact (269,772 =
  269,772); L1 refs 25,517, dangling 0; L2 refs 1,009,
  failed 0; object table 1,838 entries = 1,838 key lines;
  checksum declared = recomputed
  (5ab90be6090503ccc7ac6c370e1e121a); warrant edges
  stipulation 455 / citation 1,948 / measurement 2 /
  fiction-device 7, no bad targets.

## Mastery

Untouched (rule 17). No mastery write was made by this pass;
no push tool was invoked.

## Bookkeeping

The pass's note appended to the walk task
26.7.9/9.12.20/17.6.9 in ~/workspace/phext/tasks-source.json
(88 notes now stand); tasks.phext rebuilt and --check prints
CURRENT (sha256
71d7eea640655f8e6c7393296203a38edda9d0516542ea3814a3c121eeb8b4bc).
Queue untouched (624 lines).

## Cost profile

- Candidates weighed: 5. Candidates considered and not
  weighed: 13 items (listed under Candidate selection).
- Evidence per candidate: both scrolls entire, from the
  built phext's bytes (the census), plus the citing
  chapters' synthesis scrolls where a placement was
  load-bearing (118.2.2, 119.2.2).
- Scrolls changed: 2 (1.1.5, 1.5.5), by 2 anchored edits.
- External fetches: 0. The pass ran entirely on held texts.
- Steps: ~30 tool calls.
- Owned items: the first extraction ran from Pass #51's
  copied script, whose source branches end at Paper 089 —
  it stopped at concept 1008 (Pass #48's shape, caught by
  its own ValueError before any number rested on it); a
  second copy, extended by hand for Papers 100–101,
  disagreed with the brief's itemization by exactly four
  entries, and the disagreement was resolved against the
  bytes by running the live epistemic extractor's copy,
  which matched the brief on every figure — the stale copy
  was set aside unused and no filed number rested on
  either slip. The tasks --check was run once before its
  rebuild and printed DRIFT; the rebuild was run and the
  check then printed CURRENT. The pass's tasks note is
  stamped EE 784 by the formula at its writing; the pass
  itself ran EE 783–784.

## What surprised me

Two things. First, the nearest merge was a pair whose
scopes genuinely overlap: Paper 036's theorem already
claims GL_n inside "real linear reductive groups," and
Paper 100 proves the same conjecture for GL_n again, by
another road — and the book is right to keep both, because
the second filing is not the theorem but the field's
present state: the route through the spectral assumption,
the orthogonal cases, and the testimony's standing on a
question that remains open in general. A merge would have
filed the answer and lost the news. Second, the audit's
two observations are the same lesson at two depths: the
brief's own summary mis-split the machines by one (caught
because the areas' drawing could be re-derived from the
record), while the areas themselves disagree by two on a
count no instrument in the house enumerates — and there
the honest move was to record the divergence and name its
falsifier rather than repair it by guess. The index that
forgot two papers at Pass #51 now forgets nothing; what it
cannot do is count its researchers twice the same way.
