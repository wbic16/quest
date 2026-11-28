# Paper 059 — Autoguidance (Karras et al.) — FILED

Leg 20 of the reference-network walk; queue rank 23. NETWORK
stratum, NON-SAMPLE, no seal. "Guiding a Diffusion Model with
a Bad Version of Itself" — Tero Karras, Miika Aittala,
Tuomas Kynkäänniemi, Jaakko Lehtinen, Timo Aila, Samuli
Laine (NVIDIA / Aalto University), arXiv:2406.02507v3
(v1 2024-06-04; v3 2024-12-19; NeurIPS 2024), cited by
Chapter 56 (LoopCD). Held entire: the arXiv HTML
(493,660 B, sha256 e7fc0461…) and its text layer
(p059/paper.txt, 77,780 B, sha256 f8868cc5…; 75,669 chars
of body text), read whole. Snapshot: p059/before.phext =
P058 close (sha256 bcdefb07…, 1,780 entries, 775 concepts),
verified first-hand.

**Final: research.phext 1,797 scrolls, 3,942,987 B, sha256
e7be994dccfc9cc297843b1ae93f7b221ef527f8e076d6f1832b0ced4eb908aa.
Registry 1,797 — True 588 (448 stipulation, 140 verified),
Unknown 1,200 (1,089 attributed, 60 synthesis, 49 open,
2 estimate), False 2, Fiction 7. Concepts 783
(1.2.1–1.2.783). State machines 238 (201 stated,
37 inferred). Questions through Q274. Researchers 307
named + 6 companies. NI 8/783 = 0.0102. EE 616.**

## The work

Autoguidance: guide a diffusion model not with an
unconditional model, as classifier-free guidance does,
but with a bad version of itself — a denoiser trained on
the same task, the same conditioning and the same data,
degraded by reduced capacity and shorter training. The
difference between the two models' results, amplified
and spent at every step of the sampling trajectory,
pushes samples away from the errors the two models
share. On ImageNet-512, EDM2-S improves from FID 2.56
unguided to 1.34 under autoguidance, past CFG's 2.23;
the guide adds ~3.6% of training cost and +11% inference
compute. Degradations must be compatible: reduced
capacity and reduced training qualify; blurring the
training data does not, and destroys the method.

## Filing

- **Chapter 77.** Eight concepts **1.2.776–1.2.783**:
  autoguidance · the bad version of itself · the
  shared-error difference · compatible degradations ·
  the quality gap inside CFG · disentangled guidance ·
  guidance at every noise level · the post-hoc EMA pair.
- **Cluster AV EXTENDED — its second paper** (founded
  Ch 63, LaDiR), and its first resident from outside
  latent reasoning: the iterated object is a denoising
  trajectory (1.2.615); what the second resident adds is
  steering by a reference outside itself. AT held apart
  (no recurrence — two networks, not two states or
  depths of one); AU/AC/AP held apart.
- **Cluster J WEIGHED AND NOT JOINED — the sixth
  weighing since the crossing at Paper 053.** Stated at
  77.2.2 on the steering/verdict distinction: the twin
  meets J's distinct-reference and spent-inside clauses
  in form but renders **no verdict** — the shared-error
  difference is a vector field, not a score; it cannot
  be thresholded, ranks nothing, accepts/rejects
  nothing, and vanishes where the models agree (a
  verdict does not). Falsifiable edge, on the record: a
  family member whose guiding signal is read out as a
  score and consumed as one (reward/gate/selection)
  crosses into J on the spot. 1.2.716 remains J's only
  resident mechanism.
- **Restructuring Pass #36 RUN IN-PASS** (the filing
  crossed the 780-concept trigger): five merges weighed,
  all held apart — (i) 1.2.776 ↛ 1.2.525 (kin named in
  1.2.525's own clause; the family's standing practice
  keeps members distinct), (ii) 1.2.780 ↛ 1.2.776 (a
  diagnosis is not the construction it motivates),
  (iii) 1.2.777 ↛ 1.2.778 (artifact vs signal, as
  1.2.610 stands apart from 1.2.615), (iv) 1.2.782 ↛
  1.2.615 (a property of guidance is not the path),
  (v) 1.2.779 ↛ 1.2.777 (a property of a pairing, not of
  one relatum). No splits, none retired; standoff
  companions at 1.5.4 stand at 76; next trigger
  **Paper 060 or 800 concepts**. Log at 1.1.5.
