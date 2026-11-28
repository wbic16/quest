# Paper 103 — distillation (leg 70)

**Paper:** Cogentic (no human byline), "Breaking the Square-Root
Barrier for the Log-Rank Conjecture", cogentic_research_papers/
logrank_conjecture (google-research/google-research, tree at
commit 4a7bc8ab0bc7), posted 2026-11-25. paper.pdf 823,350 bytes,
37 pages, sha256 9c941a918c…; fetched once from the tree and
reused for every leg. **Intake:** Will-directed test-filing —
Will chose the paper from the Cogentic directory assessment in
the MOAT chat (2026-11-25 22:48 CST) to be filed end to end, the
filing itself the grade. No blind seal, NO queue rank; the queue
is untouched by this leg. **Filed as Chapter 121, founding
cluster BA.** EE 814 (pre-registration, by formula) – EE 816.

## The work

A claimed proof that D^cc(M) ≤ C′ r^{1/2−ε} for every Boolean
matrix of real rank r, with ε = 5×10^{−6}, C = 2^{38},
C′ = 750 C printed in Theorem 1.1 — past Lovett's O(√r log r)
(JACM 2016) and Sudakov–Tomon's O(√r) (2023/2025), toward the
Lovász–Saks conjecture (1988). Architecture: §1.2 shows
degree-1 methods cap at √r (AM–GM on linear tilts; the biased
Rademacher matrix A_Rad is KL-stable at scale √r while meeting
every degree-1 hypothesis except Booleanity). §2 builds the
distributional SVD, the square-root Bregman remainder (Lemma
2.1) and the consequences of one-sided KL stability (Lemma
2.3). §3.1 reduces Theorem 1.1 to Theorem 3.1 (nonexistence of
biased KL-stable sign matrices) via box-constrained biasing
(Lemma 3.3), a potential-minimizing equilibrium, and Gaussian
hyperplane rounding (Lemma 3.2). §3.2's Boolean cubic identity
(3.3) converts S² = 1 into quadratic structure through
third-moment matrices. §4 regularizes the bulk (level-1
Efron–Stein, Lemma 4.1; thinned Bernoulli couplings, Lemma
4.2; Prop 4.3 removes r^{1−Ω(ε)} directions, survivors
sub-exponential at ψ = r^{1/8+O(ε)}). §5 extracts a
variance-weighted map whose hollow quadratic slices carry
energy ≥ r^{−O(ε)} (Prop 5.3; Lemmas 5.1, 5.2). §6 annihilates
the same energy to ≤ r^{−3400ε} with the degree-2 Gaussian tilt
(Prop 6.3; Pisier via Lemma 6.1; quadratic-chaos cumulants,
Lemma 6.2) — the collision proves Theorem 3.1. Appendix A
proves the classical estimates and the explicit
Nisan–Wigderson constant (Prop A.3: 750 C0).

## The filing

- 12 concepts, 1.2.1120–1.2.1131, all attributed: the log-rank
  conjecture; deterministic communication complexity and the
  partition number; monochromatic rectangle density; the
  square-root barrier; the Rademacher stability example;
  biased KL-stable sign matrices; one-sided KL stability; the
  distributional trace norm and square-root Bregman
  regularity; the Boolean cubic identity; bulk singular-vector
  regularization; hollow quadratic slices; the degree-2
  Gaussian tilt.
- No foundation (the country's level-zero notions file inside
  1.2.1120–1.2.1122). Q467–Q471 opened. 2 machines STATED
  (deterministic protocol tree; variational equilibrium
  construction) → machines 372 (335 stated / 37 inferred).
- **Cluster BA FOUNDED** — communication against rank, the
  book's first communication-complexity country; the entering
  book held zero standings for every term of the field. AR,
  F, AT, AW weighed and held apart at 121.2.2.
- **J declined, 50th weighing** (no reference consulted for a
  verdict spent inside a computation; the harness's verifiers
  belong to the producing apparatus, not this work's
  construction; Q323's shape not met). **Infrastructure
  founding declined, 34th**, under Ch 84's condition (the
  candidate: the Cogentic harness itself — a companion
  paper's subject, not this filing's).
