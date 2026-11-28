# Restructuring Pass #50 — distillation

Run EE 756–758, 2026-11-25. Standalone pass — no taking-in.
Trigger: the concept-count arm set by Pass #49 (Paper 125 or
1,060 canonical concepts); Paper 095's filing brought the
ledger to 1,064, crossing 1,060 at that filing's sixth concept
(1.2.1060, Frobenius reciprocity).

Verdict: five merges weighed on the record, all held apart;
no splits; nothing retired; the registry's standing is
unchanged (2,408 entries before and after). One area repair
under the rule 16 audit: Paper 093's path entry, which stood
as a bare tail block with no numbered head, is restored to
its full numbered form. Next trigger: Paper 130 or 1,080
canonical concepts (Pass #51).

## The prescription, read first-hand before the pass began

Three sources, agreeing: (1) the path scroll 1.5.5's NEXT
block in the built phext — "NEXT: Restructuring Pass #50
falls due before Paper 096 — the 1,060 canonical-concept
line is crossed at this filing; the next paper is Paper 096;
questions stand open at Q432."; (2) Pass #49's record at the
head of 1.1.5, closing "Next restructuring pass due at Paper
125 or 1060 canonical concepts" — the paper arm reads Paper
125 and the walk stands at Paper 095 filed, so the concept
arm fired; (3) charter rule 8.

## Entry state, verified first-hand

- research.phext sha256
  305503c4d7954f3519ed9806a193567ec16068c39fb90d9b475f4c9382e9acb1
  — matches the brief; snapshot copied to
  restructure-50/before.phext, snapshot hash verified
  identical after copying.
- The unedited builder (live sha256
  9c60eb5f7587b822d58c3759a78d88516f7a52b5dc1d0fdb25cfdd2a352165da;
  a pre-pass copy stands at restructure-50/builder.pre50.py)
  reproduced the entry hash byte-for-byte in scratch: 2,408
  scrolls, 5,702,903 bytes.
- Registry extraction run on the snapshot (the live
  epistemic extractor copied fresh, its EXPECTED_SHA set in
  the copy to the entry hash — the live file's own constant
  is a stale 531badc9…): totality OK, scrolls == entries ==
  2,408; True 666 (454 stip / 212 verified); Unknown 1,733
  (1,570 attr / 85 open / 76 syn / 2 est); False 2; Fiction 7
  — every figure matches the brief's itemization exactly.
- Census extracted from the snapshot's bytes into
  restructure-50/census_*.txt and read entire: the record
  head (1.1.5), the path (1.5.5), the areas (1.5.2, 1.5.3,
  1.5.4, 1.5.6), 1.2.884, Chapter 111's scrolls, and the
  concept bands 1.2.495–508, 931–953, 962–1064 entire.

## Candidate selection

The candidate ground was the newest filings' twenty concepts
(1.2.1045–1.2.1054 from Paper 094; 1.2.1055–1.2.1064 from
Paper 095) against the held band, the triangle's concepts,
and each other, under the house test: not "do the papers say
the same thing" but "would either scroll lose a claim the
other cannot hold." Five pairs were weighed (below).
Considered and not weighed, each with its ground:

- 1.2.1056 → 1.2.1061: same work; the descent of exponents
  is the vanishing theorem's weak form and engine (1061's
  own scroll: "The proposition is the weak form of the
  vanishing theorem's descent"), and 1056 also carries the
  eigenspace labelling, the rho_P shift (2.29)–(2.31), and
  the no-cancellation consequence; the paper states and
  uses the two apart (Proposition 2.32 vs (1.5)). A
  proposition and the theorem it serves.
- 1.2.1060 → 1.2.1040: reciprocity against the
  Frobenius-extension criterion class — 1040's class is
  defined by a reciprocity-shaped morphism condition, but
  it is a property of extensions, carrying the
  n-adic-completion criterion (1.2.1037) and Theorem 7.6's
  keystone; 1060 is the isomorphism itself, priced through
  H_0(n, V) with its rho_P twist, spent by Paper 082 as
  [HS83, Theorem 4.9]. A criterion class quantifying over
  extensions is not the isomorphism it tests by. (Headword
  search verified: no other held Frobenius-reciprocity
  scroll exists; 1060 stands alone.)
- 1.2.1049 → 1.2.1044: the arc against the expansion —
  1049 is a whole chapter filed at contents level whose own
  scroll files the descent question as open (Q427: which of
  the later forms descends from this chapter's, and which
  from the 1983 paper's, the held record does not say);
  merging would prejudge an open question the book itself
  keeps open.
- 1.2.1049 → 1.2.1024: two contents-level arcs, RRG I
  Chapter 4 against RRG II Chapter 12 — successive panels
  of one treatise (1.2.1054), and 1049's scroll names
  1024's subject as one of the three later forms it stands
  against. Panels of a design are not one concept.
- 1.2.1050 → 1.2.1058: finiteness in two forms — 1050 the
  equivalence of finite generation and finite length as
  classical usage, warranted three ways ([Ca89 p. 394],
  [Wa88 Chapter 4], [AGS15a Theorem 2.2.2]); 1058 the
  generation theorem itself over U(n_m) (Lemma 2.22,
  Casselman-Osborne) with Corollary 2.23 over U(p), spent
  directly by Chapter 54. An equivalence of notions is not
  a theorem over a specific algebra.
- 1.2.1045 → 1.2.497: the group in two generalities — 1045
  the book's Borel-Wallach definition (algebraic,
  transpose-invariant, finite coverings of open subgroups;
  nonlinear groups included), 497 Paper 036's stage (a
  finite-index subgroup of the real points of a connected
  linear reductive group, with its parabolic decomposition
  as the paper's working setting). A definition of the
  class is not one paper's stage set inside it.
- 1.2.1046 → 1.2.1022 (and 1.2.1034): the ruler against the
  measurement — 1046 files the norm itself, the appendix's
  key comparison for Banach representations ('[RRGI]
  2.A.2.2': operator norm bounded by C·‖g‖^r), and Paper
  082's direct spend of the appendix for its algebraic
  scale; the growth conditions quantify over the norm but
  state estimates, not the norm's construction. The pair
  1034→1022 itself was weighed at Pass #49 and stands.
- 1.2.1048 → 1.2.1012: the two warrants Chapter 54 cites in
  one breath ('see [Wal88, Proposition 4.2.3] and [HT98,
  Proposition 3]') — 1048 the embedding theorem and the
  strict coresolution by induced representations that the
  comparison proof's load-bearing step runs on; 1012 the
  reduction of the globalization comparison to the
  principal-series case, transporting resolutions between
  the two completions (1.2.1009). Both run embed-and-resolve,
  but for different theorems; each scroll's claim is indexed
  to its own theorem.
- 1.2.1051 → 1.2.966: cited-neighbourhood, not sameness —
  1051 files the four 'well-known properties' from [Wal88]
  that Abe's Proposition 7.1 proof runs on; 966 is Abe's
  own Lemmas 4.5–4.6, the deformation and pole removal — a
  different part of Abe's paper, the analytic input Paper
  083 follows (1.2.945). Properties of functors are not a
  deformation argument.
- 1.2.1051 → 1.2.962: a property list is not the functor —
  1051's four properties quantify over J, J*, D0 and
  Gamma∘C of Paper 086's framework and are filed at their
  cited source ([Wal88], via Paper 086's Proposition 7.2
  spend); 962 is the functors' definition. The functor pair
  itself is weighed at (iii) on its other side.
- 1.2.1052: stands alone — headword search found no held
  Langlands-classification scroll; its vocabulary
  (Langlands quotients, the rank induction of 1.2.1042,
  the quotient theorem in 1.2.1020's endgame) is spent by
  other scrolls, but a parametrization theorem is not the
  theorems that spend it.
- 1.2.1053: stands alone — no held twin found by search;
  the fundamental series is the classification's supply
  side (1.2.1052), filed at its chapter, the ancestor in
  its book of the (g,K)-cohomology theory of its Chapter 9.
- 1.2.1055 → 1.2.1063: same work — Osborne's identity on
  the Levi (Theorem 3.6, priced by homology against the
  exterior algebra of n) against its Cartan form (Theorem
  7.22, priced by b-homology against the Weyl denominator,
  with Corollary 7.24); the paper states them as different
  theorems, the Cartan form being the general case of the
  proof. A theorem and its restated general case, used
  apart.
- 1.2.1062: stands alone — no held twin found by search;
  coherent continuation is a transport on the identity
  itself, across the family of judged objects, one of
  Paper 095's two stated machines.
- 1.2.1054 → 1.2.1033: a design kept against a projection
  abandoned — 1054 Wallach's two-volume design, both
  volumes standing, the sequel's chapters numbering on from
  this volume's; 1033 Corwin & Greenleaf's projected second
  volume, which no witness carries. Each scroll's claim is
  its own book's record.
- Pass #49's five pairs re-checked against Papers 094–095:
  (1034→1022), (1035→496), (1042→1017), (1037→507),
  (1041→1020) — Papers 094–095 touch none of the ten
  scrolls, except that 095's 1059 names 1037 as one of its
  two descendant dresses; that pressure is weighed fresh at
  (ii) on 1059's side, and the #49 pair (1037→507) itself
  is unchanged. Their weighings stand. Pass #48's five
  pairs: untouched by Papers 094–095; their weighings stand.

## The five weighings (all held apart)

The full evidence is on the record at 1.1.5; the separating
claims, one line each:

(i) 1.2.1059 (the [n]-part of the dual) → 1.2.949 (the
Casselman-Jacquet module as the locally nilpotent part) —
the nearest pair. One construction in ancestor and
descendant dress: 1059's own scroll names 949 (with 1037)
as "the ancestor form of a mechanism the book already holds
twice in its descendants' dresses." Separating: 1059's
functor is exact (Lemma 2.36, by the Artin-Rees lemma for
U(n)) and computes the dual's whole n-cohomology (Lemma
2.37: H^p(n, V^[n]) = H^p(n, V*) in every degree — the lemma
Paper 084 spends in its introduction as 'a theorem of
Hecht-Schmid'); 949's functor is left exact and not right
exact in general, its exactness a theorem proved only where
its argument needs it, on the Bruhat sequences (1.2.950).
One functor cannot stand under both exactness standings.

(ii) 1.2.1059 → 1.2.1037 (the n-adic completion and its
dual) — the second descendant dress 1059 names. 1037's
n-adic dual is definitionally the same subspace
construction. Separating: 1037's dual stands only as one
half of a pair — the partner of the completion V[n] inside
the engine carrying Proposition 5.5 (both functors exact),
5.6 (the canonical map an injection, credited to Beilinson
and Bernstein), 5.7 (the projection embedding every
extension of Sections 7–8 is built on), 5.8 (every
Harish-Chandra module has finite length, proved through the
completion's duality). 1059's [n]-part stands alone as a
functor on U(n_m)-modules with its own exactness route and
Lemma 2.37's cohomology computation, which 1037 nowhere
holds.

(iii) 1.2.1047 (the Jacquet module of an admissible
(g,K)-module) → 1.2.962 (the generalized Jacquet modules).
The plain functor against its twisted generalization; 962's
own scroll records "At eta = 0 the construction is
conservative at its origin: J^0_0(V) is Casselman's Jacquet
module J*(V) itself, by Wallach's automatic continuity
theorem [Wal83, Theorem 4.8]." Separating: 1047 is the
coinvariant quotient — V modulo the closure of n's action —
a quotient construction on the module itself, at a general
parabolic, the engine of RRG I's Chapter 4. 962's two
variants are subspaces of duals — generalized
eta-eigenvectors inside the continuous dual V' and inside
the algebraic dual (V_K-finite)* — subobjects, not
quotients, at a minimal parabolic with a character eta.
Different sides of duality, different ambient categories.

(iv) 1.2.1064 (leading exponents coincide, and the
temperedness criterion) → 1.2.1024 (the theory of the
leading term). The leading-exponent complex in two books.
Separating: 1064's exponents are homology exponents — the
labels of the generalized eigenspaces H_p(n, V)_nu of
1.2.1056 — and its Theorem 8.1 is an identification across
the character/homology divide, proved from Osborne's
identity, with Corollary 8.3 (matrix-coefficient exponents,
on Milicic's characterization), 8.4 (semisimplification),
and 8.10 (the temperedness criterion: V is tempered iff its
character has order of growth zero; matrix coefficients in
L^p(G) iff the character's order of growth is less than
1 − 2/p). 1024 is RRG II's Chapter 12 filed at contents
level with expressly no statement of its theorems filed.
1064 holds theorem statements 1024's filing deliberately
does not; 1024 holds the book's asymptotic panel in the
two-volume architecture (1.2.1054) that 1064 nowhere
enters.

(v) 1.2.1057 (the homology groups are Harish-Chandra
modules for the Levi) → 1.2.1014 (the u-homology as a
finite-dimensional module). The homology's category
standing in two forms. Separating: 1014 (Paper 090's setup)
stands at a minimal parabolic and concludes
finite-dimensionality — "evident, the paper says, from the
Koszul complex" — the setup that makes Casselman's theorem
a claim about maps between finite-dimensional modules.
1057 (Proposition 2.24) stands at a general parabolic and
concludes the Harish-Chandra property for MA — proved by
resolving V by free U(p)-modules of finite rank (possible
by 1.2.1058's finite generation), identifying H_p(n, V)
with the homology of the coinvariant complex (2.26),
checking the four Harish-Chandra conditions, the
center-finiteness carried across by Lemma 2.21's
annihilation transport; it is the result Chapter 54 spends
twice for its H_i(u, V) standing in HC(l, K_L). Neither
claim implies the other.

## Splits and retirements

Splits: none among the twenty new concepts. (1055/1063 are
one theorem in its Levi and Cartan statements, filed as the
paper states them; 1056/1061 are a theorem and its weak form
in one argument; 1047's coinvariants and 1051's duality
properties are different objects; nothing filed as one
scroll is two concepts.) The declined split of 1.2.884 was
re-weighed: its text is unchanged since Paper 077 (verified
in the census — the scroll's last revision block is Paper
077's, Chapter 95) and Papers 094–095 touch nothing in it —
stands declined, no new evidence. Retired: none.

## Areas audit

All areas current except the one defect. 1.5.3 carries the
registry at 2,408 with the full split, and contains the
headed tally passage "# 1.6.5 — The tally at Paper 095 — THE
REGISTRY: 2,408 entries. True 666 (stipulated 454, verified
212); Unknown 1,733 (attributed 1,570, open 85, synthesis
76, estimate 2); False 2; Fiction 7" (the passes' "1.6.5"
citation is this passage inside 1.5.3 — Chapter 1 has only
five sections in the current layout; no separate 1.6.x
scroll exists). 1.5.4's standoff companions run "and so on
to 113.3.1" (112 of them). 1.5.6 carries 492 named
researchers and six companies, and "103 checks stand run".
1.5.2 carries Chapter 113's two stated machines; the
machines tally in 1.5.3: 362 held (325 stated, 37 inferred).

THE DEFECT — verified on the bytes (leg 58's observation
stands): in the path scroll 1.5.5, the numbered entries run
…22. Paper 092 (Chapter 110), then 24. Paper 094 (Chapter
112), 25. Paper 095 (Chapter 113) — there is no numbered
"23. Paper 093" head. Paper 093's entry survives only as a
bare tail block standing between entry 22's end and Pass
#49's own (unnumbered) path entry. Charter rule 16 requires
the path to carry every taking-in with its date, title,
chapter, NI, axis flag, and Oracle progress; as it stood, a
reader of the path could not tell whose entry the tail
belonged to except by its concept range. Repair judged
warranted and made in this pass: the entry's head and body
restored from Chapter 111's own scrolls (111.1.1, 111.2.2)
in the neighbours' standing form, ahead of the surviving
tail, whose bytes are untouched. The scroll's own head is
untouched — the edit restores a missing entry head inside
the body; it does not replace the scroll's head line
(standing lesson 1 respected). The restored entry now reads
"23. Paper 093 (Chapter 111) — W. Casselman, 'Canonical
extensions of Harish-Chandra modules to representations of
G', Canadian Journal of Mathematics 41 (1989), no. 3,
385-438: cluster AR extended to thirteen papers — … Eleven
concepts (1.2.1034-1.2.1044), no revision, …" — the full
text stands in the built phext at 1.5.5.

## Integration

integrate_restructure50.py, mirroring Pass #49's script:
the builder's sha256 asserted at the script's head against
the entry hash (9c60eb5f…) and re-verified immediately
before the build; three anchored edits, each anchor counted
exactly once before replacing — E1 the record at the head
of 1.1.5 (anchor: the Pass #49 record's head), E2a the path
repair (anchor: the surviving tail's opening inside the
1.5.5 builder string — the same concept range occurs at two
other builder sites in different forms, so the anchor spans
the tail's full opening lines), E2b the pass's path entry
replacing the standing NEXT block. Assertions on the pass's
texts taken from the texts' own written bytes. Builder
sha256 after integration:
b4f35f80ccb563d4a4ea0812b3eaa3333b3ac979d20228287202ff134696eb49.
Build: 2,408 scrolls, 5,716,358 bytes, sha256
c499e54c857c601fd10de2a7f9db9bebc9ab8a15ba410d501c04442f851bf1a6;
copied to restructure-50/after.phext, hash verified.
Scroll diff before → after: exactly two scrolls changed —
1.1.5 (+10,086 chars) and 1.5.5 (+3,297 chars); none added,
removed, or renumbered. Paragraph rule: 15/15 markers PASS,
including the restored "23. Paper 093 (Chapter 111)" head
present exactly once, the entry order 22 < 23 < 24 < 25,
the old NEXT block's count 0, and the new NEXT operative as
the path scroll's last block.

## TLUF (the closing proof)

Run on ni-knight against the entering snapshot and the
restructured build, inputs hash-verified on the node
(305503c4… / c499e54c…), binary
~/tluf-solver-build/target/release/tluf-solver:

- check (restructured): "registry: section 1.1.1/1.1.1/1.4.
  — 2402 listed entries + 6 section pages (True/stipulation
  by self-entry); counts: True 666 (stipulation 454,
  verified 212); False 2 (refuted 2); Unknown 1733
  (attributed 1570, open 85, synthesis 76, estimate 2);
  Fiction 7 (construction 7); verdict: ACCURATE;
  assumptions: none" — exit 0.
- preserve (before → after): "diff: 0 additions, 0 legal
  transitions, 2408 unchanged; verdict: ACCURATE;
  assumptions: none" — exit 0.

## Phextura (dual maintenance)

- convert.py run on the restructured build with the
  registry drawn from the entering snapshot
  (work/research-restructure50.phextura; source sha
  c499e54c…; conversion report
  work/conversion-report-restructure50.json): 2,529 scrolls
  out, body 2,408, bibentries 112, keyed objects 1,783.
- replay_restructure50.py written fresh for this pass
  (syncbase work/research-post095.phextura): base sync 0
  added / 0 changed / 0 removed — the shadow's live post-095
  state is the post-095 conversion's Body entire.
  Transaction derived from the Body diff: 0 inserts / 2
  replaces / 0 removes (1.1.5 concept-map, 1.5.5 area); 0
  keys minted; bibliography inserts 0; concepts after from
  log 1064; NI none (no filing). Compared against the
  direct conversion: 2,527 same / diff []; 2,529 scrolls
  both sides.
- The shadow was advanced (research.phextura := the replay
  output) BEFORE the validating run, and validate.py was
  run against this pass's own conversion report: GREEN —
  2,529 scrolls (Body 2,408 / bib 112 / object table 1 /
  warrant 1 / supplements 2 / metadata 5); content
  accounted 2,408, content_bad []; char accounting exact
  (266,220 = 266,220); L1 refs 25,074, dangling 0; L2 refs
  999, failed 0; object table 1,783 entries = 1,783 key
  lines; checksum declared = recomputed
  (e1ecc00668d94f939a1ce7cc08e939ee); warrant edges
  stipulation 454 / citation 1,858 / measurement 2 /
  fiction-device 7, no bad targets.

## Mastery

Untouched (rule 17). No mastery write was made by this pass;
no push tool was invoked.

## Bookkeeping

The pass's note appended to the walk task
26.7.9/9.12.20/17.6.9 in ~/workspace/phext/tasks-source.json
(77 notes now stand); tasks.phext rebuilt and --check prints
CURRENT (sha256
c645c47aa74236fb165f2af1a601443386164972dd0a592403b8fda0efd4e851).
Queue untouched (624 lines).

## Cost profile

- Candidates weighed: 5. Candidates considered and not
  weighed: 16 items (listed under Candidate selection).
- Evidence per candidate: both scrolls entire, from the
  built phext's bytes (the census), plus the citing
  chapters' scrolls where a spend was load-bearing
  (1.2.508, 1.2.950, 1.2.945, 111.2.2).
- Scrolls changed: 2 (1.1.5, 1.5.5), by 3 anchored edits.
- External fetches: 0. The pass ran entirely on held texts.
- Owned items: one citation in the record draft ("its
  record at 112.1.4", for where leg 58 filed the path
  observation) was struck before integration — the
  coordinate could not be verified on the bytes; the record
  now says only that the loss was observed at Paper 094's
  filing, which the brief and this pass's own verification
  support. One import error in the first paragraph-rule
  script (wrong function name from the house parser),
  corrected and re-run entire; the phext never moved.

## What surprised me

The trigger concept did it a third time in a new key. The
1,020 line fell on goodness and the 1,040 line on
regularity — the two agreement predicates of the theory's
two proofs. The 1,060 line fell on 1.2.1060, Frobenius
reciprocity: a theorem Paper 095 does not even prove but
quotes from Casselman, the oldest tool in the room. And the
pass it forced found the book's own path missing the head
of the very entry — Paper 093, Casselman's article — whose
theorem the reciprocity serves. The record's defect and the
record's content were pointing at the same author. Also:
1.2.1059 names its own descendants in its own scroll — the
ancestor files the family tree itself — and still cannot
merge with either of them, because what separates the
family is not the construction but its standing: exact in
the ancestor, a theorem-to-be-proved in the descendant.