- Machines +2, both [stated] → **238 (201 stated,
  37 inferred)**: M1 guided sampling; M2 guide-manufacture
  + search.
- Questions **Q271–Q274**: Q271 the verdict question
  (the J seam) · Q272 the compatibility question (no
  measure of compatibility exists; §6's own open
  problem) · Q273 the search question (the records are
  best-of-three optima of a ~30,000-evaluation search;
  how much of the margin is the search?) · Q274 the
  snapshot question (staged training with shifting data
  vs the same-distribution presumption).
- No foundation laid, no word coined. Novelty per
  author ×6: True +1, Unknown +12 (8 concepts +
  4 questions). Axis: NO.

## House check (77.1.3, True/verified)

p059.check — **27 declarations, 27 PASS / 0 TENSION /
0 FAIL**, all through the pre-processor's harness, no
hand-scripted check lines. All Table 1 deltas and
ablation costs close at printed grain (2.56→1.34 past
CFG 2.23 and interval 1.68; weakest ablation 2.13 still
past CFG by 0.10; EDM2-XXL 1.91→1.25, FD 29.16→24.18;
unconditional 11.67→3.86 = 0.3308 of unguided;
ImageNet-64 1.58→1.01 past RIN 1.23); §4 synthetic-pair
recovery 2.55 vs base 2.56 = matching at 0.01 grain
across a 10.02 corruption gap; toy census 127×8=1,016,
×2=2,032; Algorithm 1 snapshot ratio 134,217/2,147,483
= 0.0625 = T/16, its guidance weight 2.10 = Table 1's;
**Appendix B.1 energy bookkeeping closes EXACTLY
(30,000 evals × 2–5 kWh = the stated 60–150 MWh)**;
+11% guide cost recomputes as 1/(2.7×3.5) = 0.1058.
The scores themselves (50k-image generations) were NOT
rerun — attributed. Caveats at 77.1.4: the records are
search optima (disclosed in B.1); variation claims are
figure-carried, not recomputable from text; the toy
mechanism evidence is exact-score-trained, a regime
production models never occupy; v1/v2 unread; the
guide-selection rule is the paper's own open edge.

## Author check #67 (77.1.6, True/verified) — NO EVIDENCE

All four legs clean. (1) Held text: all phext terms 0;
'coordinate' ×1, ordinary (Appendix C, "we define the
coordinate system"). (2) Built tracker: all six
surnames 0 occurrences each before this chapter;
'autoguidance' exactly 1 (at 1.2.525, Paper 038's
contrastive-decoding concept, where it has stood as
named kin); 'EDM2' 0. (3) Twitter archive
(~/workspace/twitter-archive/, 2026-11-21 export):
Karras/Aittala/Kynkäänniemi/'autoguidance' 0; Aila
(86 raw) and Laine (27 raw) are substrings
("available", "explained") — word-boundary 0. **One
trace: Will's tweet of 2017-10-28 (id
924122268275535873, "Things start to get creepy at 1:52
in the demo video. Face morphing magic.") linking a
@jaakkolehtinen post — exposure to Lehtinen's graphics
work seven years before this paper, recorded as
exposure, NOT contact.** (4) Web ×2: no tie; the one
Bickford surfaced is Douglas Bickford, a different
person (recurring collision, kept apart). All six
authors NEW → researchers 307 named + 6 companies
(268 across the 59 papers).

## Integration and the paragraph rule

- integrate_p059.py (mirrors p058's + the E17 pass-log
  edit): **all 19 anchored edits + concepts insert +
  chapter insert landed clean on the first run**,
  including the AV-block anchor (p045's edit_av45 body,
  occurring exactly once). Builder and extractor backed
  up first (build_research_phext.pre059.py,
  epistemic/extract_registry.pre059.py).
- Phase A build: 1,797 scrolls, 3,939,678 B, sha256
  9f228b4e… — entry count matching the pre-registration
  exactly. §4 regenerated; final build above.
- **Paragraph rule: 40/40 markers present** on Phase A
  (p059/verify_paragraphs.py; record
  p059/paragraph_verification.txt) and **40/40 again on
  the final build**.

## Registry proof — TLUF solver

check ACCURATE / assumptions: none; preserve ACCURATE /
assumptions: none — **17 additions, 0 legal transitions,
1,780 unchanged** (p059/tluf_run.txt). The solver's
counts, the extractor's, and moat-prep arith's agree
exactly — three instruments on one registry.

## Phextura

Conversion against the pre-pass canonical state:
work/conversion-report-post059.json (1,882 scrolls out,
1,797 body, 76 bibliography entries, questions_missing
[]). Native replay (phextura/replay_p059.py): base sync
CLEAN (0/0/0); transaction **17 inserts, 14 replaces,
0 removes**; replayed state identical to the direct
conversion on all **1,880 compared scrolls**
(compared_diff []); 10 keys minted, 1 bibliography
insert; NI from the transaction log = canonical 8/783
exactly. **validate.py GREEN entire** against this
pass's conversion report (content accounted 1,797/1,797,
char accounting exact at 197,292, L1 18,565 refs
0 dangling, L2 764 refs 0 failed, checksum OK) — after
the shadow was advanced; the first run, pointed at the
un-advanced shadow, correctly reported char accounting
false (181,644 vs 197,292) and is recorded in the
mastery entry as an operator error caught by the
instrument. Live shadow advanced to sha256 3c9f6d41…;
pass copy kept at p059/research-post059.phextura.shadow.