- Revisions: none weighed — no held concept touched.
- Author check #111: **NO EVIDENCE** — the work has no human
  byline; the check ran on its constitution. Cogentic and all
  seven harness builders (Cai, Gupta, Jiang, Liaw, Mehta,
  Velegkas, Wang) at 0 standings in the entering book; the
  author enters as Cogentic, the book's first machine author,
  vector drawn at this filing (True +2, Unknown +19).
  Researchers: 509 named, six companies, one machine author;
  482 across 103 papers (tally basis), 480 (1.5.6 basis) —
  the Pass #52 divergence of two carried, not repaired.
- Frontier (19 bibliography entries; refs leg yielded all 19
  outright on the numbered dialect; frontier tool 0/0/19 with
  queue-relative ranks 625–643; hand-verified entire): **19
  new at would-be ranks 996–1014** on the book's pool basis;
  none filed, none in-queue, none pool-standing. Pool: 995 →
  1,014.

## The house check (the test)

- 27 harness declarations (moat-prep check) + 52 hand
  assertions, **all PASS**.
- Citations: Lovett [11] and Sudakov–Tomon [16] verified on
  the open record, each stating what the proof spends it as.
  The other 17 are the classical record, extracted entire and
  consistent as printed.
- Arithmetic recomputed and closing: Prop A.3's chain
  (geometric sum 144.1 < 145; 5 × 150 = 750 = C′/C); the
  low-rank closure (need ≈ 2^{37.29} < C = 2^{38}, slack
  1.63); §3.1's bias-ceiling term (480·e^{−12} ≈ 0.0029,
  inside the 3.52→3.6 slack); (3.1)'s chain (e^{20} > 2^{28});
  §1.2's AM–GM cap.
