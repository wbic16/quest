# Paper 061 — Trusting Your Evidence: Hallucinate Less with Context-aware Decoding (Shi, Han, Lewis, Tsvetkov, Zettlemoyer & Yih) — FILED

Leg 22 of the reference-network walk; queue rank 25. NETWORK
stratum, NON-SAMPLE, no seal. "Trusting Your Evidence:
Hallucinate Less with Context-aware Decoding" — Weijia Shi,
Xiaochuang Han, Mike Lewis, Yulia Tsvetkov, Luke
Zettlemoyer, Scott Wen-tau Yih (University of Washington;
Meta AI; Allen Institute), arXiv:2305.14739v1 (submitted
24 May 2023; the only arXiv version; NAACL 2024 short
paper, anthology 2024.naacl-short.69, pp. 783–791; code
github.com/xhan77/context-aware-decoding), cited by
Chapter 56 (LoopCD), whose canonical concept 1.2.525 has
named this method as a weak-reference source since the
country's founding filing. Held entire: the arXiv HTML
(p061/paper.html, 140,217 B, sha256 6a936e12…) and its
text layer (p061/paper.txt, 32,915 B, 930 lines, sha256
1abe8a89…; 32,800 chars of body text), extracted by
p061/extract_text.py (stdlib), read whole. Snapshot:
p061/before.phext = P060 close (sha256 78771364…, 1,814
entries, 790 concepts), verified first-hand.

**Final: research.phext 1,833 scrolls, 4,026,578 B, sha256
2f9f24a02df00fc3905ed2436ffff8f8e4846956b32808488191d45599ad1e36.
Registry 1,833 — True 594 (450 stipulation, 144 verified),
Unknown 1,230 (1,117 attributed, 60 synthesis, 51 open,
2 estimate), False 2, Fiction 7. Concepts 799
(1.2.1–1.2.799). Foundations through 1.3.377. State
machines 242 (205 stated, 37 inferred). Questions through
Q282. Researchers 316 named + 6 companies (277 across the
61 papers). NI 9/799 = 0.0113. EE 621.**

## The work

One model run twice at every token — once with the
context, once with it withheld — and the two logit streams
combined as (1 + α)·log p(y | c, x, y<t) − α·log p(y | x,
y<t), so the context's own contribution to each token,
the context–token pointwise mutual information, is
amplified and the model's prior — modelled, by the
paper's central device, as the very distribution the model
gives when its evidence is withheld — is taxed. No
training, no second model: the reference that contrastive
decoding requires (a weaker model, 1.2.525) is manufactured
here by withholding the evidence from the same model. Its
measured ground is faithfulness: summarization held to its
documents (CNN-DM, XSUM; four model families, seven
sizes) and knowledge-conflict tasks on which the context
must override what pretraining taught — MemoTrap, where
the memorized completion is a trap, and NQ-Swap, where the
context's entity has been swapped and the swapped answer
is the gold. The conflict gains are the paper's largest
(NQ-Swap to 3.93x over regular decoding; MemoTrap to
1.96x), and they grow with model size across seven OPT
sizes. The paper's own concessions stand in the chapter:
the method amplifies whatever the context says; the trust
is a premise, not a finding.

## Filing

Chapter 79. Nine concepts 1.2.791–1.2.799: context-aware
decoding · the context-free prior · the context–token PMI
· the adjustment level · the independence cancellation ·
the knowledge conflict · the entity-swap test · the
memorization trap · the trusted-context presumption. One
foundation laid: 1.3.377, pointwise mutual information —
the quantity the method spends, which stood nowhere in
the book before. No held concept revised: 1.2.525 already
names CAD as a weak-reference source, and the filing
follows Paper 056's precedent of leaving the naming
scroll untouched. No word coined.

**Cluster AT EXTENDED — 15th paper.** And this filing's
synthesis act (79.2.2 + the concept-map append; moves
nothing, merges nothing): the contrast line is NAMED a
sub-country of AT. Five chapter filings over six shapes
of reference — contrastive decoding proper's two models
(concept-only at 1.2.525; its paper queued at rank 31),
CCD's two states of one trajectory, LaDiR's damaged
context, DoLa's two depths, ALW's one depth against
itself, and now CAD's one model under two inputs. CAD's
shape: the reference is a counterfactual — what this
model would say unread — manufactured by withholding the
evidence.

**Cluster J weighed (8th weighing since the Ch 71
crossing) and NOT joined**, under 77.2.2's refinement:
the reference is the judged object itself along the input
dimension, as DoLa's was along depth; the PMI adjustment
steers token choice — no score, no threshold, no reward.
The context is genuinely external but is amplified
arithmetically, never consulted for a verdict. 1.2.716
remains J's only resident mechanism.

