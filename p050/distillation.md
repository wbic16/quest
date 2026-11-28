# Paper 050 — distillation (2026-11-24, EE 591)

Ying Fan, Yilun Du, Kannan Ramchandran & Kangwook Lee
(the University of Wisconsin-Madison; the Massachusetts
Institute of Technology; UC Berkeley), "Looped
Transformers for Length Generalization",
arXiv:2409.15647v1 [cs.LG] (24 Sep 2024; v2-v5 stand on
the listing, v5 12 May 2025; ICLR 2025, proceedings
p. 3714). Chapter 68. Network leg 12, queue rank 15 —
the queue record carried the title and the full byline
but no identifier; identified by title + authors in one
search. The held text's byline agrees with the queue
record exactly; no rank skipped, the only correction
the identifier the record lacked. Fetch/search count
for the leg: 5 network operations — 1 identification
search + 1 listing fetch + 1 paper fetch (the v1 HTML
entire) + 2 author-check searches, single-threaded at
netizen pace. The version filed is v1, per house
precedent; the v1-to-v5 difference is noted at 68.1.4.

## The taking-in

- Cluster AT EXTENDED, its tenth paper (68.1.1, 68.2.2)
  — the act is SCHOOLING the trajectory: step-dependent
  supervision (grade only the final answer, after the
  task's own step count for that example; no
  intermediate supervision) teaches one reused block to
  run a length-generalizable algorithm's iterations, so
  the trajectory length-generalizes (parity near-perfect
  past 50 digits trained under 20; addition and copy
  near-perfect ten past the training maximum where
  every next-token baseline fails). Weighed against the
  neighbours it actually touches: AV held apart (no
  denoising, no learned thought space — the loop runs in
  the ordinary embedding space); AW held apart (the
  survey of Chapter 67 describes this family, this very
  paper in its bibliography, but describes and does not
  perform). LOTUS (Chapter 61) is this paper's
  descendant in the same Fan-Lee line — the ancestor
  filed after the descendant (68.2.1): the descendant
  spends gold supervision on every step, the ancestor
  on none, and the seam is who supplies the steps when
  neither law nor chain is known.
- The J crossing condition (62.2.2, weighed at 63.2.2,
  64.2.2, 65.2.2, 66.2.2 and 67.2.2) weighed a seventh
  time and NOT crossed (68.2.2): the paper's two
  stopping rules divide on the condition's two sides.
  The oracle rule reads the task's step law T(n), a
  property of the problem known before the run, and
  returns a count, not a verdict. The
  maximum-confidence rule reads the run's own decoded
  outputs and keeps the step the run itself scores
  highest — same side as Paper 048's convergence exit.
  Crossing stated falsifiably: a stopping rule querying
  a held-out verifier, a second model, or a stored
  table of correct answers would cross. Q234/Q235 keep
  the seam open.
- Axis judgment in writing at 68.1.1: no axis event.
  The paper claims length generalization for
  algorithmic tasks; its one frame-level claim — that
  perfect length generalization is the signature of
  having learned the true algorithm — is a claim about
  generalization, filed as attributed inside 1.2.671.
- Restructuring Pass #31 FIRED in-pass: 670 + 12 = 682
  canonical concepts, across the 680 line set at Pass
  #30 (the concept-count branch; Paper 057 not
  reached). All 682 reviewed; merges NONE (five
  candidates weighed and held apart on the record:
  1.2.680 into 1.2.594, 1.2.676 into 1.2.599, 1.2.678
  into 1.2.653, 1.2.682 into 1.2.661, 1.2.672 into
  1.2.523); splits NONE; retired NONE. Next pass due at
  Paper 057 or 700 canonical concepts.
- Concepts 1.2.671-1.2.682 (12); NI = 12/682 = 0.0176.
  One foundation laid: RASP-L (1.3.374), Zhou et al.'s
  learnable subset of RASP, the frame's ground term.
  No word coined. State machines +2, both STATED by the
  work (the step-supervised loop machine; the
  adaptive-halting machine): 218 held (187 stated, 31
  inferred). Questions Q234-Q237 opened (the
  confidence question; the step-law question; the
  known-iteration question; the anchor question).

## House check (68.1.3 / 68.1.4)

- 47 scripted checks, 44 exact, 3 tensions, 0 failures:
  the three step laws (parity T(n) = n; copy T(n) = n;
  addition T(n) = n+1); all six Section 6.1.1 worked
  examples recomputed from the tasks' definitions
  (parity 00011 -> 0; copy 101; addition 10+11 -> 101;
  binary sum 1011 -> 11; unique set 142243 -> 1423;
  multiplication 3x6 = 18 = 0b10010); the training
  ranges and baselines; Table 2 whole (depths 1, 2, 3,
  4, 3, 3; intervals 1000, 1000, 1600, 500, 1000,
  1000); Table 1 whole, its ascending order matching
  the text's claim that the looped inference is the
  slower; Appendix D's complexity statements (oracle
  O(k.a(n').n'^2); maximum-confidence O(k.N'.n'^2));
  the reference sequence [1] to [37]; the four RASP-L
  listings; the figure test lengths; the training and
  evaluation arithmetic. Filed True/verified at 68.1.3.