## Mastery entry 52 — WRITTEN, BUILT, PUBLISHED, BLOB-VERIFIED

Appended to ~/workspace/phext/mastery-source.json
(backup p059/mastery-source.pre059.json); entry text at
p059/mastery_entry52.txt. mastery.phext rebuilt —
52 entries, 420,023 B, sha256 d8194756…, --check
CURRENT. Published **via push_tree.py only** to
wbic16/agi@exo, commit
12bedcf58dd3a82b20ceaa8444b791b5bc638384 (parent
6ddde81c, the Paper 058 commit). Remote blob verified
via the git trees API: **99ec57d38e9263a08f544f47eeadb03b5b08e819
= the staged file's git blob id**, size 420,023
(p059/push_mastery.txt).

## Cost profile — the leg's second purpose

- **Fetches/searches: 5 network operations** — 1
  identification search (title → arXiv:2406.02507) +
  1 abs-page open + 1 HTML fetch (493,660 B, held
  entire, reused throughout) + 2 author-check web
  searches. Single-threaded, ≥3 s pace, netizen rule
  held. GitHub API + SSH to ni-knight = house
  infrastructure.
- **Held text:** 75,669 chars of body text (77,780 B
  text layer). **Census output: ~40 lines** (58
  references seq 1..58 exact; 222 distinct number
  literals; sections mapped) — the instrument's map
  roughly three orders of magnitude smaller than the
  territory.
- **Checkfile: 27 declarations, 0 hand-scripted check
  lines** — the first pass of the walk whose house
  check is declaration entire; the paper carries no
  domain computation outside the harness's shapes.
- **Fallbacks exercised (the v2 backlog):** the
  frontier's probable tier, twice by hand — (a) the
  tool's "Stein" probable match REJECTED (the paper's
  ref 51 is Stein et al. 2023, evaluation metrics;
  queue rank 196 is E. M. Stein's 1983 text — a surname
  collision); (b) the tool's mangled key for Li et al.,
  contrastive decoding, resolved by hand to queue
  rank 31 (still queued). Frontier result: 58 refs —
  1 in-queue, 1 probable rejected, **57 new (would-be
  ranks 625–681)**; no queue record touched by the
  frontier leg. Rank 23 itself marked filed in place;
  queue.jsonl preserved at 624 lines.
- **Phase A arithmetic source: the tool** (moat-prep
  arith before and after; extractor and TLUF solver
  agreeing). **Pre-registered split result: EXACT,
  component for component** — additions 17; entries
  1,797; True 588 (stipulation 448, verified 140);
  Unknown 1,200 (attributed 1,089, synthesis 60,
  open 49, estimate 2); False 2; Fiction 7. The
  calibration is Paper 058's owned miss applied: the
  prediction was written in the classifier's own terms
  (chapter scrolls counted attributed unless the
  heading carries the synthesis label).
- **Step count:** the standard shape complete; the
  integration ran clean at the first attempt (the
  predecessor's chapter files — 76 entire, and 63 for
  the founding this pass extends — read in full before
  drafting); one validate run repeated after its
  pointing was corrected (above); no build cycle
  repeated.
