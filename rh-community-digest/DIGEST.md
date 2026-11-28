# Digest: leanprover-community/riemann-hypothesis + the Riemann proof atlas

Task 20.7.9/9.7.12/8.6.7 · Compiled 2026-11-21 (CST) · Clone on ni-knight at `~/riemann-hypothesis`
Method: clone + text-level census on ni-knight (no build attempted); repo documents read first-hand;
atlas data files fetched from the live site. **House-verified** = measured/read by us. **Attributed** = the repo's or the atlas's own claim, not independently checked by us.

---

## 1. What the repo actually is (house-verified)

Will's remark was precise in a way the repo name hides: this is **not** a from-scratch community
formalization of RH. It is, created 2026-11-20 (GitHub API: *"Independent Comparator setup for the
Lean formalization of the Riemann Hypothesis (Alpöge, 2026-11-20)"*):

1. **A byte-exact mirror of the Alpöge submission.** First commit `40e56bab` is the archive's
   `lean/` directory exactly as published. The joined archive sha256 in their notes,
   `9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc`, is **identical to the
   sha256 the house recorded for the Paper 032 artifact** — the community effort and our running
   hub build are verifying *the same bytes*. CI even runs a `mirror` job that re-downloads the
   archive and compares it against `40e56bab` byte for byte.
2. **A Comparator harness** (leanprover/comparator): `src/Challenge.lean` states the five
   theorems in a file importing only Mathlib; `comparator.json` sets
   `permitted_axioms = [propext, Quot.sound, Classical.choice]` — **exactly the house's
   step-up criterion for concept 1.2.460** — and names two external kernels:
   `leanchecker-paranoid` and `nanoda`.
3. **A public build cache** (Lake cache service + a published olean archive) that lets anyone
   restore the compiled modules instead of compiling them (§5).
4. **A cleanup campaign**: merged PRs (Kim Morrison merging; contributors incl. Jinho Noh,
   agulerman, Antimatter543, Hang Lu Su) narrowing imports and deleting dead modules.

**HEAD at clone:** `f1f6d65420dbbf36d6cfdac1af8d79511a855a5b` on `main`
(2026-11-22 14:33 +1100, merge of PR #65). Repo is two days old and moving fast (90 forks).

### Census (house-verified, current HEAD)

| | Value |
|---|---|
| Working tree | 1.9 GB (incl. .git) |
| Files total | 164,528 |
| `.lean` files, repo-wide | 164,471 |
| `.lean` files under `src/` | 164,464 |
| Lines of Lean under `src/` | 16,571,342 |
| Toolchain pin | `leanprover/lean4:v4.33.1` |
| Mathlib pin | `0df444a360eaa60ab8c11dca51a86af692955474` (tag v4.33.1) — **same pin as the P032 artifact census** |

Original submission (repo's `verification/NOTES.md`, attributed but internally consistent):
175,187 `.lean` files, 1,030,531,854 bytes of source, 17,374,215 lines, 818,755
theorem/lemma declarations. Cleanup PRs #8/#45/#57 have since removed 10,724 files and edited 18.
Per-library (original): Development 141,928 files / 12.23M lines; Formalism 18,254 / 3.20M;
GroundTheory 8,507; ReciprocityTheory 3,845; CompanionTheory 2,027; the rest small.
Current tree (house count): Development 131,244; Formalism 18,248; GroundTheory 8,499;
ReciprocityTheory 3,844; CompanionTheory 2,027; PositivityTheory 426; Lemmata 167.

Note the toolchain: the submission pins **Lean v4.33.1**, not the v4.35.0 stock on ni-knight —
a build here needs the pinned toolchain fetched via elan (a separate placement decision).

## 2. Theorem inventory (house-verified from `src/Main.lean`, `src/Challenge.lean`)

Five endpoint theorems, identical names/statements on both sides:

| Theorem | Statement (Mathlib-anchored) | Proof term in `Main.lean` |
|---|---|---|
| `riemannHypothesis` | Mathlib's `RiemannHypothesis` | `rhOfAll` |
| `riemannZeta_eq_zero_re` | `RiemannZetaZerosOnLine` (zeros ≠ −2(n+1), ≠ 1 have Re = 1/2) | `rhOfAll` |
| `LFunction_ne_zero_of_half_lt_re` | `DirichletLNonvanishingRightOfHalf` (L(χ,s) ≠ 0 for Re s > 1/2, all moduli/characters, exc. trivial χ at s = 1) | `allChi` |
| `LFunction_eq_zero_re` | `DirichletLZerosOnLine` (strip zeros on the line) | `claimAll.2.1` |
| `LFunction_eq_zero_re_of_isPrimitive` | `PrimitiveDirichletLZerosOnLine` | `critAll` |

`rhOfAll := Formalism.VW.rh_of_every allChi` (in `Supplements/Kernels/MainTheorems.lean`):
the standard functional-equation step from the half-plane nonvanishing theorem `allChi`
to RH — the mathematical content lives below `allChi` (see the atlas, §4).
The four non-Mathlib statement types are defined in `Statements.lean` in terms of Mathlib's
`riemannZeta` and `DirichletCharacter.LFunction` — consistent with the house's P032 finding
that the statements elaborate to the genuine RH/GRH statements.

## 3. Proof state — measured, not assumed

**House-verified (current HEAD, whole-tree text scan):**
- `sorry`: exactly **5**, all in `src/Challenge.lean` — the challenge side, where a `sorry`
  is the design (the challenge is the statement to be matched, exported before any
  submission code is compiled).
- `admit`: **0**. Axiom declarations (`^axiom`): **0**.

**Attributed (repo's `verification/NOTES.md` static scan of the original 175,187 files):**
no `axiom`, `sorry`, `admit`, `native_decide`, `implemented_by`, `extern`, `unsafe`, `opaque`,
`debug.*` or `skipKernelTC` anywhere in the submission; no file/process/environment access.
Caveats the checkers themselves record: the submission's metaprogramming includes two tactics
(`kexactB`, `kcopy`) that assign terms to goals *without elaborator type-checking* — sound,
because the kernel re-checks every declaration, and precisely why independent kernels matter.

**Independent judging status (attributed, repo NOTES "Results"):**
- **The repo's own Comparator run had not finished at HEAD** — "The build is in progress.
  Comparator's output will be added to this folder." On their machine (48 cores, 503 GB RAM)
  the build alone is estimated at 7–10 hours.
- Two independent external builds (Andrew Sutherland; ishaan2006) produced solution exports of
  identical size and sha256: **61,570,595,788 bytes, sha256 `5ea74b91…`** — the export is
  reproducible even though per-file `.olean` hashes are path-dependent (a documented
  Lean 4.33.1 `lintLogExt` quirk; `Main.olean` itself is path-independent and identical).
- Kernel-version caveat (NOTES, attributed): Lean 4.33.1 does **not** include the 4.34.1
  runtime fixes (#15241/#15289) that "could potentially be turned into a proof of `False`…
  with deliberately constructed input" — so a pass by the 4.33.1 kernel alone is treated as
  limited evidence; judging is done by **Lean 4.36.0 + nanoda + leanchecker-paranoid**.
  con-leche/con-ron reject this export for an unrelated structural reason (a mutual
  inductive with a reflexive member) and lean4lean-4.36 rejects all 4.33.1 exports
  (`Decidable` was redefined) — neither is evidence about the proof.

**The live scientific dispute (external, attributed — not house-verified):**
Jenny Lorraine Nielsen's "invalidity" critique, reported 2026-11-21: the geometry predicate
the proof routes through is allegedly the vacuous one. House-verified kernel of fact: the
definition exists verbatim in the current tree —
`def anyGeometry : GeoP := fun _ _ _ => True` at
`src/Development/AbelianVarietyTheory/Definitions/AutomorphicMembership/OverIx.lean:19`,
six lines below the real predicate `geoOf`; `anyGeometry` is mentioned in 23 files,
`geoOf` in 12. **Whether the five endpoints' declaration cone actually depends on
`anyGeometry`** (rather than merely coexisting with it) is *not* established by anyone's
grep — it is a declaration-level dependency question, and it is exactly the question the
atlas's witness chains (§4) are built to answer. Kernel acceptance cannot settle it:
a kernel certifies that the stated theorems follow, not that every internal definition
means what its name suggests. This is the sharpest open item in the whole RH file.

## 4. The atlas (all claims attributed to the atlas and its coverage)

**What it is:** Bartosz Naskręcki's *Riemann proof atlas*
(https://nasqret.github.io/riemann-proof-atlas/), an interactive map of the Alpöge proof,
built with AI assistance by reading the Lean code (per the video walkthrough's description;
"not the author's own exposition… the second half has not been refereed by specialists").

**What it maps (house-verified from its data files):**
- All **818,755 declarations** of the submission, each placed on an arXiv paper-map embedding
  and attributed to a topic category (largest placed: math.AC 145,683; math.NT 135,986;
  math.RA 93,066; 288,453 declarations "unresolved/unplaced"). Every declaration links back
  to its source line **in the community repo, pinned at the original commit `40e56bab`**
  (`sourcePin` in its index) — so yes, the atlas references the community repo directly and
  pervasively; it references the Alpöge artifact *through* that mirror, and it does not
  reference the house's build at all.
- **Witness chains**: for a selected declaration, the predecessor chain back to one of the
  five endpoint theorems — declaration-level provenance, the instrument §3's dispute needs.
- **A reading project**: a 109-node / 113-edge reading graph with verbatim Lean witnesses
  per edge, organized into 5 itineraries ("Read the last page of the proof first", "Find the
  mathematical estimate", "Find who supplies the arithmetic", …).

**The route it maps (atlas's claims):** Main's five theorems reduce to `allChi`
(half-plane nonvanishing for every Dirichlet character). Below that: a Stepanov-style
function-field model; a weighted prime (von Mangoldt) sum whose chain length scales as √x
(the "square-root multiplicity analogy"); a localized Landau theorem (the "Landau window":
pole obstruction + oscillation estimates); theta lifts producing a local–global Galois row
(weight-one geometric realization, a lattice slope inequality in Bost's line); Iwasawa-tower
class-group bounds (Ferrero–Washington) across counting cases I–V; Behrend collision-free
indices; and the (1+γ)x centering constant from the first moment of the Chebyshev error.
**Established vs open, per the atlas:** it presents the chain as complete — every itinerary
terminates at named Lean theorems with source witnesses — while flagging attribution
confidence per declaration (direct / source / context placement classes) and leaving
288k declarations topically unplaced. It is a map and a reading aid, not a refereeing:
nothing in it substitutes for the kernel verdicts of §3.

## 5. The cone comparison — the heart of "someone did most of the work"

| Object | Module count | In `Main`'s cone |
|---|---|---|
| Alpöge artifact as fetched by the house (P032 census) | 175,187 modules | proof cone **175,136 (99.97%)** |
| Community repo, original commit `40e56bab` | 175,187 project files (+ Mathlib dep) | **175,187 (100%)** — NOTES: "Every file is in the import closure of `Main`" |
| Community repo, current HEAD (house-measured import walk) | 164,464 project modules | **164,463 (99.9994%)** |
| `Statements` / `Challenge` alone | 1 project module each | + Mathlib only |

Two more house-measured facts: **125,543 project modules import Mathlib directly**, and
`Main`'s cone is unchanged whether or not the other nine default libraries are added as
roots — the corpus is one fully interlinked generated whole.

**Reading of the numbers:** the near-total cone is not an artifact of how Alpöge packaged
the submission; it is intrinsic to the corpus's construction. The community's two-day
cleanup — real work, merged and verified — bought **6.1%** (10,724 files) by narrowing the
top-level imports of `Main`/`Statements`, and the closure is *still* everything. Anyone
hoping a module-level cone extraction shrinks this build by an order of magnitude is
hoping against the measured graph.

What the community actually did that constitutes "most of the work" for us:
1. **Provenance**: byte-exact mirror + CI re-verification against the published archive.
2. **The judging harness**: Challenge/Comparator with the house's exact axiom criterion
   and two independent kernels, with the kernel-version analysis done.
3. **The cache** (§6): the 175k-module compile, made skippable.
4. **External reproductions**: the export's size+sha256 independently reproduced;
   Sutherland's per-file olean manifest for same-path builds.
5. **The atlas**: the only existing human-navigable map of the argument, with
   declaration-level witness chains.

## 6. Scoping: "compactify LEAN"

Will's direction: *we need to compactify LEAN first.* Concretely, for our RH problem,
compactification has four axes — only three of which survive measurement.

### (a) Module-cone extraction — measured, and nearly exhausted
Given a target theorem, compute its transitive import cone and build only that.
Tooling exists in-ecosystem (the `importGraph` package sits in this repo's own manifest,
inherited from Mathlib; a plain text-level import walk reproduced the closure on ni-knight
in minutes). **Verdict for this corpus: the cone is 99.9994% of the tree.** The remaining
module-level lever is the community's own: top-import narrowing (PR #8 pattern), worth
single-digit percent per pass. Module compaction is the wrong axis here — state it plainly.

### (b) Cache compaction — the compile, deleted
The repo's Lake cache restores all 175,187 compiled modules from a **4.94 GB** portable
archive set (their cold test: full download 4 min 47 s; restore 91 s; no-build rehash
check 44 s — attributed, their CACHE.md). The underlying published olean archive
(Jack McCarthy's, pinned sha256 manifests): 175,187 olean/ilean pairs, 28.6 GB compressed /
99.3 GB extracted. Mathlib is never built at all (`lake exe mathlib/cache get`).
**Trust boundary, stated by the repo itself:** cache integrity checks establish *which
bytes*, not *true proofs*; the community cache includes untrusted PR/volunteer outputs.
For tracker-grade use, the pinned-manifest published archive is the stronger source, and
an independent fresh build remains the gold standard. But as a *workspace* — a
compactified Lean you can interrogate in minutes — this is the single biggest lever.

### (c) Declaration-cone + kernel compaction — where the RAM actually goes
The five endpoints export (lean4export) to a 61.57 GB declaration stream; judging replays
it. Measured/estimated footprints (repo NOTES, attributed): exporter peak **163 GB RAM**,
~1 h 20 min single-threaded; Lean kernel and paranoid checker ~**150 GB** each, ~4 h;
**nanoda: under an hour** for the full export at a fraction of the memory (smoke test:
14 s / 0.41 GB; an external report has nanoda accepting the full export in 27 min 42 s on
80 threads). Against tonight's placement bins (16/32/48 GB), *only the nanoda leg is even
a candidate for the ranch* — the Lean-kernel legs exceed every bin we own. A compactified
verification workspace is therefore: **cache-restored oleans + lean4lean olean replay
(750k declarations in 37 min single-threaded on their smoke test) + nanoda on the export**,
with the export step itself as the one remaining big-RAM operation (163 GB peak — a
cloud/one-off leg, or an exporter-instrumentation question). Declaration-level trimming
of the export (dropping declarations outside the five endpoints' true dependency cone
inside the export) is the natural next compaction and is *not* something any tool in the
repo already does — open question, flagged honestly.
Also compaction-relevant: Lake writes a `.setup.json` per module averaging ~6 MB —
**~1 TB of metadata** across this project; NOTES documents a delete-after-build loop.
Any ranch build that ignores this fills its disk with bookkeeping, not proofs.

### (d) What this changes for the tracker
- The house's hub build (175,187 modules, days of wall-clock under contention, still
  running) is one valid route to the 1.2.460 step, but it is no longer the only one:
  the community route reaches the *same* criterion (axioms exactly
  {propext, Classical.choice, Quot.sound} — Comparator's permitted set is that ceiling)
  via cache-restore + export + nanoda,
  at a small fraction of the compute, with the big-RAM export as the single hard leg.
- The P033/P034 precedent generalizes: the enemy was never module count, it was
  working-set residency. A compactified workspace is precisely a working set that fits
  a bin: oleans on disk (99 GB), a checker whose RAM fits 48 GB, no 175k-module
  elaboration at all.
- The `anyGeometry` question (§3) becomes *askable* in a compactified workspace:
  declaration-cone queries over the export/atlas witness data can test whether any
  endpoint's cone passes through the vacuous predicate — a query, not a rebuild.

### Honest unknowns
- nanoda's peak RAM on the real 61.57 GB export (smoke-test numbers don't extrapolate
  for free); the export leg's 163 GB peak has no ranch home today.
- Whether the endpoints' declaration cone touches `anyGeometry` — unmeasured by anyone.
- Mathlib's own module count under this pin was not censused by us (fetched only via cache).
- The community cache's trust level is volunteer-grade; the pinned published archive is
  better, and neither replaces a fresh build for the strongest claim.
- The repo's own Comparator verdict is still pending at HEAD; external kernel reports
  (community statement, Sutherland's page) are attributed, not house-verified.

*No tracker filing was made from this digest; the filing decision on concept 1.2.460
follows Will's / the main thread's call. The running hub build was not disturbed.*
