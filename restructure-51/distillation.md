# Restructuring Pass #51 — distillation

Run EE 772–773, 2026-11-25. Standalone pass — no taking-in.
Trigger: the concept-count arm set by Pass #50 (Paper 130 or
1,080 canonical concepts); Paper 099's filing brought the
ledger to 1,085, crossing 1,080 at that filing.

Verdict: five merges weighed on the record, all held apart;
no splits; nothing retired; the registry's standing is
unchanged (2,465 entries before and after). One area repair
under the rule 16 audit: Paper 097's and Paper 098's entries
in the path, which stood absent entire, are restored to
their full numbered forms. Next trigger: Paper 130 or 1,100
canonical concepts (Pass #52).

## The prescription, read first-hand before the pass began

Three sources, agreeing: (1) the path scroll 1.5.5's NEXT
block in the built phext — "NEXT: the next restructuring
pass (Pass #51) falls due before Paper 100 (the concept line
of 1,080 set by Pass #50 is crossed); the next paper is
Paper 100; questions stand open at Q452."; (2) Pass #50's
record at the head of 1.1.5, closing "Next restructuring
pass due at Paper 130 or 1080 canonical concepts" — the
paper arm reads Paper 130 and the walk stands at Paper 099
filed, so the concept arm fired; (3) charter rule 8.

## Entry state, verified first-hand

- research.phext sha256
  4786a9b13aeab7f2b7f093b61cea59b9e235aecfd7cb4f9dc064fa3f2b26c55a
  — matches the brief; snapshot copied to
  restructure-51/before.phext, snapshot hash verified
  identical after copying.
- The unedited builder (live sha256
  188a80c7ebe73b1698bc3dfd918fb84fe299a9a7bd3f2bc8e6c735f411a5977c;
  a pre-pass copy stands at restructure-51/builder.pre51.py)
  reproduced the entry hash byte-for-byte in scratch: 2,465
  scrolls, 5,850,067 bytes.
- Registry extraction run on the snapshot (the live
  epistemic extractor copied fresh, its EXPECTED_SHA set in
  the copy to the entry hash — the live file's own constant
  is a stale 2b5e1ae5…): totality OK, scrolls == entries ==
  2,465; True 674 (454 stip / 220 verified); Unknown 1,782
  (1,611 attr / 89 open / 80 syn / 2 est); False 2; Fiction 7
  — every figure matches the brief's itemization exactly.
- Census extracted from the snapshot's bytes into
  restructure-51/census_*.txt and read entire: the record
  head (1.1.5), the path (1.5.5), the areas (1.5.2, 1.5.3,
  1.5.4, 1.5.6), 1.2.884, Chapters 115's and 116's scrolls,
  and the concept bands 1.2.495–508, 1.2.1045–1085 entire.

## Candidate selection

The candidate ground was the newest filings' twenty-one
concepts (1.2.1065–1.2.1069 from Paper 096; 1.2.1070–
1.2.1073 from Paper 097; 1.2.1074–1.2.1075 from Paper 098;
1.2.1076–1.2.1085 from Paper 099) against the held band,
the triangle's concepts, and each other, under the house
test: not "do the papers say the same thing" but "would
either scroll lose a claim the other cannot hold." Five
pairs were weighed (below). Considered and not weighed,
each with its ground:

- 1.2.1071 → 1.2.507: completion exactness against the
  functor it warrants — 1071 is Chapter I, Proposition
  5.10's general proposition (completion of modules over a
  Noetherian ring is exact, with the tensor-product form);
  507 is the specific u-adic completion pair on
  Harish-Chandra modules and Casselman-Wallach
  representations, with its canonical surjection q_pi and
  its three stations in Paper 036's proof. A warrant is
  not the functor it warrants.
- 1.2.1071 → 1.2.1037: the same ground one step nearer —
  1037 is one specific completion inside Casselman's
  engine, standing only as its dual's partner; 1071 is the
  general exactness proposition two citing papers quote.
- 1.2.1071 → 1.2.1066: the two halves of Chapter 54's one
  sentence are adjacent, not the same — the citing
  sentence itself keeps them apart (different sources,
  different claims: exactness of a completion against
  filtration-agreement of an ideal). The Artin-Rees side
  of the pair is weighed at (ii) against its own twin.
- 1.2.1070 → 1.2.1000: the general object against its
  instance — 1070's own scroll names the Bruhat filtration
  of 1.2.1000 as a filtration "of exactly this kind,"
  standing in its own paper's dress. Merging would file
  the definition inside one of its instances.
- 1.2.1072 → 1.2.950 (and 1.2.508): the associated graded
  ring, the general device, against the graded
  computations inside specific arguments (950's graded
  pieces commuting with the functor; 508's normal
  filtration's graded pieces). Device against uses.
- 1.2.1065 → 1.2.1067 → 1.2.1068: a property, its descent
  theorem (with its own edge, dim N < card F), and its
  sl(n) application with the algebraic subrepresentation
  theorem — the paper states and uses the three apart;
  each holds a claim neither neighbour states.
- 1.2.1068 → 1.2.1050: 1050 files the subrepresentation
  theorem only as a contents item (section 3.8) inside the
  finiteness equivalence's home chapter; 1068 is the
  theorem's algebraic source paper for sl(n). A contents
  mention is not the theorem.
- 1.2.1074 → 1.2.1050: a finite-generation theorem
  against the finite-generation ⇔ finite-length
  equivalence — different claims; the 1050/1058
  neighbourhood was weighed at Pass #50 and stands.
- 1.2.1075 → 1.2.1069: the two restrictions — 1075 keeps
  the module and changes the algebra acting (a
  Harish-Chandra module read as a U(n)-module); 1069
  passes the module to its coinvariants as a Levi module.
  The passages diverge at the first step. The parabolic
  side is weighed at (iii) against its named twin.
- 1.2.1076: stands alone — headword search of the concept
  band finds no held canonical scroll for restricted
  roots; they live inside other scrolls (the setting of
  1.2.497, the foundations). 1076 is the notion's first
  canonical filing, at general k, with Chapter 54's
  restricted roots stated in its own scroll as the k = R
  case.
- 1.2.1077: stands alone — no held concept scroll heads
  "Weyl group" outside Paper 099's own two filings.
- 1.2.1078 → 1.2.1082: same paper — the subgroup
  association against the standard-parabolic
  classification built from it. Construction against
  classification.
- 1.2.1079 → 1.2.1083: Proposition 3.11 is spent inside
  the decomposition's world but is a product
  decomposition of unipotent groups, not the double-coset
  decomposition of the group; the citing chain spends
  1079 directly (Chapter 54's multiplication assertion).
- 1.2.1082 → 1.2.497: the classification (the standard
  ones are the only parabolic k-subgroups containing P;
  each is its own normalizer in G_k) against the setting
  — the theorem side of this neighbourhood is weighed at
  (v) on 1080, whose scroll names 497 itself.
- 1.2.1084 → 1.2.1085: same paper — the split shadow's
  construction (Theorem 7.1) against the diagram
  computation (Theorem 6.13). Distinct theorems, spent
  apart.
- 1.2.1085: stands alone — no held Tits-index scroll; the
  relative diagram is filed here first, as the seed of
  the index its own scroll names.
- 1.2.1073 → 1.2.1071: the Noetherian graded ring's local
  conditions (the treatise's Chapter III programme)
  against the completion proposition (its Chapter I) —
  the book's own architecture keeps them in different
  chapters; the local conditions are claims 1071 nowhere
  holds.
- Pass #50's five pairs re-checked against Papers
  096–099: (1059→949), (1059→1037), (1047→962),
  (1064→1024), (1057→1014). Paper 096's 1069 names 1047
  as its algebraic dress's original — a third dress in
  1047's family, weighed fresh at (iii) on 1069's side;
  it does not move the (1047→962) separation (quotient
  against subspace of a dual). Paper 098's 1074 testifies
  about 1057 (the homology standings rest on its finite
  generation) without touching the (1057→1014)
  separation. Paper 099's 1083 names 505 and 1000 as its
  descendants — weighed at (iv) on 1083's side. Their
  weighings stand. Pass #49's five pairs: untouched by
  Papers 096–099; their weighings stand.

## The five weighings (all held apart)

The full evidence is on the record at 1.1.5; the separating
claims, one line each:

(i) 1.2.1074 (finite generation over U(n)) → 1.2.1058
(finite generation over U(n) and over U(p)) — the nearest
pair. One theorem in two filings: 1058 is Hecht-Schmid's
Lemma 2.22, attributed there to Casselman-Osborne [10],
with its Corollary 2.23 (finite generation over U(p),
the finiteness Proposition 2.24's proof runs on); 1074 is
the source paper's own filing, holding its Corollary 1.2
(the minimal-parabolic form Paper 082 spends) and the
theorem's own seat, whose printed scope stands open at
Q443/Q447. The U(p) corollary stands in the quotation
alone; Corollary 1.2 stands in the source alone.

(ii) 1.2.1066 (the Artin-Rees property for
enveloping-algebra ideals) → 1.2.935 (the Artin-Rees
lemma for Casselman-Wallach representations). 1066 is a
property of an ideal generated by a nilpotent algebra,
quantified over submodules — the external warrant both
citing papers quote (Chapter 54 in the strong form;
Paper 082 jointly with McConnell's theorem). 935 is
Paper 082's Lemma 14.2: a property of the two
Casselman-Jacquet functors on the Casselman-Wallach
category, quantified over short exact sequences, proved
by transfer through globalization, and carrying the
boundary its own paper marks (Remark 1.5: no Artin-Rees
lemma for Rep^{infty,F} in general). 1066's scroll draws
the line itself: that lemma is the citing paper's
construction; this theorem is the external warrant.

(iii) 1.2.1069 (the restriction of an admissible module
to a parabolic subalgebra) → 1.2.1047 (the Jacquet module
of an admissible (g,K)-module). 1069's scroll names 1047
itself: its coinvariants M/nM are "the Jacquet module of
1.2.1047 in its algebraic dress." Separating: 1047
quotients by the closure of n's action, inside the first
volume's Chapter 4 architecture (the three applications,
the asymptotic arc, ancestry of 1.2.507 and 1.2.962);
1069 takes no closure, stands over an algebraically
closed field of characteristic zero, and holds the
admissibility of the restricted module and property
(n)'s nonvanishing as the passage's organizing theorem
— claims 1047 nowhere holds.

(iv) 1.2.1083 (the Bruhat decomposition over k) →
1.2.1000 (the Bruhat filtration of the smooth principal
series). A decomposition of the group (G_k the disjoint
union of the double classes P_k w P_k over the relative
Weyl group; the product map an isomorphism of varieties,
defined over k at k-points) against a filtration of one
representation (sections of the principal series flat on
Z_p, with Theorem 4.1's graded computation). The
disjointness and the variety isomorphism stand in 1083
alone; the flatness filtration and its graded module in
1000 alone. 1083's scroll states the descent itself.

(v) 1.2.1080 (Levi decompositions over k) → 1.2.497 (the
standard parabolic setting Q = LU). Theorems 3.13–3.14
(existence of a k-Levi for every normalized H, both
halves defined over k, conjugacy by a unique element of
R_u(H)_k) against one paper's stage (a fixed minimal
parabolic P = MAN, the complexified algebras as working
objects, the flag variety X = G/P). The conjugacy over k
is a claim no setting holds; the paper's fixed data are
claims no theorem holds. 1080's scroll names the
relation: 497's decomposition is this theorem's real
case.

## Splits and retirements

Splits: none among the twenty-one new concepts (1065/1067/
1068 are a property, its descent, and its application;
1070–1073 are the treatise's four objects in its own
architecture; Paper 099's ten are distinct theorems). The
declined split of 1.2.884 was re-weighed: its text is
unchanged since Paper 077 (verified in the census — the
scroll's last revision block is Paper 077's, Chapter 95)
and Papers 096–099 touch nothing in it — stands declined,
no new evidence. Retired: none.

## Areas audit

THE DEFECT — verified on the bytes: in the path scroll
1.5.5, the numbered entries of the walk's recent block run
…26. Paper 096 (Chapter 114), then 29. Paper 099 (Chapter
117). Entries 27 (Paper 097, Chapter 115) and 28 (Paper
098, Chapter 116) are absent entire — no numbered head and
no surviving tail block; search of the scroll's bytes
finds neither paper's name, chapter, or title anywhere in
it. This is the Pass #50 defect's sibling, one degree
further gone: there the entry survived as a tail; here
nothing survived. Charter rule 16 requires the path to
carry every taking-in; as it stood, a reader of the path
passed from Paper 096 to Paper 099 with two filings
invisible. Repair judged warranted and made in this pass:
both entries restored from Chapter 115's and Chapter 116's
own scrolls (115.1.1, 115.2.2; 116.1.1, 116.2.2) in the
neighbours' standing form, between entry 26 and entry 29,
verified in the built phext (entry order 26 < 27 < 28 <
29; each restored head present exactly once).

The two earlier repairs were audited and stand: Paper
093's numbered head (restored at Pass #50) stands in the
path between entries 22 and 24; and the concept map's
cluster account at 1.1.5 carries the walk paragraphs in
order — Paper 097's ahead of Paper 098's, Paper 099's
after — as leg 63 restored them (the paragraphs stand at
the cluster account's tail, read entire in this pass's
census).

Areas otherwise current. 1.5.3's headed tally passage
("# 1.6.5 — The tally at Paper 099") carries the registry
at 2,465 with the full split, 1,085 canonical concepts
over 381 foundations, and state machines 366 held (329
stated, 37 inferred) — every figure equal to this pass's
extraction. 1.5.2 carries the machines of Chapters 115,
116 and 117 by name. 1.5.4's standoff companions run "and
so on to 117.3.1" (116 of them). 1.5.6's count: 498 named
researchers and six companies.

## Integration

integrate_restructure51.py, mirroring Pass #50's script:
the builder's sha256 asserted at the script's head against
the entry hash (188a80c7…) and re-verified immediately
before the build; three anchored edits, each anchor
counted exactly once before replacing — E1 the record at
the head of 1.1.5 (anchor: the Pass #50 record's head),
E2a the path repair (anchor: entry 29's head, unique in
the builder; the two restored entries inserted ahead of
it, inside the same builder string that carries entry
26's tail), E2b the pass's path entry replacing the
standing NEXT block (leg 63's one-line form, counted
once). Assertions on the pass's texts taken from the
texts' own written bytes. Builder sha256 after
integration:
e945940d0ed370188f9edbdf0df78e48521cdd799ccbb1318fc4f6aa78edd099.
Build: 2,465 scrolls, 5,864,858 bytes, sha256
c935ad040a6b33479393a5c8d86931805b343fb746a712e32e4ba68da77b3df5;
copied to restructure-51/after.phext, hash verified; the
live research.phext is that build. Scroll diff before →
after: exactly two scrolls changed — 1.1.5 (+9,278 chars)
and 1.5.5 (+5,433 chars); none added, removed, or
renumbered. Paragraph rule: 16/16 markers PASS, including
both restored heads present exactly once, the entry order
26 < 27 < 28 < 29, the old NEXT block's count 0, and the
new NEXT operative as the path scroll's last block.

## TLUF (the closing proof)

Run on ni-knight against the entering snapshot and the
restructured build, inputs hash-verified on the node
(4786a9b1… / c935ad04…), binary
~/tluf-solver-build/target/release/tluf-solver:

- check (restructured): "registry: section 1.1.1/1.1.1/1.4.
  — 2459 listed entries + 6 section pages (True/stipulation
  by self-entry); counts: True 674 (stipulation 454,
  verified 220); False 2 (refuted 2); Unknown 1782
  (attributed 1611, open 89, synthesis 80, estimate 2);
  Fiction 7 (construction 7); verdict: ACCURATE;
  assumptions: none" — exit 0.
- preserve (before → after): "diff: 0 additions, 0 legal
  transitions, 2465 unchanged; verdict: ACCURATE;
  assumptions: none" — exit 0.

## Phextura (dual maintenance)

- convert.py run on the restructured build with the
  registry drawn from the entering snapshot (the
  extractor's registry.json written beside the pass's
  extractor copy; source sha c935ad04…; conversion report
  work/conversion-report-restructure51.json): 2,590 scrolls
  out, body 2,465, bibentries 116, keyed objects 1,812.
- replay_restructure51.py written fresh for this pass
  (syncbase work/research-post099.phextura): base sync 0
  added / 0 changed / 0 removed — the shadow's live
  post-099 state is the post-099 conversion's Body entire.
  Transaction derived from the Body diff: 0 inserts / 2
  replaces / 0 removes (1.1.5 concept-map, 1.5.5 area); 0
  keys minted; bibliography inserts 0; concepts after from
  log 1085; NI none (no filing). Compared against the
  direct conversion: 2,588 same / diff []; 2,590 scrolls
  both sides.
- The shadow was advanced (research.phextura := the replay
  output) BEFORE the validating run, and validate.py was
  run against this pass's own conversion report: GREEN —
  2,590 scrolls (Body 2,465 / bib 116 / object table 1 /
  warrant 1 / supplements 2 / metadata 5); content
  accounted 2,465, content_bad []; char accounting exact
  (268,056 = 268,056); L1 refs 25,317, dangling 0; L2 refs
  999, failed 0; object table 1,812 entries = 1,812 key
  lines; checksum declared = recomputed
  (8a67c0cd3c5dcb2527b516068c61a5cd); warrant edges
  stipulation 454 / citation 1,911 / measurement 2 /
  fiction-device 7, no bad targets.

## Mastery

Untouched (rule 17). No mastery write was made by this pass;
no push tool was invoked.

## Bookkeeping

The pass's note appended to the walk task
26.7.9/9.12.20/17.6.9 in ~/workspace/phext/tasks-source.json
(82 notes now stand); tasks.phext rebuilt and --check prints
CURRENT (sha256
7b1e4164ae22aa5cd9098a3e63b80ef09e65010e1d05cff246ab5fafae4db325).
Queue untouched (624 lines).

## Cost profile

- Candidates weighed: 5. Candidates considered and not
  weighed: 17 items (listed under Candidate selection).
- Evidence per candidate: both scrolls entire, from the
  built phext's bytes (the census), plus the citing
  chapters' synthesis scrolls where a placement was
  load-bearing (115.2.2, 116.2.2).
- Scrolls changed: 2 (1.1.5, 1.5.5), by 3 anchored edits.
- External fetches: 0. The pass ran entirely on held texts.
- Owned items: the first conversion attempt pointed
  convert.py's --registry at the snapshot phext itself and
  died on a JSON decode error before writing anything —
  the registry is the extractor's JSON, which the pass's
  own extraction had already written beside its copy;
  the conversion was re-run with it and landed clean. The
  build leg ran from the builder's own directory and so
  installed the restructured build as the live phext
  directly (the builder writes beside itself); the
  installed file's hash was verified against after.phext
  before any later leg ran, and the scroll diff was taken
  against the snapshot entire. No filed number rested on
  either slip.

## What surprised me

The path defect came back one degree worse. Pass #50 found
Paper 093's entry surviving as a headless tail and restored
its head; this pass's audit found Papers 097 and 098 not
maimed but missing — no head, no tail, nothing — in the one
scroll whose whole duty is that nothing taken in goes
unlisted, and they vanished in the two filings immediately
after the pass that had just repaired the same scroll. The
chapters themselves were filed entire and proven; only the
index forgot them. And the nearest merge of the pass was
the walk's own shape in miniature: the theorem and its
quotation, filed two papers apart, each holding a corollary
the other cannot — the source's Corollary 1.2, spent by
Paper 082, and the quotation's Corollary 2.23, which exists
only because Hecht and Schmid needed finite generation over
U(p) and derived it in passing. The book keeps both because
the field kept both: a result and the corollary its quoters
added to it are two claims, not one.