Questions Q279–Q282: THE TRUST QUESTION (NQ-Swap's gold
answer is a planted falsehood; CAD's largest wins are
wins at repeating it — faithfulness and obedience are one
mechanism) · THE CONTAMINATED PRIOR QUESTION (both
distributions condition on y<t, which CAD itself
generated under the adjusted distribution — the "prior"
taxed late in a generation is partly the method's own
earlier output) · THE ADJUSTMENT QUESTION (α is one
hand-set scalar per task family on a rising curve; can
the strength be measured at run time, as DoLa's dynamic
selection measures the other half?) · THE GROWTH QUESTION
(conflict gain grows with OPT size across seven sizes —
prior strengthening, or context-attention weakening?).

Machines +2, both [stated]: the CAD decoding machine (two
forward passes → (1+α)/−α logit combine → sample; gaps:
α set outside, the trust decision upstream, the second
pass's cost nowhere stated) and the entity-swap
construction machine (gaps: random replacement
unseeded/unrecorded; grades obedience, not knowledge).

## House check (79.1.3, True/verified)

14 declarations, 14 PASS / 0 TENSION / 0 FAIL
(p061/p061.check; run record p061/checkfile_run.txt).
Exact: factKB 87.8/76.8 = 1.1432 (the abstract's 14.3%);
GPT-Neo 20B MemoTrap 57.3/37.1 = 1.5445 (printed 54.4%);
NQ-Swap 36.8/16.1 = 2.2857 (printed 128%); the
independence coefficient identity (1+α) − α = 1. Hand
counts (named hand work): Table 2 win census 48/48 CAD >
Regular; Table 3 22/24 (both losses FLAN-T5 on original
NQ — 81.8→80.3 at 3B, 85.5→82.5 at 11B — the exception
the paper itself names and explains by NQ standing in
FLAN's instruction tuning); bibliography 34 entries (HTML
ltx_bibitem count).

Caveats (79.1.4): §4.1's LLaMA-30B CNN-DM prose
percentages fail against Table 2 — ROUGE-L "21%"
recomputes 23.3% (25.8→31.8), BERT-P "7.8%" recomputes
4.2% (88.5→92.2); factKB 14.3% exact; no other row yields
the printed pair (the shape of percentages carried from
an earlier draft of the table). The introduction's "2.9x"
has no referent (NQ-Swap ratio 3.93x, MemoTrap 1.96x, no
average produces it). §4.2 prints "λ=0.5" where the
symbol is α. Figures 2–3 trends figure-carried,
attributed. Small print: Table 4 caption "contrast-aware
decoding"; heading "Qualitative analyais"; Table 1
caption "illustation"; Table 3 rounds GPT-Neo 2.7B to
"3B". Generation runs not rerun; scores attributed.

## Author check #69 (79.1.6, True/verified) — NO EVIDENCE

All four legs. (1) Held paper clean on all nine terms AND
'coordinate' ×0 — the first recent held paper with none.
(2) All six full names ×0 in the built tracker before
this chapter (the book's Shis/Hans are other people;
Zettlemoyer/Lewis ride only in the queue's rank-31
record). (3) Twitter archive (tweets.json + like.js
parsed as data): all six names + handles swj0419/xhan77
×0 in tweets and likes; 'yih' substrings are t.co
shortlinks and @yihyunCS (another person); the single
'context-aware' like is an unrelated grammarly-style
post. (4) Web ×2: no tie; surfaces the group's own record
(ACL Anthology, Han's page) and survey citations. All six
authors NEW to the book; vectors drawn fresh at 1.5.6.
Novelty per author ×6: True +1, Unknown +13.

Frontier (79.3.1): 34 references, classified by hand
entire (the refs leg returned 0 — author–year list).
2 in-queue: Li et al. 2022 (contrastive decoding itself)
rank 31, queued; Ho & Salimans 2022 (classifier-free
diffusion guidance, arXiv:2207.12598) rank 32, queued.
Collision rejected on the record: rank 26 is Sanchez et
al.'s "Stay on topic with classifier-free guidance," a
different work; the queue's Chens/Zhangs/Lius/Hos are
other people/fields; its Holtzman is the HellaSwag
co-author, not the degeneration paper. 32 new (would-be
ranks 625–656). 0 already filed.

## Integration and the paragraph rule

p061/integrate_p061.py (mirrors p060's, minus its pass-log
and revision edits) — all 18 anchored edits + concepts
insert + foundation insert + chapter insert landed FIRST
ATTEMPT. Backups: build_research_phext.pre061.py,
epistemic/extract_registry.pre061.py. Phase A build 1,833
scrolls sha256 98673f1f… (p061/phaseA_sha.txt); paragraph
rule 43/43 on Phase A and re-verified 43/43 on the final
build (p061/paragraph_verification.txt). Extractor edits
via p061/edit_extractor_p061.py (CHAPTER_SOURCE 79;
concept branch ≤799; overrides + CLAIM_TIGHTEN + evidence
for 79.1.1/79.1.3/79.1.6); §4 regenerated
(regen_section4.py); EXPECTED_SHA re-pointed to the final
sha and the extractor re-run — registry identical to
Phase A. Final phext: 1,833 scrolls, 4,026,578 B, sha256
2f9f24a02df00fc3905ed2436ffff8f8e4846956b32808488191d45599ad1e36
(p061/final_sha.txt).

## Registry proof — TLUF solver

p061/run_tluf.sh; p061/tluf_run.txt: check ACCURATE /
preserve ACCURATE, assumptions: none — 19 additions, 0
transitions, 1,814 unchanged. moat-prep arith agrees to
the entry: three instruments, one registry.

**Pre-registered split (p061/preregistration.txt): EXACT
on every component** — predicted and measured: entries
1,833; True 594 (450/144); Unknown 1,230 (1,117/60/51/2);
False 2; Fiction 7; concepts 799; NI 9/799 = 0.0113. The
first fully exact split since P055; the P060 §3-heading
lesson (a §3 references scroll files attributed unless
its heading carries the standing 'Standoff references'
wording — the house's '# N.3.1 — References' files
attributed) applied BEFORE the fact: 79.3.1's heading was
checked against 78.3.1's filed form before the prediction
was written.

## Phextura

Conversion of the POST-pass tracker (the leg's true
subject, named before the run): 1,920 scrolls out, 1,833
body, 78 bibliography entries (work/research-post061.phextura;
work/conversion-report-post061.json; source sha = the
final tracker sha). replay_p061.py WRITTEN FRESH — every
literal (conversion path, syncbase, supplement text, NI
base 790, output names) verified against this pass's own
records before the run, per the standing P060 warning.
Base sync CLEAN (0/0/0: the post-060 conversion's Body
against the live shadow's Body). Transaction: 19 inserts
(9 concepts, 1 foundation, 9 chapter scrolls), 14
replaces, 0 removes. Replayed ≡ converted on all 1,918
compared scrolls (compared_diff []). 12 keys minted, 1
bibliography insert. NI from the transaction log = 9/799
= canonical exactly. Shadow ADVANCED (research.phextura
sha256 99b06ee8…) BEFORE validation; validate.py GREEN
entire against this pass's conversion report (content
accounted 1,833/1,833; char accounting exact 202,752;
L1 19,050 refs 0 dangling; L2 792 refs 0 failed; checksum
OK df1b1172…). Pass copy: p061/research-post061.phextura.shadow.
The leg that cost P060 a recovery pass ran here as a
formality — the lesson kept, once.

## Mastery entry 54 — WRITTEN, BUILT, PUBLISHED, BLOB-VERIFIED

Entry text p061/mastery_entry54.txt; source backed up to
p061/mastery-source.pre061.json; appended as a dict
(paper / arxiv / date / text). mastery.phext rebuilt: 54
entries, 447,774 B, sha256 0c28a212…, --check CURRENT.
Published via push_tree.py ONLY to wbic16/agi@exo: commit
e5ed193ef1d88cbf04bef45c3a6a49e2f9691e18, parent
8139e26a (entry 53's commit — chain unbroken). Remote
blob verified via the git trees API: mastery.phext
f9523b61a61d584bad21f1c2bec08d6d97d2b6e8, size 447,774 —
identical to the staged file (p061/push_mastery.txt).

Queue: rank 25 marked filed in place (624 lines
preserved). Tasks: leg-22 note appended to
26.7.9/9.12.20/17.6.9 (27 notes); tasks.phext rebuilt,
--check CURRENT (885 tasks, sha256 afcfe710…).

## Cost profile — the leg's second purpose

Network: 1 arXiv abs-page open + 1 arXiv HTML fetch + 2
author-check web searches (GitHub API/SSH = house
infrastructure). Held text 32,800 chars vs census 517
chars (~63x smaller). House check: 14 declarations, 0
hand-scripted check lines. Hand work named: frontier
classification entire (34 refs), win censuses x2 (48 +
24 cells), bibliography count. Fallbacks exercised: refs
leg 0 on author–year (frontier by hand entire); tables
leg returned no table extraction (values declared over
the text layer; censuses by hand); Twitter .js parsed as
data (the standing false-zero guard). Phase A arithmetic
from moat-prep arith, with the extractor and the TLUF
solver as second and third instruments — all three agree
to the entry. Pre-registered split EXACT on all
components. Step count: the standard pass shape — census,
skim, full read, frontier, checkfile, author check,
draft, 18 edits + 3 inserts (first attempt), two builds,
paragraph rule x2, solver leg, conversion, fresh replay,
validate, mastery, queue, tasks, distillation.
