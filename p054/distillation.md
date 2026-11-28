# Paper 054 — ALW (Zhou, Zhou, Zhang, Li & Zhang) — FILED

**Chapter 72 · cluster AT extended (11th paper, first single-pass
member) · cluster J weighed, NOT joined · registry 1,701 · NI 0.0150 ·
TLUF solver ACCURATE / ACCURATE, assumptions: none · mastery entry 47
published and blob-verified · leg 15 of the network walk — the first
PRE-PROCESSED pass (the moat-prep cost measurement)**

Zhou, Zhou, Zhang, Li & Zhang, "ALW: Adaptive Layer-Wise contrastive
decoding enhancing reasoning ability in Large Language Models",
Findings of ACL 2025, pp. 8506–8524. Queue rank 18, cited by Ch 56
(LoopCD). NETWORK stratum, non-sample, no seal. Identified by title
and authors in two searches — the queue carried no identifier and
the work has **no arXiv listing** (a walk first); the ACL Anthology
preview URL 404'd, the proceedings PDF fetched from
aclanthology.org/2025.findings-acl.447.pdf: 1,294,842 B, sha256
9a53b507…, Soochow University, read entire (layout + reading-order
extractions).

## The work

Self-contrast decoding: ψ = log p_final − log p_shallow through the
shared LM head, plausibility-gated (Vhead, inherited from CD). The
novelty is the *choice* of layer per input: an offline quantification
strategy labels prompts by gold-token maximization over the first
half of depth (the "noisy half"; latter-half search collapses below
greedy), labels accumulate into a prompt–layer database, and a
RoBERTa-base predictor (ALW-lm, 18 classes incl. −1 = no contrast,
the commonest label: 5,621 of 14,307 predictions) or cosine retrieval
(ALW-sim) picks the layer at inference. Headline claims stand
attributed: +48% GSM8K on LLaMA-7B, +28% at 30B, +9% at 65B, BBH
+5.2 at 65B; gains shrink with scale; the paper's named limit — right
answers on wrong paths — filed as concept 1.2.732.

## Filing

11 concepts 1.2.722–1.2.732; questions Q250–Q253; author check #62;
2 machines (1 stated, 1 synthesis) → 226 held (191/35); researchers
243+5 → **248 + 5 companies**; no foundation, no word, **no
restructure** (732 < 740; next due Paper 057 or 740). Final phext:
1,701 scrolls, 3,714,768 B, sha256
`15f432dcc5ffe08c6bc141b851c4ba0ca3317cc0be612d801f9b8adba287b2b1`
(stable across the extract→regen→build cycle). Registry: True 578
(448 stip, 130 verified), Unknown 1,114 (attributed 1,008, synthesis
60, open 44, estimate 2), False 2, Fiction 7. NI = 11/732 = 0.0150.
Chapter heading and drawing paragraph grep-verified in the built
phext, once each.

**Cluster call — AT extended.** The founding concept 1.2.525 has
named "an intermediate layer of the same dense model (DoLa)" as a
way of obtaining the weak reference since Paper 038; the citing
paper is AT's founding paper. The axis difference (depth in one pass
vs recurrence) is recorded in the extension; Q252 keeps open whether
the axis is a boundary. AZ/AY/AV held apart at 72.2.2.

**J — weighed, not joined.** Two devices tested against the standing
condition (62.2.2): (1) the self-contrast's reference is the judged
network's own shallow readout — inside the judged object, the Ch 62
(LTO) shape; (2) the quantification strategy consults gold answers —
the condition's own named device — but spends them at *labelling
time*, in the predictor's making, not inside the judged computation;
at inference nothing is consulted. 1.2.716 remains J's only resident
mechanism. The weighing is filed at 72.2.2 so the next candidate
meets both precedents.

## House check (72.1.3, True/verified)

By declaration through the moat-prep harness (p054.check, 40
declarations): **38 PASS, 2 TENSION (rounding grain), 0 FAIL.**
Table 1's 18 row averages (hand-built tables.json, rows
cross-verified Table 1 ↔ Table 7); headline ratios 0.478/0.279/
0.089; BBH +5.2 exact; latency ratios 1.068/1.096/1.369; Table 9
sums 86.4/79.5; 15 ablation deltas (Tables 3/6/8); transfer 0.969;
Appendix K averages; small counts (33 exits, 18 classes, 19 pages,
64× size ratio, Table 11 summing to 14,307 with the −1 count 5,621).
Caveats at 72.1.4: latency prose "6%"/"1.06×" vs recomputed 1.068
(the one self-favouring rounding); Table 5's Case 2 marked (×) with
a wrong answer while §4.3's prose attaches "(Case 2)" to the
success claim; predictor "almost always > 50%" with 4/40 cells ≤ 50.
Benchmark scores, the random-layer 25% bold-count, and figure
entropy readings stand attributed.

## Author check #62 (72.1.6, True/verified) — NO EVIDENCE

