# Paper 051 — distillation

Max Tegmark, "Defining the mathematical family tree with a
minimal programming language" (tegmark.org/mathtree/
mathtree.pdf, last updated 2026-11-23), the companion paper
to the Math Tree Explorer. A Will-posted taking-in (bare
atlas link, MOAT chat, 2026-11-24 19:57 CST; task
30.6.7/7.7.10/7.6.10), sequenced to file immediately after
Paper 050 closed; the reference walk paused for it and
resumes as leg 13. Filed as Chapter 69 under Will's ruling
for the taking-in (2026-11-24): "we do not wish to observe
presentations — we do not care about human legibility —
crumble math to first strings." The filing's object is the
MLISP string corpus; the legible tree is carried as one
concept (1.2.696), the derived view.

## Held material (~/workspace/thirst-quest/p051/)

- mathtree.pdf — 984,766 B, sha256
  a8e0885ae7cc9a58a5e7ad2a9ceb25799ca5f54d27637f9ad99fc950b77d2c37;
  read entire (1,771 lines of extracted text, paper.txt).
- mlisp.py (3,974 B), mlisp7.py (5,325 B), mlisp.c
  (11,377 B; compiled to mlisp_c, 21,392 B) — the site's
  reference implementations, executed.
- Site data: mathtree_index.html, data.js (30,892 B),
  models_src.js (189,921 B), atlas_src.js (387,981 B),
  families_src.js, families_auto.js, genealogy_src.js.
- Fetch/search tally: 13 fetches (PDF, 3 implementations,
  2 GitHub API calls — the recursive-tree call truncated
  at the helper's ~4000-char limit and was abandoned as a
  counting route — index page, 6 data files) + 2
  author-check web searches = 15 network operations,
  single-threaded, ≥3 s apart.

## The filing

- CLUSTER AX FOUNDED — "first strings: mathematics as
  strings that run" (69.2.2). AK held apart, weighed
  closest (formats carry content without interpreting it;
  these strings are run, and the content exists only in
  the running — the format is the machine). AS held apart
  (an anatomy is read; a ladder is climbed, and its rungs
  execute; SciNet's taxonomy is its object, this corpus's
  taxonomy is its derived view). AW held apart (the survey
  describes a territory it does not contain; this corpus's
  records contain the territory itself). AO brushed only,
  by the Lean claims; the exile governs the brush.
- 14 concepts, 1.2.683–1.2.696: MLISP; the raw string;
  the nine commands; definition by prefix string; the
  arithmetic ladder; finite by table, infinite by
  program; the computational presentation; the structure
  as an equivalence class of presentations; the clone;
  the observer's ladder of equivalences; counting
  structures by canonical form; equivalence by
  saturation; mLISP's packing; the tree as a derived
  view.
- No foundation laid. One defined word coined: "first
  strings" (1.3.375), from Will's phrase in the ruling.
  Defined words 115 → 116.
- Axis judgment (69.1.1): NO axis event — definability,
  equivalence and counting claims; the frame-level
  material descends from the author's earlier
  mathematical-universe work and is carried as
  motivation. The string ground is a new country, not a
  new axis.
- NI = 14/696 = 0.0201 (phextura transaction log agrees
  exactly).
- State machines +2, both stated → 220 (189 stated, 31
  inferred): the MLISP evaluator; the clone-saturation
  machine.
- Questions Q238–Q241: the normal-form question; the
  group-order question (24–260); the counting question
  (the n=4 magma row); the self-interpreter question
  (the unprinted 195-character string).
- Restructure: NO pass fires (696 < 700; Paper 057 not
  reached). Next trigger unchanged: Paper 057 or 700
  concepts.

## House check (69.1.3, True/verified) — 69 checks, 69 exact

Script check_execution.py; run record check_run.txt.
- Both printed worked examples execute: successor 0ic on
  3 → 4; minus jibjbfid on (3,1) → 2.
- Full Table 3 ladder via mlisp.py -t: 28 arithmetic
  checks (+, *, ^, !, −, <, %, equality, divisibility,
  P, primality — prime(2,7,13)=1, prime(8)=0).
- Figure 3 raw strings by construction (incl. rational
  −2/3 = 0000ccc0000cccc).
- §2.3 integer ladder: Z-addition (2,0)+(0,3) via the
  tableau's helper strings A/R → standard form (0,1);
  Z-subtraction via S/R; mod-2 equivalence ∼ (3∼5, 4∼6
  true; 3≁4).
- Figure 5 isomorphism pair executes: f maps unary n to
  the independently constructed binary string for
  n ∈ {0,1,2,3,5,6}; g∘f = identity on all six.
- mLISP: docstring example 3+4=7; subtraction 7−2=5;
  primality in packed form.
- mlisp.c agrees with mlisp.py on 5 computations (C has
  no -t flag; Table 1 definitions inlined into the
  program string).
- All 17 Table 3 bodies byte-agree with mlisp.py's
  Table 1.
- Corpus counts: 88 structures VERIFIED exactly
  (MODELS_SRC enumerates precisely 88 entries); 65
  theories VERIFIED by count from data.js under the
  paper's own classification (75 nodes − 7 foundational
  concepts − Functions [foundational oval, Figure 1] −
  Triple Fields ["spec", a specific structure] −
  Quadruple Fields ["bad", inconsistent] = 65; a
  boxes-only count gives 66 — classification dependence
  stated as a caveat).
