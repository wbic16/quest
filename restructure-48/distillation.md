# Restructuring Pass #48 — distillation

Standalone pass, no taking-in. Run 2026-11-25, EE 738–739, on the
concept-count trigger set by Pass #47: 1,025 canonical concepts
cross the 1020 line, the crossing made by Paper 091's filing (the
ledger reached 1020 at that filing's fourth concept, 1.2.1020
itself — goodness, the property on which Wallach's proof of the
Casselman–Wallach theorem turns). Five merges weighed on the
record and all held apart; splits none; retired none; the
registry's standing unchanged — 2,333 entries before and after —
and the zero-change claim evidenced by the full proof legs, not
asserted. The pass's trace is its record at 1.1.5 and its path
entry at 1.5.5: exactly two scrolls differ between the entering
and leaving phext.

## The prescription, read first-hand before the pass began

Three sources, agreeing: (1) the path scroll 1.5.5's NEXT block
in the built phext — "NEXT: the next paper is Paper 092;
Restructuring Pass #48 stands due before it, the 1,020-concept
line having been crossed at Paper 091; questions stand open at
Q412."; (2) Pass #47's record at the head of the restructuring
log (1.1.5), closing "Next restructuring pass due at Paper 115
or 1020 canonical concepts" — read in the built phext's bytes:
the paper arm reads Paper 115, and the walk stands at Paper 091
filed, so the concept arm (1020) is the one that fired;
(3) charter rule 8: the trigger set by one pass is met by a
standalone restructuring pass, executed entire before the next
paper. The next trigger follows the passes' own cadence
(+5 papers / +20 concepts from the previous line, as
#44→#45→#46→#47): **Paper 120 or 1040 canonical concepts**.

## Entry state, verified first-hand

- research.phext sha256
  11beda41b4a75d26e2689629ffc97a82db87cd0f988f1214e57945e999e3b1b6
  — matches the brief; snapshot copied to restructure-48/
  before.phext and the snapshot's hash verified identical after
  copying. 2,333 scrolls; 5,512,038 bytes.
- The unedited builder (sha256
  03253ac6bbc6bd096b0cf0d7e8e2489b1a4d8ba5ac20a00c3969bac0bed0b34e)
  reproduced the entry hash byte-for-byte in scratch before any
  edit — the builder at the pass's opening is the builder of the
  entering state.
- Registry extraction run on the snapshot (the house extractor,
  copied from the live epistemic extractor, whose EXPECTED_SHA
  already stands at the entry hash — leg 55's update; an earlier
  copy taken from restructure-47's script stopped at concept
  1008, its source branches ending at Paper 089, and was set
  aside unused): totality OK, scrolls == entries == 2,333;
  True 658 (454 stip / 204 verified); Unknown 1,666 (1,511 attr /
  81 open / 72 syn / 2 est); False 2 (refuted 2); Fiction 7
  (construction 7) — every figure matches the brief's
  itemization exactly.
- EE at the pass's opening computed from the formula: 738.

## Candidate selection

The census was read from the entering snapshot's own bytes: all
eighteen concepts filed by Papers 090–091 (1.2.1008–1.2.1025),
the held band they press against (1.2.495, 1.2.496, 1.2.498,
1.2.499, 1.2.500, 1.2.506), the triangle's comparison concepts
(1.2.947, 1.2.953), the chain and its canonicity (1.2.985,
1.2.987), the area scrolls (1.5.2, 1.5.3, 1.5.4, 1.5.6), the
tally (1.6.5), the path (1.5.5) and the concept map. Five pairs
were weighed on the record. Sixteen further pairs were
considered and not weighed, each with its ground:

- 1.2.1008 → 1.2.495 — the generalization axis: Pass #44's
  947→495 weighing ("a special case proved first is not the
  theorem that later generalizes it") covers it, and 1008
  stands on 947's side of that axis; additionally 495's
  isomorphisms are topological, with the closedness package, at
  arbitrary standard parabolics of real linear reductive
  groups, while 1008's are bare isomorphisms of
  finite-dimensional modules at a minimal parabolic of a
  connected semisimple group.
- 1.2.1010 → 1.2.947 — opposite sides of the comparison: 1010
  is the minimal-globalization comparison (Proposition 2), a
  premise standing on three warrants; 947 is the smooth-side
  theorem with no completion taken on either side. The
  reduction (1.2.1011) is what joins them, filed at its own
  scroll.
- 1.2.1011 → 1.2.1008 and → 1.2.1010 — same work: the move
  against its conclusion and against its premise; the filing's
  grain.
- 1.2.1013 → 1.2.506 — class against realization: 1013 is the
  generalized class at a minimal parabolic (induction from a
  finite-dimensional representation of the minimal parabolic,
  the principal series its irreducible case), the reduction's
  working material; 506 is Paper 036's principal series as the
  concrete bundle C^infinity(X, E) over the flag variety with
  its tempered structure, carrying the filtration (1.2.505) and
  the duality the proof runs on. Neither states the other's
  claim.
- 1.2.1014 → 1.2.498 — a property against a definition: 1014
  is the finite-dimensionality of u-homology and its
  Levi-module structure at a minimal parabolic, read off the
  Koszul complex; 498 is the Chevalley–Eilenberg complex
  itself, for a general Lie algebra h and module V, with
  quotient topologies.
- 1.2.1017 → 1.2.500 — theorem against functor: 1017 is the
  Casselman–Wallach theorem as the book proves it, an
  equivalence of categories over the Borel–Wallach class with
  the clause that every morphism extends continuously with
  closed image a direct summand; 500 is the functor as Paper
  036 spends it, on homology. Pass #47 weighed the chain
  against 500; this pair's pressure is carried in weighing
  (iii)'s closing sentence.
- 1.2.1018 → 1.2.985 — the mirror of weighing (iv) at the
  chain's far end: 1018's maximal globalization is a
  construction (the closure of the image of T_{k0}(V) in the
  algebraic globalization Ind_P(V/n^k V), left exact, its
  existence resting on the automatic continuity theorem,
  1.2.1021); 985's V^-omega is the chain's hyperfunction end,
  characterized by the forms' failure to reach it. The same
  shape of separation, weighed at (iv).
- 1.2.1009 → 1.2.985 — frame against chain: 1009's two functors,
  on all Harish-Chandra modules and exact, sit inside 985's
  chain as its V^omega and V^infty for irreducible modules;
  985 holds the distribution and hyperfunction ends and the
  forms clause; 1009 holds the Banach-globalization
  definitions and the exactness the reduction runs on.
- 1.2.1020 → 1.2.1017 — same work: the property against the
  theorem; 1020 holds goodness's functoriality clauses
  (11.7.2–11.7.4: conjugate duals, summands and subquotients,
  parabolic induction, square-integrable modules) which the
  theorem's scroll nowhere states; 1017 holds the equivalence.
  Filed beside by design.
- 1.2.1021 — no held pair: the automatic continuity theorem
  stands nowhere else in the book; 1.2.987 (norm canonicity)
  is a different theorem — about the growth norms on K-types,
  not about the continuity of homomorphisms.
- 1.2.1023 → 1.2.1017 — same work: the generality claim (three
  proofs of the era, two of them linear-only, the book the
  unique reference for the general result) against the
  equivalence statement; the claim is about the theorem's
  proofs, not the theorem.
- 1.2.1015, 1.2.1016 — the remark's scope and the unpublished
  theorem's proof state in 1998: records of a work's limits and
  of its field, with no held pair; 1016's warrants are
  distributed at 1010 and 1012, and the record itself is the
  filing.
- 1.2.1024, 1.2.1025 — contents-level chapters, each holding
  one chapter's record; 1025's error-and-repair record stands
  alone in the book.
- Pass #47's five held-apart pairs re-checked against the new
  filings: (998→952), (1000→505), (999→963), (1001→964) —
  Papers 090–091 touch nothing in any of the eight scrolls;
  (985→500) — Paper 091 files 1017–1023 in the pair's
  neighbourhood, and the pressure that filing creates is
  weighed fresh as this pass's (iii) in the 1009→500 form and
  (iv) in the 1019→985 form; the 985/500 pair itself is
  unchanged and its #47 weighing stands.
- Pass #46's five held-apart pairs — untouched by Papers
  090–091; their weighings stand.

## The five weighings (all held apart)

(i) **1.2.1008 (Casselman's comparison theorem at a minimal
parabolic) → 1.2.947 (Casselman's comparison theorem at the
minimal parabolic)** — the nearest pair this pass has weighed:
one theorem standing in two statements, each with its own
proof. 1008 files the theorem in the form the field held it
first: Theorem 1 of Paper 090, stated there as Casselman's,
unpublished — for a connected semisimple real Lie group with
finite center and a Harish-Chandra module M of an admissible
representation, the map on u-homology from M to its smooth
globalization is an isomorphism, the smooth side's homology in
particular finite-dimensional; its warrant is the remark's own
deduction, the reduction (1.2.1011) from the
minimal-globalization comparison (1.2.1010), whose three
warrants run through the D-module side of the theory. 947 is
the same case proved again a generation later (Li–Liu–Yu,
Theorem 5.2): for a real linear reductive group and a smooth
Fréchet moderate-growth V, V_K → V induces H_i(n, V_K) =
H_i(n, V) — no completion taken on either side — and dually
H^i(n, V') = H^i(n, V_K^*), a cohomological form 1008 nowhere
states; its proof uses distribution theory alone, expressly
setting aside the D-module machinery 1008's warrant chain runs
on, descending through 1.2.952 to the scalar comparison
(1.2.953).

(ii) **1.2.1012 (the principal-series reduction) → 1.2.947** —
the same proposition standing in two filings: Proposition 3 of
the remark, filed at 1012 as the step the remark's deduction
consumes, and named in 947's own text as a load-bearing piece
of its proof ("Hecht-Taylor's reduction ([12, Proposition
3])"). 1012 files the proposition in the remark's own
numbering — every module embeds into a generalized principal
series module (1.2.1013), resolutions transport to both
completions by the exactness of the two globalization functors
(1.2.1009) — and records the held text's boundary: the
publisher's preview stops inside this proof, at the resolutions
sentence. 947 spends the same proposition inside a different
architecture entire — duality ([8, Lemma 5.11]), the Jacquet
module's exactness (1.2.950), its regular-density form
(1.2.951), the two-filtration descent (1.2.952), the scalar
comparison (1.2.953) — machinery 1012 nowhere holds, in service
of the theorem of (i).

(iii) **1.2.1009 (the two canonical globalizations) →
1.2.500 (the smooth completion (−)^infinity)** — the pair
standing as one frame against its smooth member standing as
one functor. 1009 is the frame of Paper 090's first page: the
minimal globalization (analytic vectors in any Banach
globalization, Schmid) and the smooth (smooth vectors,
Casselman and Wallach) set side by side, both correspondences
exact functors — the exactness the principal-series reduction
(1.2.1012) runs on. 500 is one functor with its uniqueness:
W^infinity the unique Casselman–Wallach representation
(1.2.496) whose K-finite vectors are W, spent in Paper 036 on
homology, the hinge of the comparison (1.2.495) and of its Tor
and Ext forms (1.2.501, 1.2.502). That the uniqueness is now
also proved in the book's form, as an equivalence of
categories (1.2.1017), is a further claim at its own scroll.

(iv) **1.2.1019 (the minimal globalization, the book's form) →
1.2.985 (the four canonical globalizations)** — a construction
against the chain whose small end carries its name. 1019
builds the completion through the conjugate dual module —
V^min the completion whose conjugate dual recovers V, its
K-finite vectors the double conjugate dual — right exact, and
carries the record of the book's own argument ('rather
convoluted', 'misprints in unfortunate places', Q409; the
exposition's elementary rebuild at the book's pp. 91–93). 985
builds nothing: the nested chain of an irreducible module's
completions (V^omega, V^infty, a Hilbert globalization,
V^-infty, V^-omega), each depending only on the infinitesimal
equivalence class, and the forms clause of Theorem 1.5 — forms
extend to V^omega and V^infty and, unless finite-dimensional,
to neither V^-infty nor V^-omega — the fact the unitarity
problem (1.2.986) is organized around. The chain's end is
characterized by place and by the forms' reach; the book's
functor by construction and exactness.

(v) **1.2.1022 (moderate growth and the category HF^mod(G)) →
1.2.496 (the Casselman-Wallach representation)** — the
condition and the category against the class defined through
them. 1022 states the estimate itself (||π(g)xv|| bounded by
C||g||^d|v| across G) and names HF^mod(G) the smallest
analytic category in which the Harish-Chandra modules can be
completed — the category the book's equivalence (1.2.1017) is
stated over, and the seminorm content Paper 082 cites the book
for. 496 is a class with a determination claim: the
representation is the globalization (1.2.500) of its own
Harish-Chandra module (1.2.499), analytic and algebraic objects
determining each other, and it is the universe π ranges over
in 1.2.495, 1.2.501, 1.2.502 and 1.2.504. An object of
HF^mod(G) is not by that standing alone the globalization of
its own module.

## Splits and retirements

Splits: none among the eighteen new concepts. 1009's two
globalizations are two functors, a pair filed as one frame
because the remark sets them side by side; 1018's maximal and
1019's minimal globalization are a dual pair, left exact
against right exact, joined by their agreement at 1.2.1020
(goodness) as 992/995 were joined by Serre duality at Pass
#47; 1024 and 1025 are two chapters' records, each holding its
own contents and, at 1025, its own defect. The declined split
of 1.2.884 was re-weighed: its text is unchanged since Paper
077 and Papers 090–091 touch nothing in it — stands declined,
no new evidence. Retired: none.

## Areas audit

Read from the entering snapshot's bytes, all current; no area
edit was needed beyond the path entry: 1.5.3 carries the
registry at 2,333 with the full split; 1.5.4's standoff
companions stand "and so on to 109.3.1" — 108 of them; 1.5.6
carries 489 named researchers, 99 checks; 1.5.2 carries
Chapter 109's two machines; the tally scroll 1.6.5 stands at
Paper 091 (2,333 entries; 1,025 concepts over 381 foundations;
machines 351 held [314 stated, 37 inferred]; 461 researchers
across the 91 papers).

## Integration

Two anchored edits, mirroring Pass #47's integrate script; the
builder's sha256 asserted at the script's head against the
entry hash (03253ac6…) and re-verified immediately before the
build against the post-integrate hash (002aed1c…). E1: the
record inserted at the head of 1.1.5 (anchor "- Pass #47
(2026-11-25; standalone / pass — no taking-in;", count 1).
E2: the path entry replacing the standing NEXT block written
at Paper 091's filing (anchor read from the builder's bytes;
count 1). The script's assertions on this pass's texts were
taken from the texts' own written bytes, and the script ran
clean on its first execution — no refused assertion this pass.
Build: 2,333 scrolls, 5,523,794 bytes, sha256
2cc9b4a707b7e79fd8b4472f71b3d54f05a58e0e6e392b75e35d36b2118916a7.
Scroll diff before → after: exactly two scrolls changed —
1.1.5 (+10,238 chars) and 1.5.5 (+1,448 chars net) — no scroll
added, removed or renumbered. Paragraph rule: 16/16 checks
PASS (every weighing's marker, the splits and areas lines, the
next-trigger line, the path entry's head, nearest-pair naming
and new NEXT, the old NEXT's count 0, the log's newest-first
order, the operative NEXT the scroll's last).

## TLUF (the closing proof)

Run on ni-knight against the entering snapshot and the
restructured build, inputs hash-verified on the node
(11beda41… / 2cc9b4a7…), the binary invoked at
~/tluf-solver-build/target/release/tluf-solver:

- check (restructured): "counts: True 658 (stipulation 454,
  verified 204); False 2 (refuted 2); Unknown 1666 (attributed
  1511, open 81, synthesis 72, estimate 2); Fiction 7
  (construction 7)" — **verdict: ACCURATE; assumptions: none**.
- preserve (before → after): "diff: 0 additions, 0 legal
  transitions, 2333 unchanged" — **verdict: ACCURATE;
  assumptions: none**. The registry is identical on both sides;
  the pass changed the book's organization not at all, and the
  solver says so.

## Phextura (dual maintenance)

- convert.py run on the restructured build with the registry
  drawn from the entering snapshot (work/research-restructure48
  .phextura; source sha 2cc9b4a7…; conversion report work/
  conversion-report-restructure48.json).
- replay_restructure48.py written fresh for this pass (syncbase
  work/research-post091.phextura): **base sync 0 added / 0
  changed / 0 removed** — the shadow's live post-091 state is
  the post-091 conversion's Body entire. Transaction derived
  from the Body diff: **0 inserts / 2 replaces / 0 removes**
  (1.1.5 concept-map, 1.5.5 area); 0 keys minted; bibliography
  inserts 0; concepts after from log 1025; NI none (no filing).
  Compared against the direct conversion: **2,448 same /
  diff []**; 2,450 scrolls both sides.
- The shadow was advanced (research.phextura := the replay
  output) BEFORE the validating run, and validate.py was run
  against this pass's own conversion report: **GREEN** — 2,450
  scrolls (Body 2,333 / bib 108 / object table 1 / warrant 1 /
  supplements 2 / metadata 5); content accounted 2,333,
  content_bad []; char accounting exact (263,544 = 263,544);
  L1 refs 24,725, dangling 0; L2 refs 999, failed 0; object
  table 1,736 entries = 1,736 key lines; checksum declared =
  recomputed (fabf79113976b6e28120dd68cbc2efab); warrant edges
  stipulation 454 / citation 1,787 / measurement 2 /
  fiction-device 7, no bad targets.

## Mastery

Untouched — restructuring passes do not publish (rule 17). No
mastery write of any kind; push_file.py not used.

## Bookkeeping

The pass's note appended to the walk task 26.7.9/9.12.20/17.6.9
in tasks-source.json (71 notes now stand); tasks.phext rebuilt
and --check CURRENT (sha256
f9250d203b23eb1a951c72d51c6c2429d4a170766cacaa6f09031d4d863dee4d).
The queue is untouched (624 lines). Working files in
~/workspace/thirst-quest/restructure-48/: before.phext,
after.phext, builder.pre48.py, extract_registry_r48.py,
registry.json, RegistryData.lean, extract_scrolls.py, census
files (nb1–nb2, held_band, held_nb, record_path, areas),
texts/, integrate_restructure48.py, verify_paragraphs.py +
paragraph_verification.txt, run_tluf.sh + tluf_run.txt,
validate_run.txt, this distillation. The phextura replay script
stands at ~/workspace/research-tracker/phextura/
replay_restructure48.py with its outputs in that tree's work/.

## Cost profile

Candidates weighed on the record: 5. Candidates considered but
not weighed: 16 (each with its ground above). Evidence read per
candidate: both scrolls entire, from the built phext's bytes —
the census covered the 18 newest concepts, the 7-scroll held
band, the triangle's comparison concepts, the chain and its
canonicity, the four area scrolls, the tally, the path and the
concept map. Scrolls changed: 2. External fetches: 0. Steps:
entry verification (snapshot + builder reproduction +
extraction) → census → weighings → texts → integrate (clean on
first run) → build → scroll diff → paragraph rule → TLUF →
conversion → replay → shadow advance → validation →
bookkeeping → this distillation — ~15 step-groups.

## What surprised me

The nearest pair is two filings of a single theorem that
disagree about what the theorem *is*. At 1.2.1008 the
comparison at a minimal parabolic is a statement about a
completion — the homology of M against the homology of its
smooth globalization — while at 1.2.947 the same-named theorem
is the statement that no completion is needed at all: the
homology of V_K itself, uncompleted, already equals the
homology of V, with a dual cohomological form the first filing
nowhere carries. The queue's order filed the globalization
form second and the no-completion form first, so the book held
the stronger-looking statement for six chapters before the
weaker-looking one arrived carrying the proof-state record
(1.2.1016) that explains why the field needed both. And
second, a quieter thing: the pass's only refused instrument
was the first extraction, run from the predecessor pass's
copied script — it stopped at concept 1008 because its source
branches ended at Paper 089. The live extractor, updated by
the very leg whose filing triggered this pass, already carried
the new hash. The record of the walk and the tools of the walk
had both moved; only my copy was stale.