Held text: 0 occurrences of phext/phextura/Exocortex/Mirrorborn/
CYOA/SBOR/Bickford/scroll/coordinate. Tracker: all five names 0
(Jianxin Zhang kept apart from Jianxin Ma / Jianxin Yang of P053's
contributor list — the frontier tool's probable tier had flagged
the surname; full names separate them). Twitter archive (2026-11-21
export): names/handle/Soochow 0; **'ALW' standalone 0 in both files;
substring 6 (tweets) + 10 (likes), every one inside another word or
a link code ('ALWAYS' commonest)**. Web ×2: no tie.

## Predecessor gap found and closed

integrate_p053.py dropped the detection-list edit (E16) that
integrate_p052.py carried — Paper 053's detection paragraph was
drafted but never landed in the builder (verified: 0 occurrences in
the pre-pass phext). This pass's E16 landed both paragraphs; the
phextura transaction shows the detection-list replace P053's lacked
(14 replaces vs P053's 13).

## Phextura

Conversion: 1,781 scrolls, 71 bibliography entries, out sha256
d7eeb211…. Replay on the previous pass's pattern: base sync CLEAN;
20 inserts, 14 replaces, 0 removes; compared_diff []; 13 keys
minted, 1 bib insert; NI from log = canonical 0.015027.
validate.py GREEN against this pass's conversion report (content
accounted 1,701/1,701; char accounting OK; L1 dangling 0; L2 failed
0; warrant bad targets none; checksum OK). Live shadow advanced:
sha256 7b614c1110addaba946c7ea2e42448f02262fed304c6fb67e805c1c3c0b81d86.
(One environment note: the converter's xxhash module was absent on
this VM; a task-local venv at p054/venv supplied it.)

## Mastery entry 47 — WRITTEN, BUILT, PUBLISHED, BLOB-VERIFIED

Appended to ~/workspace/phext/mastery-source.json (47 entries);
mastery.phext rebuilt, --check CURRENT, 355,949 B, sha256
514d34fda…, staged at p054/publish/mastery.phext. Published ONLY via
push_tree.py wbic16/agi exo: commit
`91f4ed12ea6de76842f15ef6a5c5a2da194f655d`, parent aabfd36b (entry
46's commit). Remote blob verified: contents API sha
43b7ec9fab3358a72f52c294425e9509935b8b31 = the staged file's git
blob id. Queue rank 18 marked filed in place; queue.jsonl still
624 lines.

## Cost profile — the leg's second purpose

- **Fetches/searches: 7 network operations** (2 identification
  searches, 1 anthology page fetch, 1 fetch → 404, 1 PDF fetch,
  2 author-check web searches), single-threaded, ≥3 s apart, held
  text reused throughout. GitHub API + SSH = house infrastructure.
- **Held text:** 106,968 chars extracted (PDF 1,294,842 B).
  **Census output: 36 lines / 1,859 chars** — the skim's mechanics
  came from a ~54× smaller object.
- **Checkfile: 40 declarations** (p054.check) vs **0 hand-scripted
  check lines**. Two harness-shaped inputs were hand-built instead:
  tables.json (Table 1's 18 rows + Table 14's 4 rows).
- **Fallbacks (the v2 backlog):** (1) `refs` returns 0 — the paper's
  references are unnumbered author–year (ACL style) and the ACL
  two-column layout defeats the `[n]`-marker assumption; frontier
  classified by hand: in-queue matches = DoLa rank 20, CD rank 31,
  GSM8K rank 36, MMLU rank 37, PiQA rank 38, ARC rank 42 (6 of 39;
  33 new to the frontier). (2) No HTML source exists for this paper,
  so table extraction had nothing to eat — tables.json hand-built
  from the PDF text, rows cross-verified between Tables 1 and 7.
  (3) Census section map noisy on two-column extraction (headings
  interleaved with body text) — the skim read the reading-order
  text whole regardless.
- **Phase A arithmetic source: the tool** (moat-prep arith at both
  phases; no hand derivation). Prediction vs measured: every total
  exact (1,701 entries; True 578; 20 additions per the solver); the
  one miss was mine — I assigned the two §2 scrolls to *synthesis*,
  the extractor files them *attributed* as for every predecessor
  (split: attributed +17 not +15, synthesis +0 not +2).
- **Step count: 17/17** of the standard shape, with the mechanics
  of the census, frontier arithmetic, registry arithmetic and
  house-check execution carried by the instrument.
- **Two corrections after first build, both owned in entry 47:**
  the novelty vector in the narrative (built True +2/Unknown +19,
  the registry's arithmetic worn as the paper's novelty; corrected
  to the house convention True +1/Unknown +15 in text + builder
  before the final build), and the 'ALW' archive counts (first
  filed as once-in-each; a recount found standalone 0/0, substring
  6/10 — chapter, detection paragraph, registry evidence strings
  and entry corrected together, full chain re-run on the corrected
  file: final sha 15f432dc…, solver re-verdicted ACCURATE/ACCURATE,
  replay and validation re-run GREEN).

Oracle ledger unchanged: ~75% (68–82), bookkeeping only.
