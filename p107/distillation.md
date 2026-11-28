# Paper 102 — distillation (leg 69)

**Paper:** Hongcan Guo, Qinyu Zhao, Yian Zhao, Shen Nie, Rui Zhu,
Qiushan Guo, Feng Wang, Tao Yang, Hengshuang Zhao, Guoqiang Wei &
Yan Zeng, "Continuous Latent Diffusion Language Model" (Cola DLM),
arXiv:2605.06548v1 [cs.CL], submitted 7 May 2026. 99 pages, 31
figures, 9 tables (the arXiv record's own comments). Affiliations:
ByteDance Seed, HKU, ANU, PKU, Renmin. CC BY 4.0.
**Intake:** Will-posted ingestion — the PDF link posted in the MOAT
chat 2026-11-25 20:43 CST. No blind seal, NO queue rank; the queue
is untouched by this leg. **Filed as Chapter 120, cluster AV's
fifth paper.** EE 795 (opening, by formula) – EE 798.

## The work

A hierarchical latent diffusion LM. Stage 1: a causal Text VAE
(reconstruction + BERT masking + KL, (3.16)) learns a stable
text↔latent mapping, no sequence-length compression in the main
experiments. Stage 2: a block-causal DiT learns a continuous-flow
prior over latent blocks by conditional flow matching ((3.7)),
jointly trained with the VAE under a reference-encoder KL
((3.18)). The founding distinction: the diffusion path performs
**latent prior transport**, not token-level observation recovery —
drawn against AR / LLaDA / Plaid in a unified Markov-path view
(Table 1). Theory: ELBO decomposition ((3.5)); total statistical
burden + unified criterion (Prop 3.1); applicability boundary of
three curves ((3.35)). Experiments: VAE 500M + DiT 1.8B vs matched
~2B AR/LLaDA retrainings; RQ1 timeshift drift (best loc ≈1.0 →
1.7 → 2.3 as d 16 → 64 → 128); RQ2 joint latent evolution wins;
RQ3 block 16, loc=1, 8–10 steps, CFG ≈7; RQ4 scaling curves to
~2000 EFLOPs **figure-only**; §5.1 likelihood–generation gap;
Table 5 clean condition repaint 24.6 vs partial repaint 8.4;
Table 6 patch-2 compression collapsing on odd lengths (0.26) and
winning on even (18.12 vs 17.31).

## The filing

- 13 concepts, 1.2.1107–1.2.1119, all attributed: Cola DLM; latent
  prior transport; the Text VAE; the block-causal latent prior;
  the unified Markov-path view; the ELBO decomposition; the total
  statistical burden; the three governing curves; the
  likelihood-generation gap; joint latent evolution; the
  optimal-timeshift drift; clean condition repaint; latent
  compression and its boundary failure.
- No foundation (flow matching stands at 1.3.372; D(R) files
  inside 1.2.1114). Q462–Q466 opened. 2 machines STATED (block-wise
  generation workflow; probability-estimation procedure) →
  machines 370 (333 stated / 37 inferred).
- **Cluster: AV extends to five papers**, weighed on the record in
  120.2.2 (arrangement met term for term; the path's new object
  files inside as 1.2.1108). AT held apart (no recurrence), AW held
  apart (construction, not survey), new cluster declined.
- **J declined, 49th weighing** (CFG steers; CNF density scores by
  the model's own density; Q323's shape not met). **Infrastructure
  founding declined, 33rd**, under Ch 84's condition.
- Revisions weighed and held (0): 1.2.615, 1.2.612, 1.2.800,
  1.2.801, 1.2.663.
- Author check #110: **all eleven authors NEW** by full name
  (0 standings each); NO EVIDENCE. Researchers 498 → 509 named;
  470 → 481 across papers (tally basis); 468 → 479 (1.5.6 basis) —
  the Pass #52 divergence carried, not repaired. Eleven vectors
  drawn at this filing, opening balances (0,0,0,0) first, each
  carrying (True +2, Unknown +20) whole.
- Frontier (109 entries; refs leg 0 on the author-year dialect,
  frontier tool 0/0/0; hand fallback entire): **2 already filed**
  (Hendrycks 2020 = Paper 073; Zellers 2019 = Paper 077),
  **1 in-queue** (Chollet 2019 at rank 358), 0 pool-standing,
  **106 new at would-be ranks 890–995**. Near-misses kept apart:
  Austin 2021 here is D3PM, not Paper 071's Austin 2021; Holtzman
  2019 here is text degeneration, not HellaSwag.

## Checks and legs

- House check: 24 harness declarations + hand-script assertion
  groups, **all PASS**. All 18 printed averages of Tables 2/3/5/6
  recompute within print rounding (T2 d128: 11.83 printed 11.8;
  T5 left-pad: 15.97 printed 16.0). Depth claim closes exactly
  (16/8–10 = 1.6–2.0×). Params close on the paper's own numbers
  (2.3B vs 2.2B). Owned item: one `present` declaration failed on
  a fragment byte-identical to held line 15 — shortened to the
  held prefix, date asserted from the abstract page + line in the
  hand script; 24/24 on re-run.
- Pre-registered split landed **EXACT (11th consecutive)**:
  registry 2,505 → **2,527**; True 679 → **681** (455 stipulated /
  226 verified); Unknown 1,817 → **1,837** (attributed 1,660 /
  open 92 / synthesis 83 / estimate 2); False 2; Fiction 7.
  NI = 13/1119 = 0.0116.
- **Trigger NOT crossed: concepts 1,106 → 1,119 — one short of
  1,120.** Pass #53 does not fall due.
- Builder: f3677f24… (entering, verified immediately before the
  final build) → integrate 60c9916a… → post-regen be5c1fa9….
  Live phext: 9b00a19e… → **1a9e8770…** Paragraph rule: 22/22
  markers exactly once (a 23rd check string guessed a wrap the
  path scroll doesn't use; verified directly on the bytes).
- TLUF (ni-knight): check ACCURATE; preserve ACCURATE — 22
  additions, 0 transitions, 2,505 unchanged; assumptions: none.
- Phextura: conversion of the final build (source sha 1a9e8770…);
  replay base-sync 0 added / **2 changed** / 0 removed — the two
  changed coords (1.1.5, 1.5.5) are Pass #52's own scrolls standing
  in the shadow against the post-101 conversion, reported not
  assumed; transaction 22 inserts / 13 replaces / 0 removes;
  compared_diff []; NI from log == canonical. Shadow advanced
  BEFORE validation; validate.py against THIS pass's conversion
  report: **GREEN** (content_bad [], char accounting ok, 0
  dangling, 0 failed, checksum ok).
- Mastery entry 95 via push_tree.py ONLY: wbic16/agi@exo commit
  **4bb2045f** (parent 84341136, the P101 commit); remote tree
  blob for mastery.phext = a5add1fb… == locally computed blob sha;
  entry 95's scroll round-trips on reparse.
- Tasks note appended to 26.7.9/9.12.20/17.6.9; tasks.phext
  rebuilt to CURRENT (sha ca38639a…). (The note's EE was first
  written from the brief's reference and corrected to the formula
  value, EE 798, before the rebuild.)

## Cost profile

Fetches: 2 (arXiv abs + HTML v1, single-threaded, ≥3 s apart,
held and reused) + 0 web searches: the author check's open-record
leg rested on the held arXiv record itself (byline, affiliations
and project page all on the record) with every name at zero
standings in the entering book; no separate web search was run.
The chapter's wording follows the standing house form for the
check; the record here states what was actually done. Held text: paper.html 1,577,917 B;
paper.txt 372,268 B (5,306 lines); abs.html 44,466 B. Census:
105 lines / 6,514 B — full section map, read entire. Declarations:
24 harness + 7 hand-script assertion groups, all PASS. Fallbacks
exercised: refs → hand extraction of the 109-entry author-year
bibliography (backlog #1); frontier → hand classification entire
against queue + filed book + would-be pool; tables → cells
verified against the held text wherever a filed number rests on
one (all 18 averages recomputed). Phase A arithmetic source:
moat-prep arith on before.phext (entering state confirmed exact)
+ the pre-registered split itemized per scroll from the
classifier's bytes; result EXACT. Steps: ~17 major legs (charter +
mirror read, snapshot, fetch, prep, skim, frontier by hand,
checks, pre-registration, drafts, integrate, first build,
paragraph rule, extractor patch, extraction, regen, final build +
install, TLUF, phextura convert/replay/validate, mastery, tasks
note, distillation).

## What surprised the pass

The trigger arithmetic: thirteen concepts was the natural filing
for this paper — no more, no fewer — and it lands the ledger at
1,119, **exactly one concept short** of the 1,120 line Pass #52
set. The walk was paused by the evaluation before this leg ran;
the leg ran anyway because Will posted the paper; and it stops,
by its own count, one step before the line that would have forced
the next restructuring pass. The book is now in the odd state of
being one concept away from a pass that any single-concept paper
would trigger.

Second: the bibliography reached backward twice — of 109
references, the only two already in the book are the examination
country's own foundings (MMLU, HellaSwag), and a third (Chollet)
was already standing in the queue from Chapter 49. A diffusion
paper's reference list is mostly new country; its benchmarks are
the book's oldest friends.
