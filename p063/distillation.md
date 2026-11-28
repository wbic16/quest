# Paper 063 — Contrastive Decoding Improves Reasoning in Large Language Models (O'Brien & Lewis) — FILED

Leg 24 of the reference-network walk; queue rank 27. NETWORK
stratum, NON-SAMPLE, no seal. "Contrastive Decoding Improves
Reasoning in Large Language Models" — Sean O'Brien
(University of California, San Diego; the work done as an AI
resident at Meta), Mike Lewis (Meta AI), arXiv:2309.09117v2
(submitted 17 Sep 2023; revised 29 Sep 2023), cited by
Chapter 56 (LoopCD). The queue record carried the identifier
only — title and authors null — and the paper was identified
from its arXiv record, filed under its own title, and the
record completed at the marking. Held entire: the arXiv HTML
(p063/paper.html, 202,249 B, sha256 1abf6511…) and its text
layer (p063/paper.txt, 43,220 B, 1,039 lines, sha256
0b5b7191…), extracted by p063/extract_text.py (copied from
p062's), read whole. Snapshot: p063/before.phext = P062 close
(sha256 7e256c3b…, 1,851 entries, 807 concepts), verified
first-hand.

**Final: research.phext 1,869 scrolls, 4,111,333 B, sha256
9818e200e88c6045931eddeda20d3388616e13b78bbfce83458b9060bf53fd24.
Registry 1,869 — True 599 (451 stipulation, 148 verified),
Unknown 1,261 (1,146 attributed, 60 synthesis, 53 open,
2 estimate), False 2, Fiction 7. Concepts 816
(1.2.1–1.2.816). Foundations through 1.3.378 (none laid).
State machines 247 (210 stated, 37 inferred). Questions
through Q290. Researchers 323 named + 6 companies (284
across the 63 papers). NI 9/816 = 0.0110. EE 628.**

## The work

Li et al.'s contrastive decoding (1.2.525) — the second
author's own earlier paper — carried out of open-ended
generation into reasoning. The reformulation (§2.1) works
directly in logit space: s_CD = (1 + β)·s_e − β·s_a on the
α-mask's valid set; the probabilistic reading (§2.2) is
p_CD ∝ p_e · (p_e/p_a)^β, with β→0 the untouched expert and
β→∞ the argmax of the ratio, Li et al.'s original objective
recovered as the limit. Under 8-shot chain-of-thought
prompting, the contrast improves greedy decoding across the
LLaMA family on arithmetic generation (Table 6), is mixed on
commonsense (Table 9), slightly harms factual recall
(Table 21) and bare arithmetic expressions (Table 24), and —
read out as a length-normalized ranking score (§3.5) —
takes LLaMA-65B to 88.0 on HellaSwag (Table 12). The paper
states its own law (§§3.3, 4.2): the contrast amplifies
only what the expert has learned better than the amateur;
its two zeros are MATH and GSM8K without chain-of-thought.
Ablations widen the amateur: a partially-trained 7B
checkpoint helps where the finished 7B harms (Table 33);
the expert hobbled by negative prompting serves as its own
amateur, and the two contrasts interfere (Table 30). The
analysis (§4.1) prices the device — arithmetic errors
double while missing-step and semantic errors fall
(Table 15) — and exhibits a mechanism: across 26,000 sampled
generations, copying from the prompt falls at unchanged
length and template adherence (Table 18 and the n-gram
analysis). DoLa is named in the held text as concurrent
work; GRACE, an external step-level discriminator, stands
in its related work — named at 81.3.1, not filed.

## Filing

Chapter 81. Nine concepts 1.2.808–1.2.816 (contrastive
decoding for reasoning; the logit-space reformulation; the
ratio form; the expert–amateur gap; the partially-trained
amateur; the amateur as a prompt state; contrastive
ranking; the error trade; the copying reduction), no
foundation, no held concept revised, no word coined.
Cluster AT EXTENDED through the contrast line — its
seventeenth paper, the founding shape (two models) in its
second filing, spent on a new domain; no new shape of
reference, the seven standing. Cluster J weighed and NOT
joined — the walk's tenth weighing, and the fullest since
the crossing: generation steers entire; the ranking mode
meets two of the standing condition's clauses as never met
outside 1.2.716 (the reference genuinely distinct — a
second model; the signal read out and consumed as a score)
and fails the third — the verdict's evidence must lie
beyond the judged object, and the ranking's evidence is
the amateur's likelihoods, nothing outside the pair
consulted. The falsifiable edge stands at Q288. Three
stated machines (the CD decoding machine, the contrastive
ranking machine, the error-census machine) → 247 held.
Questions Q287 (the gap question), Q288 (the ranking
question), Q289 (the trade question), Q290 (the unpublished
amateur question). Restructuring: none due — the filing
stands four concepts short of the 820 trigger.

## House check (81.1.3, True/verified)

47 declarations through the harness (p063.check), 47 PASS,
0 hand-scripted check lines. The cells are honest; the
failures are all in the summarizing layer (81.1.4): Table
12's guided-row averages overstate (β = 0.5 means 73.475,
printed 74.9; β = 1.0 means 73.075, printed 74.5; the β = 0
row exact at 72.4); Table 6's GSM8K deltas overstate (13B
+5.5 printed for +5.3; 30B +8.1 for +7.8 — and §1's "up to
8 absolute percentage points" traces to the +8.1); Table
21's deltas are each off by 0.2 in opposite directions, on
a TriviaQA key the paper's own footnote impeaches. Also
carried: Tables 3 and 6 print unreconciled greedy baselines
(17.0/35.2 vs 17.4/35.3; Table 30 follows Table 6); Table
3's β = 1 collapse at 65B (44.6 < greedy 51.0) is
unremarked in the prose; the headline 1.5B amateur's
weights are unpublished (the reproducibility statement
concedes it). Hand work, named and held: verify_tables.py
(the full recomputation record — Table 9's averages, Table
24's harm, Table 30's pair, Table 33's checkpoint gain,
Table 3's two ends), refs_frontier.py (the bibliography's
36 references), and the tables read from the text layer
entire (the HTML table extraction is fragmentary at 1–3
rows apiece). **Instrument finding of the pass: the
harness's arith parser is positional — it evaluates a
line's first binary operation and compares the result
against the line's third and fourth numeric tokens, so a
multi-term sum is not checked as written. Probed with
controlled lines (p063/probe_grammar.sh): the true
'8 + 20 + 21 + 3 == 52' FAILS and '1 + 2 + 100 == 103'
passes for the wrong reason. Every sum in p063.check is
therefore declared as a chain of two-term steps. The
finding reaches back: earlier checkfiles' multi-term
declarations (P062's confusion-matrix sums among them) were
not verified by the harness as written; those filings stand
on their passes' hand work where it covered the same sums.
New moat-prep v2 backlog item, filed in the mastery entry
and the tasks note.**

## Author check #71 (81.1.6, True/verified) — NO EVIDENCE

Four legs, all run first-hand. (1) Held paper clean on all
nine terms and 'coordinate' ×0. (2) Built tracker: "Sean
O'Brien" ×0 under either apostrophe; "Mike Lewis" ×4, all
of them Paper 061's own filing; 'Lewis' ×14 in all, the
rest bibliography bylines (Fan et al. 2018; Li et al. 2022).
(3) Twitter archive (export of 2026-11-21) searched entire
as data — 77,512 texts (29,539 tweets + 47,973 likes):
'Sean O'Brien' ×0, 'Mike Lewis' ×0, 'contrastive' ×0, the
paper's title ×0; the O'Brien hits are other people
(@lobrien, @kieraobrien, Conan O'Brien, @PaulOBrien) and
the five 'Lewis' hits are C.S. Lewis, Daniel Day-Lewis and
their like. (4) Web ×2: the first surfaces the paper
itself, its arXiv record and the first author's talk
slides; the second no tie — a Texas regatta's crew lists
carry both names, other men entire. O'Brien NEW (vector
drawn fresh at 1.5.6); Lewis RETURNING (second filing;
vector updated, not redrawn; also the queue's rank-31
co-author). Per author: True +1, Unknown +13.

## Integration and the paragraph rule

integrate_p063.py (mirrors p062's line for line, minus the
foundation insert): 17 anchored edits + concepts insert +
chapter insert. The first run stopped on its own E13
assertion — p062's researchers tail wraps "for any of
the\nsix." where the assertion expected the phrase on one
line; the builder was untouched (the failure is at
edit-construction time), the assertion was corrected to the
actual tail, and the re-run landed every edit first
attempt. Phase A build 1,869 scrolls, sha256 ab36aa08…;
paragraph rule 45/45 markers on the Phase A build and again
on the final build (p063/paragraph_verification.txt).
Extractor edits via p063/edit_extractor_p063.py (chapter
source 81; concept branch ≤816; overrides + claim-tightens
+ evidence for 81.1.1/81.1.3/81.1.6) — all six edits clean
first attempt. §4 regenerated in its standing place
(regen_section4.py, present in the flow this time); final
build sha256 9818e200…; EXPECTED_SHA re-pointed and the
extractor re-run — registry entries identical to Phase A
(the header sha alone differs). Pre-registered split
(p063/preregistration.txt, written before Phase A): EXACT
on every component — the third consecutive exact landing.

## Registry proof — TLUF solver

p063/run_tluf.sh + run_preserve_fix.sh; records
tluf_run.txt and tluf_preserve_fix.txt. Check: **ACCURATE,
assumptions: none** (counts exact: True 599 = 451 + 148;
Unknown 1,261 = 1,146 + 53 + 60 + 2). Preserve, as first
run, compared against the node's p062-before.phext — which
proved on its sha256 line to be the P061 close (2f9f24a0…,
1,833 entries), not this pass's before: it printed 36
additions ACCURATE for that pair, a true verdict on the
wrong comparison. The leg was re-run against the true
before (p063/before.phext uploaded, sha256 7e256c3b…
verified on the node): **preserve ACCURATE — 18 additions,
0 legal transitions, 1,851 unchanged, assumptions: none.**
Moat-prep arith, the extractor and the solver agree
exactly — three instruments on one registry.

## Phextura

Conversion of the post-063 tracker (work/research-post063.
phextura + conversion-report-post063.json; PYTHONPATH
pointed at the user site-packages for xxhash). Replay
(replay_p063.py, written fresh, every literal checked
against this pass): base sync CLEAN (0/0/0); transaction
18 Body inserts, 13 replaces, 0 removes; compared_diff
EMPTY over 1,956 compared scrolls (1,958 total, 2 excluded
by design); 11 keys minted, 1 bibliography insert; NI from
the transaction log 0.011029411764705883 = canonical 9/816
exactly; concepts_after_from_log 816. Shadow ADVANCED
(research.phextura sha256 89dfc9d4…, byte-identical pass
copy research-post063.phextura.shadow) BEFORE validation.
The first validate.py run failed char accounting (delta
207,528 vs expected 47,412): the validator reads its
expectation from a report file and had defaulted to a stale
work/conversion-report.json — 47,412 = 12 × an earlier
pass's rewrites, while 207,528 = 12 × this pass's 17,294
exactly. Re-run with --report work/conversion-report-
post063.json: **validate.py GREEN (exit 0: content
accounted 1,869/1,869, char accounting exact 207,528;
L1 19,478 refs 0 dangling; L2 821 refs 0 failed; warrant
targets clean; checksum OK 4ccdf4b1…).**

## Mastery entry 56 — WRITTEN, BUILT, PUBLISHED, BLOB-VERIFIED

Entry text p063/mastery_entry56.txt; source backed up to
p063/mastery-source.pre063.json; appended as a dict
(paper / arxiv / date / text). mastery.phext rebuilt: 56
entries, 478,085 B, sha256 10c5f036…, --check CURRENT.
Published via push_tree.py ONLY to wbic16/agi@exo: commit
57baada263a92483fcb2932fddda619244af7048, parent 52da689f
(entry 55's commit — chain unbroken). Remote blob verified
via the git trees API: mastery.phext
20ee909b1e2260fb3d081d45d2003ab5580f93b0, size 478,085 —
identical to the local git hash-object and byte count.

## Cost profile — the leg's second purpose

Network: 1 arXiv HTML fetch (held entire) + the arXiv
record identification + 2 author-check web searches
(GitHub API/SSH = house infrastructure). Held text 43,220 B
against a 33-line census. House check: 47 declarations, 0
hand-scripted check lines; hand work named and held as
scripts (verify_tables.py, refs_frontier.py, table reading
from the text layer). **Fallbacks exercised: the
pre-processor's refs leg returned 0 on the unnumbered
author–year bibliography (v2 backlog #1 — NO panic this
pass; the multibyte defect of leg 23 did not trigger), so
references and frontier stand as named hand work over
refs_frontier.py, its probable tier hand-verified entire —
seven probables, all true, settled by title identity;
chain-of-thought and self-consistency confirmed absent from
the queue by direct search rather than assumed missed
matches. The check harness's arith grammar was probed
before use (above) and the checkfile written in the shapes
the probe verified. Phase A arithmetic source: moat-prep
arith (arith_phaseA.txt, reading the pre-regen lists at the
P062 close exactly as the flow predicts) plus the
extractor; pre-registered split result: EXACT, every
component (third consecutive). Runs: prep 1, check 3 (the
18/20 first run that exposed the parser defect, the grammar
probe, the 47/47 run), author check 4 legs, integrate 2
attempts (the first stopped on its own assertion, nothing
applied), builds 2, extractor edits 1 + runs 2, TLUF 3
(check + two preserves, the first against the node's stale
before-file), conversion 1, replay 1, validate 2 (the first
against the validator's stale default report), mastery
build 1 + push 1 + verification 2 calls, queue marking 1,
tasks rebuild 1. Next leg: rank 28 ("Beyond Parameters:
Exploring Virtual Logic Depth for Scaling Laws",
arXiv:2506.18233, cited by Ch 56).