- Caveats at 69.1.4, no False filings: (1) the 34 formal
  systems / 14 formal languages counts are NOT countable
  from any held enumeration (the site's fs family names
  only 6 systems) — attributed; (2) the 43%-of-Mathlib
  claim and all Lean-verification claims attributed
  under the exile; (3) the 195-character self-interpreter
  attributed (program not printed); (4) Π's stated
  domain i ≥ 2 — at i=1 the string applies b to the atom
  and returns no value, consistent with the stated
  domain (boundary confirmation); (5) the 65 count's
  classification dependence; (6) the site's "~80×
  faster" C claim: house spot check on 7! measured
  C ≈ 0.82–0.95 ms/run vs Python ≈ 0.09–0.11 s incl.
  startup, ratio ~89–127× — same order, claim stands
  attributed.
- The script's first full run failed 3 of 69 — all three
  the script's own expectations (a binary-zero
  construction vs the tableau's 0 = "0"; a prime(1)
  assertion beyond the paper's stated domain; a
  reference-count pattern catching body citations and a
  wrapped citation inside entry [25]) — corrected
  against the held text and re-run clean, per the
  P048–P050 lesson. The final check_run.txt is the clean
  run; the failure history lives here and in the mastery
  entry.

## Author check #59 (69.1.6, True/verified)

NO EVIDENCE FOUND. Paper read entire and scanned: phext
0, phextura 0, Exocortex 0, Mirrorborn 0, CYOA 0, SBOR 0,
Bickford 0, scroll 0; "coordinate" ×1 = §3.5's ordinary
"coordinate systems". Built tracker scanned: "Tegmark"
occurs 0 times — new to the book. Twitter archive
(~/workspace/twitter-archive/, download of 2026-11-21):
tweets 0 occurrences; follower/following 0; likes exactly
1 — a third party's tweet Will liked listing level-scales
("Kegan 5 / Tegmark 4 / Kardashev 3 / Kübler-Ross 2 /
DEFCON 1") — the name as an item in someone else's list;
not contact, not uptake, no reference to the Math Tree or
MLISP. Web: 2 searches, no tie. Novelty by author —
Max Tegmark: True +1, False +0, Unknown +18, Fiction +0.
Researchers 242 → 243.

## Registry and proofs

- Registry after: 1,638 entries — True 572 (448
  stipulation, 124 verified), Unknown 1,057 (954
  attributed, 60 synthesis, 41 open, 2 estimate),
  False 2, Fiction 7. Concepts 696; foundations 374;
  defined words 116; machines 220 (189/31); researchers
  243; author checks 59; questions open at Q241. Oracle
  ledger ~75% (68–82), bookkeeping only.
- research.phext sha256
  179489986a61cd4d44c09eb8ac9e594cbddb762506e5190762a8109046710b02
  (1,638 scrolls, 3,577,125 B). Before-state snapshot:
  p051/before.phext, sha256 4ffe8824… (Paper 050 state,
  verified before copying). Drawing paragraph and
  Chapter 69 heading each grep-verified in the built
  phext, exactly once each. Phase A and Phase B registry
  extractions identical.
- Phase A note: the drawing paragraph's first build
  carried a mispredicted Unknown split (952 attributed /
  62 synthesis); the extractor's defaults assign both
  §2 scrolls to attributed (954/60). Caught at Phase A,
  corrected in edit_drawing51.txt, builder restored from
  build_research_phext.pre051.py and re-integrated
  before the final build. Totals were right from the
  first build.
- Process note: the pass's first integrate script was
  written from a remembered pattern and failed on its
  anchors (narrative title form; machines anchor); it
  was discarded and rewritten line for line against
  integrate_p050.py — the P047 lesson. The extractor
  evidence anchor likewise needed lengthening (the
  Lee-tweet phrase occurs in two entries).
- TLUF solver (ni-knight): check ACCURATE / assumptions:
  none; preserve ACCURATE / assumptions: none — 24
  additions, 0 transitions, 1,614 unchanged. Run record:
  tluf_run.txt. regen_section4.py was in the chain from
  the start (P045's lesson).
- Phextura: base sync clean (0/0/0); transaction 24
  inserts / 14 replaces / 0 removes; compared_diff [];
  NI from the transaction log = canonical 14/696 =
  0.0201; 17 keys minted, 1 bibliography insert;
  validate.py GREEN entire against this pass's own
  conversion report (content_bad [], char accounting
  exact at 176,172, L1 16,603 refs 0 dangling, L2 696
  refs 0 failed, checksum recomputed equal). Shadow
  advanced to sha256 8dc3ba41….
- Mastery entry 44: commit
  8fcbfccc75dca21dfabfe6efe281e774eb173d4b on
  wbic16/agi@exo (parent 5c225453, Paper 050's commit),
  remote bytes sha256-identical (eeac8a07…).
- Singular audit: residual 0 after admitting the pass's
  tokens (19 to singular-names.txt, 64 to
  singular-coined.txt, cayley counted among the names).