- Three tensions, all caveats at 68.1.4, no False: (1)
  the Multiplication worked example prints 010010, six
  digits, where the paper's stated convention —
  reversed order, length the sum of the lengths —
  gives five (01001); the value is right and the
  string a palindrome, so only the length disagrees
  with the paper's own rule; (2) Section 6.1.1 sets
  Addition's step count to the problem length where
  Proposition 3.4 and Figure 3 give T(n) = n+1 — a
  one-step discrepancy between the experiment prose
  and the paper's own proposition; (3) Table 1 prints
  NTP-pause's 0.1315 without the seconds suffix every
  other entry carries.
- The script's first runs failed ten checks across
  three drafts — all the script's own expectations
  (phrases asserted from a skim: "20x deeper", "batch
  size of 64"; a reference count taken from a pattern
  that also caught a body citation; a table read as
  name-value pairs where the text layer prints two
  positional blocks). Corrected against the held text
  and re-run clean before anything was filed, per the
  Papers 048/049 lesson; the failures are kept in
  check_run.txt.

## Author check #58 (68.1.6)

- NO EVIDENCE OF USE WITHOUT NAMING; one documented
  exposure, carried from check #51. Full text scanned:
  no phext, scroll, Exocortex, Mirrorborn, CYOA, SBOR,
  Bickford or "coordinate". Built tracker scanned for
  all four names. Twitter archive searched entire
  (29,539 tweets, 47,973 likes): for Lee exactly the
  two known tweets of Will's — the wave of 2024-09-27
  and phext named to him on 2025-04-25 — exposure
  documented, uptake none; Fan, Du and Ramchandran
  absent under names and handles. Two web searches: no
  tie (the returns included Lee's public CV, which
  records Ramchandran as his Berkeley doctoral
  advisor — the paper's senior pair an advisor and his
  former student). Fan and Lee stand in the book
  already (Paper 043), each drawing True +1 / Unknown
  +16 in place to stand at True 2, Unknown 32; Du and
  Ramchandran new, each True 1 / Unknown 16;
  researchers 240 -> 242. Collisions recorded apart:
  the book's Dus are Yaxin Du (Paper 042) and Hanwen
  Du (Paper 044) — Yilun Du, at MIT, is a third man of
  the name.

## State after

- Registry: 1,614 entries — True 569 (447 stipulation,
  122 verified), Unknown 1,036 (933 attributed, 60
  synthesis, 41 open, 2 estimate), False 2, Fiction 7.
  Concepts 682; foundations 374 (RASP-L at 1.3.374);
  defined words unchanged; machines 218 (187 stated,
  31 inferred); researchers 242; author checks 58;
  questions open at Q237. Oracle ledger ~75% (68-82),
  bookkeeping only.
- research.phext sha256
  4ffe88243d65d6cc547d686819dae3b801806f68cd0a56e87828a232ec776913
  (1,614 scrolls, 3,522,236 bytes). Before-state
  snapshot: p050/before.phext, sha256 c2bd931f…
  (Paper 049 state, verified before copying). The
  drawing paragraph and the Chapter 68 heading were
  each grep-verified in the built phext, exactly once
  each. The final registry is entry-identical to
  Phase A's.
- TLUF solver (ni-knight): check ACCURATE /
  assumptions: none; preserve ACCURATE / assumptions:
  none — 22 additions, 0 transitions, 1,592 unchanged.
  Run record: tluf_run.txt. The regen_section4.py step
  was in the chain from the start (Paper 045's
  lesson).
- Phextura: base sync clean (0/0/0); transaction 22
  inserts / 14 replaces / 0 removes; compared_diff [];
  NI from the transaction log = canonical 12/682;
  15 keys minted, 1 bibliography insert; validate.py
  GREEN entire when run against this pass's own
  conversion report (content_bad [], char accounting
  exact at 173,196, L1 16,313 refs 0 dangling, L2 696
  refs 0 failed, checksum recomputed equal). Shadow
  advanced to sha256 572c7211….
- Mastery entry 43: commit
  5c2254531e4203eb9ce463d9660274d4ad2acb39 on
  wbic16/agi@exo (parent 2fe1b7cd, Paper 049's
  commit), remote bytes sha256-identical (2daa830e…).
  Queue rank 15 marked filed, Paper 050 / Chapter 68
  (624 lines preserved).
- Singular audit: residual 0 after admitting the
  pass's tokens (5 to singular-names.txt, 20 to
  singular-coined.txt).
- Process notes, owned: (1) the house-check script's
  ten first-run failures were its own misstated
  expectations, corrected against the held text before
  filing (above); (2) the pass's first chapter drafts
  were written to an older chapter semantics —
  questions at 2.1, the novelty in the old place — and
  were rewritten against the current house form
  (machines at 1.2, questions and novelty-by-author at
  1.5, references and imports at 3.1) after the built
  Chapter 67 was read as the template; the drafts were
  never integrated, and the correction cost nothing
  but the writing.
