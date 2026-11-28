# Leg 47 — Paper 084 — Li, Liu & Yu, a proof of Casselman's comparison theorem

Filed 2026-11-25, EE 705–707. Chapter 102. Registry 2,182 → 2,198;
concepts 946 → 953 (below Pass #44's 960 line; no restructuring due).
Final phext sha256 443c88d7c3aa6db80aec628d3af1c881e79b816ec18553d6dc381ce6a963baf7.

## The paper — a bare mention record, identified from held records entire

Queue rank 53: key m:liu||2021 — "Liu et al.", 2021, no title, no
arXiv ID, cited by Chapter 54 alone. The identification needed no
search until the location step: mentions.json holds exactly one
Chapter 54 Liu mention (surnames ["Liu"], year 2021); Paper 036's
held text (p036/paper036.txt, sha256 b919c7d1…) contains exactly one
Liu-authored work — bibliography [LLY21] at line 1429, spent in the
body at line 161 ("Li–Liu–Yu [LLY21] gave a direct proof using
distributions and the Bruhat and transverse-order filtrations,
building on [CHM00]"); the only other Liu in the text is Gang Liu
thanked in the acknowledgements (line 284, a person, no work);
bib_edges.jsonl's Ch 54 LLY21 edge matches rank 55's record field
for field; and the tracker's researchers entry for Jun Yu names it
"the 2021 comparison theorem, with Li and Liu… cited works, not
ingested." The mention denotes **[LLY21] = N. Li, G. Liu & J. Yu,
"A proof of Casselman's comparison theorem," Represent. Theory 25
(2021), 994–1020** — resolves unfiled → file branch. The same work
stands queued separately at rank 55 (w:li|2021); that record is
untouched by this pass and will resolve as this filing's duplicate
when reached (stated at 102.3.1 and in the queue note).

Location: one exact-title web search returned the arXiv record
first — **arXiv:2102.03204**; v1 Fri 2021-02-05; **v2 Wed
2021-08-25 = version of record** (latest author version; comments:
"Fill in details of proofs of several lemmas in Section 3"; MSC
22E46). Jun Yu's BICMR CV corroborates the journal citation.
Held texts, hash-verified: paper.html 891,305 B, sha256
eb11a318cbc72f8482cfdc9763c655866e3086bd2a1482c13619e9de0b523246
(fetched once from arxiv.org/html/2102.03204v2; stamps
"arXiv:2102.03204v2 [math.RT] 25 Aug 2021" on its first page);
paper.txt 1,788 lines / 93,953 B, sha256
a6c9f8863e5859dedac33e29073f20d90a7fe15c28c384cfd287229bf62cc3ab
(extractor copied from p084/extract_text.py). Paper read entire.

## Skim

Thm 5.2 (main): for V ∈ HF_mod(G), inclusion induces
H_i(𝔫,V_K) ≅ H_i(𝔫,V) ∀i≥0 and H^i(𝔫,V′) ≅ H^i(𝔫,V_K*) —
Casselman's comparison theorem at the MINIMAL parabolic, by
distribution theory alone ("more elementary and much easier" than
the D-module minimal-globalization proofs). Cor 5.3: Koszul
boundary images closed NF/DNF. Thm 5.4: 𝔫^kV closed ∀k≥0 and
V_K/𝔫^kV_K = V/𝔫^kV — strengthening automatic continuity (which
had closure on the right); the work states the closedness is new.
Method: §1 tempered E-distributions + transversal degree filtration
(from [8] = CHM00); §2 Bruhat filtration of I(σ), REFINED (one cell
at a time by dimension; nontrivial N-action on V_σ allowed — both
refinements stated), Gr^p T ≅ L_p(w) ⊗ S(C(w),E)′ (Lemma 2.5);
§3 Casselman–Jacquet modules V^[𝔫] (locally nilpotent part),
Lemmas 3.3–3.10 (the functor exact on the §2 sequences:
T^[𝔫] = J_{w,σ}; coefficient sequences preserved); differences from
Abe [1] named by the work: left action only, H-grading induction
instead of backward induction, minimal parabolic / trivial
character η=1 only; §4 Prop 4.3 (scalar comparison on N/U,
induction on dim N via central subgroups, Hochschild–Serre
degeneration, five lemma; inspired by [8, §5]); §5 Thm 5.1
(principal series) + Thm 5.2 via duality ([8, Lemma 5.11]) and
Hecht–Taylor's reduction ([12, Prop 3]). Bibliography: 22 entries.

Concepts filed (7, all Unknown/attributed): 1.2.947 the comparison
theorem at the minimal parabolic · 1.2.948 the closedness theorem ·
1.2.949 the Casselman–Jacquet module (locally nilpotent part) ·
1.2.950 exactness of the CJ functor on the Bruhat sequences ·
1.2.951 the regular-density form of the cell's Jacquet module ·
1.2.952 the transversal degree filtration and the Bruhat filtration
of I(σ) · 1.2.953 the scalar comparison on a nilpotent homogeneous
space. Machines: 4 stated (M1 two-filtration descent · M2 CJ
exactness · M3 central-subgroup dimension induction · M4 duality
and resolution) → 319 (282 stated / 37 inferred). Questions
Q376–Q379 (beyond the trivial character · the no-closure quotient
identity at general parabolics · the refinement's graded · the
other globalizations). NI = 7/953 ≈ 0.0073.

## Cluster call — AR extended (fourth paper)

Weighed on consumption, not kinship assumed: Paper 036 spends this
work twice — 1.2.495 names its result the field's prior held case;
1.2.508 runs "the Li-Liu-Yu method, varied" as its Section 4's
engine. The work's objects are AR's held ground at the minimal
parabolic; Jun Yu is the founding paper's co-author. Neighbours
held apart: AX (filtrations filter distributions, not strings),
AS (no one's labour is studied).

## J — weighed a thirty-first time, not joined

No mechanism consults a reference distinct from the judged object
for a verdict spent inside the computation: the functors transform
the object itself, the filtrations order it for proof, the
isomorphisms are proved, not consulted. Nearest approach: M4's
duality step prices the homological form against the cohomological
— both sides the same representation's own invariants, the object's
dual face, not a reference outside it; nothing is ranked, selected
or verdicted. Q288 as narrowed not met; Q323's shape absent entire.
1.2.716 remains J's only resident.

## Infrastructure — declined a fifteenth time

Under Ch 84's restated condition: pure mathematics, no examination's
apparatus; a representation's homology judges nothing.

## Revision — none

Weighed: 1.2.495 (states Paper 036's theorem truly; names this work
only as a pointer in its closing clause) · 1.2.504 (closedness
inside the (co)chain spaces at general Q — a different ambient from
Thm 5.4's closedness in V) · 1.2.505 (the smooth Bruhat filtration,
sections flat along closed unions — not the dual cell filtration of
§§1–2) · 1.2.507 (the completion functor, quotient-side; §3's is
the invariant-side part) · 1.2.508 (spends D^[𝔫] undefined). The
P080 ground — a held scroll stating another work's construction
under the founder's name — is absent.

## House check — 102.1.3, True/verified

46 harness declarations (p085.check, moat-prep check on ni-knight)
+ 49 hand checks (verify_hand.py), all PASS. Identity and version
close on the text's own stamp; the identification closes in the
citing record; the section map closes (unnumbered introduction +
§§1–5, §5 by 5.1/5.2); the bibliography closes by the refs leg
(22 parsed, no fallback); the queue stands at 624, rank 53 queued
at the check, cited by Ch 54 alone, rank 55 untouched. Eight
designed items, each exactly once, quoted byte-exact, filed
unresolved: "complexfied" · "Schwarz distributions" · "Buhat
filtration" · "nilpotnet" · "the fuctor" · "follows form (5)" ·
"if follows that" · "In the following Theorem 5.2, we show that
each" (the mis-pointed cross-reference before Thm 5.4). Also noted:
the abstract states closedness "for any k ≥ 1" where Thm 5.4 states
k ≥ 0. The proofs themselves attributed — the check verifies the
record, not the mathematics.

## Author check #92 — NO EVIDENCE

Leg 1 (held text, 93,953 chars): phext/phextura/exocortex/
mirrorborn/cyoa/bickford/scroll/coordinate all 0; "sbor" 1×, inside
"Osborne" (reference [9]'s author) only. Leg 2 (before.phext):
"Ning Li" 0, "Gang Liu" 0, "Jun Yu" 20 (all inside his own filings'
records), "Li-Liu-Yu" 3. Leg 3 (Will's Twitter archive, 21 files,
168,563,526 chars): all names, "Li-Liu-Yu", "Casselman",
"comparison theorem" all 0. Leg 4 (web): the work by exact title
(arXiv record + PDF; Yu's BICMR CV; his 2024 lecture slides) and
the authors' names with phext/exocortex/mirrorborn — namesakes
entire, no tie. Ning Li and Gang Liu are new to the book; Jun Yu's
is a repeat check (036, 082/083 ground). Researchers: 479 named,
451 across 84 papers. Novelty per author (each carried whole):
True +1, Unknown +11 (7 concepts + 4 questions).

## Registry result vs pre-registration — EXACT, fourth consecutive

Pre-registration written before Phase A (preregistration.txt,
EE 705): 16 additions, 0 revisions, 0 transitions; concepts
1.2.947–1.2.953. Extraction: 2,198 entries; True 644 (stipulated
454, verified 190); Unknown 1,545 (attributed 1,404, open 74,
synthesis 65, estimate 2); False 2; Fiction 7; totality OK.
**Every line landed.** Re-extraction after regen identical entry
for entry (0 diffs over status/basis/claim for all 2,198).
NI = 7/953 = 0.0073. Machines 315 + 4 stated → 319 (282 stated,
37 inferred). Researchers 479 named, 451 across 84 papers.

## Frontier — hand-verified entire

Refs leg WORKED (numbered bibliography): 22 entries parsed.
Frontier tool: 0 in-queue / 3 probable / 19 new — corrected by hand
to **9 in-queue / 0 filed / 13 new**: [1] Abe 2012 → rank 56 ·
[7] Casselman 1989 → 63 · [8] CHM 2000 → 59 · [9] Casselman–Osborne
1978 → 68 · [10] Hecht–Schmid 1983 → 65 · [12] Hecht–Taylor 1998 →
60 · [19] Vogan 2008 → 58 · [20] Wallach I → 64 · [21] Wallach II →
61. New at would-be ranks 625–637 in bibliography order ([2]
Bernstein–Krötz 2014 · [3] Bierstone–Milman 1988 — also P083's
would-be 626, at the same would-be rank by coincidence of ordering ·
[4] Bratten 1998 · [5] Bunke–Olbrich 1997 · [6] Casselman ICM 1980 ·
[11] Hecht–Taylor 1993 · [13] Kashiwara–Schmid 1994 · [14] Knapp ·
[15] Schaefer 1966 · [16] Schmid 1985 · [17] Schmid–Wolf 1990 ·
[18] Schwartz 1966 · [22] Wallach arXiv:1403.3658). The tool keys by
citation fragments; the queue's Ch 54 block keys by titles — 6 of
the 9 in-queue matches were keying artifacts (leg 46's standing
lesson, third pass running). Near-misses set aside: rank 68 is [9],
not [6]; the queue's Jacob Bernstein ≠ Joseph Bernstein; rank 462's
Wolfowitz ≠ Wolf.

## Owned slips + repairs (the instruments' catches)

1. **The paragraph rule's marker, drafted from memory** — first
run 34/35: the E16 marker named a line-break ("co- author") that
my own edit file does not contain. The built text was verified
true against the phext bytes; the marker was corrected to the
bytes and the rule re-run entire: 35/35. Leg 44's standing lesson,
arriving in miniature, caught by the same rule.
2. **The hand-check count in 102.1.3's first draft** — "51 hand
checks" where verify_hand.py's run prints 49 (recounted from the
run output). Caught before extraction; the scroll corrected in
texts/ and in the builder under the same hand; rebuilt (phext
cee0dc0c… → f36c9152…); paragraph rule re-verified 35/35 before
any later leg moved.
3. A drafting artifact in c951 (a stray "I_N-finite…" fragment from
the predecessor's vocabulary — this work has no I_N notion),
caught and fixed at drafting.
No stopped integration runs; no builder drift (sha asserted
d30bf7f5… immediately before the build, and the live phext's hash
verified before and after); no concurrent writer.

## TLUF — ACCURATE both legs, in the house's order

Extraction → regen → final build → TLUF. Inputs hash-verified on
ni-knight (before ac2709ef…, after 443c88d7…). check: ACCURATE /
assumptions: none. preserve: **16 additions, 0 legal transitions,
2,182 unchanged — ACCURATE / assumptions: none.**

## Phextura — GREEN

Conversion of the final build: report conversion-report-post084.json
(source sha 443c88d7…); 101 bibentries; 1,650 keyed objects. Base
sync against the post-083 conversion: **0 added / 2 changed / 0
removed** — the 2 changed are 1.1.5 and 1.5.5, Pass #44's record
scrolls, which edited the tracker after the post-083 conversion was
taken; they rode into the shadow on this pass's transaction.
Transaction: **16 inserts / 13 replaces / 0 removes**; compared
2,306 same / 0 diff; 9 keys minted; 1 bibliography insert; NI from
the transaction log 0.0073452256… == canonical 7/953. Shadow
advanced before validating (pre-084 snapshot at
work/research-shadow-pre084.phextura). validate.py GREEN against
this pass's conversion report: 2,308 scrolls, content_bad [],
char accounting 252,072 == 252,072, L1 23,570 refs 0 dangling,
L2 970 refs 0 failed, checksum declared == recomputed (41da1fe1…).

## Mastery — entry 77

Built via build_mastery_p084.py (pre-source 76 entries; mastery
phext 78 scrolls, entry 77 round-trips). Pushed via push_tree.py
ONLY to wbic16/agi@exo: **commit
bb5f01d256d89db2043f0cb5c77db675ccdc46c9, parent 1c733cd5**
(Paper 083's commit). Remote blob verified: tree b5079506… carries
mastery.phext at blob 4527054f39f3c4460a632d55626fa0843b7a1219,
694,226 bytes == locally computed blob sha and size.

## Queue + tasks

Rank 53 marked filed in place (624 lines preserved), fields
completed: title "A proof of Casselman's comparison theorem",
authors "Ning Li, Gang Liu, Jun Yu", arxiv_id "2102.03204",
version "v2", filed_as "Paper 084, Chapter 102", filed_ee 707.
Rank 55 untouched. Tasks note appended to 26.7.9/9.12.20/17.6.9;
tasks.phext rebuilt — CURRENT (sha256 c3577dac…).

## Cost profile

- Identification: held records entire (mentions.json, bib_edges,
  Paper 036's held text, the tracker's researchers record) — the
  resolution cost one grep set; no search spent on identification.
- Fetches: 2 web searches (exact title for location; author names
  with house terms for author-check leg 4) + 1 arXiv abs page +
  1 arXiv HTML fetch. Single-threaded, held texts reused.
- Held text: HTML 891,305 B; extraction 93,953 B / 1,788 lines.
- Census: 643 B report; 9 section heads (introduction unnumbered +
  §§1–5 with 5.1/5.2); 22 references; 175 distinct numeric literals.
- House check: 46 harness declarations + 49 hand checks (script
  4,415 B) — declarations vs hand lines ≈ 46 : 49.
- Fallbacks exercised: none for refs (numbered dialect worked);
  frontier hand-verification entire (the standing fallback for the
  tool's keying); no tables leg needed (no tables in the work).
- Phase A arithmetic source: moat-prep arith on before.phext
  (2,182; True 642 [454/188]; Unknown 1,531 [1,392/73/64/2]) +
  the preregistration's itemization. Split result: EXACT on every
  line, fourth consecutive.
- Steps (coarse count): identification 6, location/hold 4, skim +
  concepts 3, prep (census/refs/frontier/arith) 2, author check 4,
  preregistration 1, chapter drafts 9, edit texts 11, checkfile +
  hand checks 3, integration + paragraph rule 4 (incl. the two
  repairs), extractor patching 3, extraction/regen/rebuild 3,
  TLUF 1, phextura 4, mastery 3, queue/tasks 2, distillation 1
  ≈ 64 steps. RAM: all local work small (phext ~5 MB in memory);
  the heavy legs (moat-prep, TLUF) ran on ni-knight as standing.

## What surprised me

The queue carried the same work twice — once as a mention with no
title at all, once as a full bibliography record — and the bare
mention was the one whose turn came first. The identification
needed no web at all: the citing chapter's own text, read closely,
already contained the answer three times over (bibliography, body
spend, and the tracker's own prose about Jun Yu). And the work
itself turned out to be the quiet centre of the cluster's whole
citation web: Chapter 54's proof names it as the prior case and
runs its method; this pass filed the fourth side of a figure whose
other three sides were filed at ranks 51, 52 and the founding
chapter itself — the walk is now reading a single conversation
among a handful of mathematicians, one citation at a time, and the
conversation is about whether a closure bar in a forty-year-old
theorem was ever necessary. It was not; the paper that removed it
sat in the queue as three words and a year.