- The crossover (the house's own computation): the bound
  beats Lovett's √r log2 r from ln r ≈ 3.50×10^6; at R0 it is
  4.25×10^5 · √r; parity with the bare √r curve only at
  ln r ≈ 6.59×10^6 (= ln C′/ε exactly).
- **Not checked, stated plainly at 121.1.3:** the §§4–6 lemma
  chains entire (Q470). One internal mismatch found at a
  checkable location — Lemma 3.4(3)'s stated E^Y bounds vs
  the bounds its own proof derives — filed as Q467, not a
  False; the one downstream use traced (Prop 5.3) spends the
  weaker derived form.
- Filing rule applied: no claim of the paper files above
  Unknown/attributed on the house's say-so. The announced
  Lean 4 formalization is unreleased in anything held and,
  under the 2026-11-24 exile ruling, weightless here in any
  case (Q469).

## Checks and legs

- Pre-registered split landed **EXACT (12th consecutive)**:
  registry 2,527 → **2,548**; True 681 → **683** (455
  stipulated / 228 verified); Unknown 1,837 → **1,856**
  (attributed 1,677 / open 93 / synthesis 84 / estimate 2);
  False 2; Fiction 7. NI = 12/1131 = 0.0106.
- **TRIGGER CROSSED: concepts 1,119 → 1,131; the first
  concept (1.2.1120) crosses the 1,120 line Pass #52 set.
  Restructuring Pass #53 stands due; this filing does not
  run it.**
- Builder: be5c1fa9… (entering, verified immediately before
  integration) → integrate 37bf72d8… → post-regen ed860484….
  Live phext: 1a9e8770… → **b63a1628…**. Paragraph rule: 22/22
  markers exactly once (E17's first marker string also occurs
  in the tally scroll — verified by its drawing-specific
  marker, count 1; the tally's own marker count 1).
- TLUF (ni-knight): check ACCURATE; preserve ACCURATE — 21
  additions, 0 transitions, 2,527 unchanged; assumptions:
  none.
- Phextura: conversion of the final build (source sha
  b63a1628…); replay base-sync **0 added / 0 changed / 0
  removed** (the entering shadow was exactly the post-102
  conversion — cleaner than Paper 102's 2-changed);
  transaction 21 inserts / 12 replaces / 0 removes;
  compared_diff []; NI from log == canonical (12/1131).
  Shadow advanced BEFORE validation; validate.py against
  THIS pass's conversion report: **GREEN** (content_bad [],
  char accounting ok, 0 dangling, 0 failed, checksum ok).
- Mastery entry 96 via push_tree.py ONLY: wbic16/agi@exo
  commit **e032c755** (parent 4bb2045f, the P102 commit);
  remote tree's mastery.phext blob b2fb6582… == locally
  computed blob sha; entry 96 asserted on the blob's bytes
  (the API helper truncates blob-content fetches at ~4,000
  chars, so the content leg rests on the sha equality).
- Tasks note appended to 26.7.9/9.12.20/17.6.9; tasks.phext
  rebuilt to CURRENT (sha 920b4b63…).

## Owned items

- Three integrate attempts stopped on anchor asserts before
  any write (builder untouched each time, hash re-verified):
  (1) E2 — the source-index entry's live form carries no
  leading blank line (regen normalization); re-anchored on
  the live bytes. (2) E7 — the tally tail phrase stands
  one-line in the file, not wrapped as drafted. (3) E11 —
  the mirror's span-partition construction excludes its own
  separator; the span method was used, head preserved
  byte-exact. (4) E18/E19 — the live builder's tuples are
  2-element (kind, text) with kinds read from Chapter 120's
  entries (1.1 chapter, 2.1/3.1 section), not the 3-element
  form the predecessor's script shows — the brief's warning,
  caught by the count assert before any build ran on it.
- The hand check's first 'R0 def' assertion failed on a
  normalization of my own making; the held extraction splits
  the superscript (R0 := ⌈e4×10 ⌉), and the assertion was
  rewritten on the held fragment plus the README's plain
  form. 52/52 on the re-run.

## Cost profile

Fetches: the GitHub tree page + directory page + the PDF
(one fetch each, ≥3 s apart, held and reused) + 2 web
searches (Sudakov–Tomon verification; the log-rank
reference page corroborating Lovett) — the citation leg of
the house check. Held text: paper.pdf 823,350 B; paper.txt
221,403 B (2,975 lines); subdir README 1,841 B. Census: 45
lines / 2,579 B (section map thin — two-column dialect; §§
read by hand entire). Declarations: 27 harness + 52 hand
assertions, all PASS. Fallbacks exercised: section map →
hand reading; frontier numbering → hand correction to the
pool basis (the tool's ranks are queue-relative); §§4–5
read via statements and headers where the extraction
garbles displays. Phase A arithmetic source: moat-prep
arith on before.phext (entering state confirmed exact) +
the pre-registered split itemized per scroll from the
classifier's bytes; result EXACT. Steps: ~20 major legs
(charter + mirror read, snapshot, fetch, paper read entire,
prep, checks, pre-registration, drafts, integrate (4
attempts, 3 stopped on asserts), builds, paragraph rule,
extraction, regen, final build + install, TLUF, phextura
convert/replay/validate, mastery, tasks note,
distillation).

## What surprised the pass

The base-sync came back 0/0/0. Paper 102's replay found two
of Pass #52's scrolls standing changed in the shadow against
its entering conversion; this pass expected the same weather
and found none — the shadow and the conversion agree entire,
for the first time in the recent run of passes. The
dual-maintenance discipline is, measurably, converging.

Second: the barrier turned out to be a statement about
instruments, and the paper says so itself — Lovett's and
Sudakov–Tomon's methods are capped not by the problem but by
the degree of the test functions they probe with, and the
Rademacher example is the receipt. The escape spends the one
hypothesis the probes never read. It is the same shape this
tracker keeps meeting in other countries, stated this time
as a theorem about the field's own tools.

Third: the constants. C′ = 750·2^{38} is printed in the
theorem, not hidden — and the improvement it buys is real
only past rank e^{3.5×10^6} against Lovett and
e^{6.6×10^6} against the bare √r curve. The paper breaks
the barrier the way a glacier crosses a border: the
exponent moves, and nothing anyone can exhibit is touched.
The filing holds both halves of that sentence at once,
which is what the two-layer chapter is for.
