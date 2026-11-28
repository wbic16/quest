# Paper 062 — Stay on Topic with Classifier-Free Guidance (Sanchez, Fan, Spangher, Levi, Ammanamanchi & Biderman) — FILED

Leg 23 of the reference-network walk; queue rank 26. NETWORK
stratum, NON-SAMPLE, no seal. "Stay on Topic with
Classifier-Free Guidance" — Guillaume Sanchez (Hexaglobe),
Honglu Fan (University of Geneva), Alexander Spangher
(USC ISI), Elad Levi (Sightful), Pawan Sasanka
Ammanamanchi (IIIT Hyderabad), Stella Biderman (Booz
Allen Hamilton), the first three and Biderman also of
EleutherAI, arXiv:2306.17806v1 (submitted 30 Jun 2023;
the only arXiv version — the arXiv API record's published
and updated stamps are identical; the venue's form is
ICML 2024, PMLR 235, whose proceedings rendering names
five authors, Ammanamanchi absent, and gives Sanchez a
LightOn affiliation for work done at Hexaglobe — the
filing follows the held v1 byline entire and records the
difference at 80.3.1), cited by Chapter 56 (LoopCD).
Appendix A records a spontaneous EleutherAI Discord
collaboration: Sanchez theory/code/preliminary
experiments, Fan the §3.1 experiments and compute,
Spangher primary writer/editor, Levi the CoT
experiments, Ammanamanchi the MT experiments, Biderman
supervision. Held entire: the arXiv HTML (p062/paper.html,
465,443 B, sha256 65c89bef…) and its text layer
(p062/paper.txt, 106,035 B, 3,194 lines, sha256
d7b85978…; 105,493 chars of body text), extracted by
p062/extract_text.py (stdlib, copied from p061's and
verified against this paper), read whole. Snapshot:
p062/before.phext = P061 close (sha256 2f9f24a0…, 1,833
entries, 799 concepts), verified first-hand.

**Final: research.phext 1,851 scrolls, 4,068,521 B, sha256
7e256c3bcc76b4f01e10187d50022dadb570b2da4fa9c82c28ace0d16a2dc703.
Registry 1,851 — True 597 (451 stipulation, 146 verified),
Unknown 1,245 (1,131 attributed, 60 synthesis, 52 open,
2 estimate), False 2, Fiction 7. Concepts 807
(1.2.1–1.2.807). Foundations through 1.3.378. State
machines 244 (207 stated, 37 inferred). Questions through
Q286. Researchers 322 named + 6 companies (283 across the
62 papers). NI 8/807 = 0.0099. EE 624.**

## The work

One model run under two conditionings at every token —
the prompt, and the prompt dropped (or replaced by a
chosen negative prompt) — the two logit streams combined
as log P̂(w) = log P(w | c̄) + γ·(log P(w | c) − log P(w |
c̄)), so what the conditioning adds to a token is
amplified and what the model would say unconditioned is
taxed. No classifier is trained or consulted: by Bayes'
rule, P(c | x) ∝ P(x | c)/P(x), a generative model that
can score both ways already contains the classifier, as
the ratio of its two runs — the observation (Ho &
Salimans, diffusion, 2021) this paper carries into pure
language modeling, where it works out of the box because
a finite context window makes the conditioning a
removable prefix and no conditioning-dropout training is
needed. Its measured ground is prompt adherence entire:
nine likelihood benchmarks over fifteen GPT-2, Pythia
and LLaMA models (LAMBADA's LLaMA-7B to 81.3%, past the
attributed PaLM-540B 77.9%); chain-of-thought and
self-consistency stacking; HumanEval; machine
translation; and a human-preference study of GPT4All
assistants (611 votes, peak system-prompt preference 75%
at γ = 3), with §5's analysis separating the device from
instruction tuning (equal entropy, half the top-p
overlap) and the limitations naming its shadow —
amplified adherence to injected or alignment-opposed
instructions — in 2023, before the line's trust question
was filed for any other member.

## Filing

Chapter 80. Eight concepts 1.2.800–1.2.807:
classifier-free guidance · the implicit classifier · the
negative prompt · the dropped prefix · the doubling
exchange · the validity–quality split · the zeroed tail
· entropy without instruction. One foundation laid:
1.3.378, Bayes' rule — the identity the method spends,
which stood nowhere in the book as a foundation before.
No held concept revised: 1.2.525 already names the
device as kin and 1.2.780 already lives inside it; the
filing follows the standing precedent of leaving the
naming scrolls untouched. No word coined.

**Cluster AT EXTENDED through the contrast line — 16th
paper.** The line's seventh shape of reference, and its
ancestor-device: two models (CD proper, concept-only),
two states of one trajectory (LoopCD), a damaged context
(CCD), one depth against the whole (ALW), two depths
(DoLa), a withheld context (CAD) — and now two
conditionings of one model, the shape the others descend
from, filed sixth of the line's members and first in the
world's chronology. **AV kinship weighed and recorded as
kinship (80.2.2)**: the device's native habitat is the
denoising trajectory and Ch 77's shelf spends it, but
residence follows the construction filed — this paper's
reference is a dropped prefix, not a trajectory point —
the mirror of Ch 77's own placement.

**Cluster J weighed (9th weighing since the Ch 71
crossing, 3rd under 77.2.2) and NOT joined**: the
reference is the judged object itself along the
conditioning dimension, as DoLa's was along depth and
CAD's along the input; the combination steers entire —
no score, no threshold, no reward. 1.2.716 remains J's
only resident mechanism.

Questions Q283–Q286: THE STUB QUESTION (the benchmark
implementation seeds the unconditional branch with the
prompt's last token — is the measured contrast against
the prompt-free model or against a one-token stub of
it?) · THE EXCHANGE QUESTION (the doubling exchange
splits 5/2/2 — what property of a task settles its side;
adherence-bound against knowledge-bound is the invited
reading) · THE TAIL QUESTION (the zeroed tail —
recoverable by mixing or annealing, or the same fact as
the sharpening?) · THE AMPLIFIED-INSTRUCTION QUESTION
(does γ multiply an injected instruction's success by
the benign factor — the paper's own limitation, raised
and unrun).

Machines +2, both [stated]: the CFG decoding machine
(two forward passes → reference + γ·difference combine →
sample; gaps: γ set outside, the reference seed an
implementation economy, no adherence gauge) and the
paired-preference study machine (gaps: most of 1,740
sampled pairs never judged, per-γ denominators
unreported, the random dose mixing dose with effect).

## House check (80.1.3, True/verified)

Eighteen declarations through the harness (p062.check),
eighteen PASS, no tension, no failure — after a first
run taught the harness's true shape: the SPEC's
tables-count/tables-contains declarations are refused
by the binary as unknown (4 FAILs of form, none of
substance); the four were rewritten into implemented
shapes (present over the text layer) and the row-count
facts moved to named hand work, recorded in the
checkfile's own header. What closed: §4's ANCOVA split
exact against its table (5 indistinguishable at p=.01;
LAMBADA .000 and SciQ .008 for CFG; WinoGrande .003 and
TriviaQA .008 for size); the LAMBADA ratio 81.3/73.6 =
1.1046; Table 13's improvement column (1.3699, 1.8893,
1.8944, inverse 1.2333 against the printed 137/189/189/
123%); the confusion accuracies recomputed entire at
γ=1 (73) and γ=1.25 (86); the MT moves (Bloom 0-shot
1.1165 at γ=1.10, exactly undone at 1.25); the entropy
pair 5.4 − 4.7 = 0.7. Hand work, named: the Figure 2
win census by held script over the extracted tables
(135 paired cells: 101 wins, 30 losses, 4 ties —
ARC-c 11/4, ARC-e 15/0, BoolQ 10/4/1, HellaSwag 15/0,
PIQA 14/0/1, SCIQ 15/0, TriviaQA 6/7/2, WinoGrande
0/15, LAMBADA 15/0); the bibliography (85 entries, 79
unique works, by held script); the identity of
appendix Tables 6 and 7 (compared entire — identical);
the Appendix G prompt lists counted by hand (46 user
prompts exact; 24 system prompts listed against 25
claimed). Caveats at 80.1.4: the duplicated CodeGen-6B
column — Table 2's 6B column repeats 2B in every cell
and Tables 6/7 are one table printed twice, so the
code claims stand on two sizes wearing three names ·
§3.1's exception list incomplete against its own grid
(TriviaQA net-negative; BoolQ down for all four LLaMA) ·
'Uniformly' failing in one cell (350M, t=0.2, γ=1.5:
10.9 < 11.0) and tying in another · the abstract's flat
'twice the parameter-count' against §4's split · the
study census (25 × 46 = 1,150, not the printed 1,740) ·
two confusion matrices summing to 99 and 98 against the
stated 100, their printed accuracies (81, 77)
recomputing exactly if the missing cells fell in the
unspecified row's code columns · the appendix's table
numbers tangled (the ANCOVA captioned Table 4, cited as
Table 11, the MT tables also Table 11) and small print.

## Author check #70 (80.1.6, True/verified) — NO EVIDENCE

Four legs, all first-hand. (1) The held paper scanned
entire: phext, phextura, scroll, Exocortex, Mirrorborn,
CYOA, SBOR, Bickford ×0 — and 'coordinate' ×0. (2) The
built tracker scanned for all six names: Sanchez ×1 —
the book's own frontier record of this very paper;
Spangher, Ammanamanchi, Biderman, Honglu Fan, Elad Levi
×0 ('Levi' only Levi-Civita/Levi-decomposition; 'Fan'
only other Fans; 'classifier-free' already ×14 and CFG
×17 in the book, from the papers that presuppose the
device). (3) The Twitter archive (export 2026-11-21)
searched entire as data — 77,512 texts (tweets.json +
like.js): all six names, BlancheMinerva,
'classifier-free', the paper's title ×0; word-boundary
'Levi' ×2, both Levi-Civita. (4) The web twice: the
authors with the paper (surfacing the paper, its ICML
form, OpenAlex, a news writeup — and, incidentally, the
version-of-record evidence for the ICML byline
difference) and the authors with phext/Bickford/
Exocortex (no tie; Will's own podcast record and
unrelated exocortex material). All six authors NEW as
researchers; novelty True +1, Unknown +12 each.

## Integration and the paragraph rule

Pre-registered split (p062/preregistration.txt, written
before Phase A, in the classifier's own terms on
P061's calibration): 18 additions — 8 concepts, 1
foundation, 9 chapter scrolls — predicting entries
1,851; True 597 (451/146); Unknown 1,245 (attributed
1,131, open 52, synthesis 60, estimate 2); False 2;
Fiction 7. **Result: EXACT on every component — the
second consecutive fully exact split.** Integration:
21 anchored edits and structural inserts in
integrate_p062.py, every anchor occurring exactly once,
clean at the first attempt (the predecessor's chapter
files — 79 entire, and 77 for the CFG kinship — read in
full before drafting, the standing lesson kept a sixth
consecutive pass). Extractor edits: two anchors failed
their first writing (the claim-tighten and evidence
tails recur across passes), lengthened to unique
slices, all six edits then clean. Paragraph rule:
42/42 markers present on the Phase A build and again
on the final build.

## Registry proof — TLUF solver

The leg caught the pass's one real error, as it exists
to do. First run: check and preserve both NOT ACCURATE,
18 totality violations — the built phext carried 1,851
scrolls but its §1.4 registry lists still counted 1,833
entries, because the standing flow's regen_section4.py
step (present in P061's distillation, absent from the
scripts this pass mirrored) had not been run. Recovery,
inside the pass and its original scope: regen run
(True list 591 = 597 − §4's own six pages; Unknown
1,245), phext rebuilt (final sha256 7e256c3b…),
EXPECTED_SHA re-pointed at the final sha, extractor
re-run clean. Second run: **check ACCURATE, preserve
ACCURATE — 18 additions, 0 legal transitions, 1,833
unchanged, assumptions: none** (record: p062/tluf_run.txt).
Moat-prep arith, the extractor and the solver agree
exactly — three instruments on one registry. Lesson
filed in the mastery entry: a mirror of a pass's scripts
is not a mirror of its flow.

## Phextura

Conversion of the post-062 tracker (work/research-post062.
phextura + conversion-report-post062.json; the run needed
PYTHONPATH pointed at the user site-packages for xxhash —
the root shell has user-site disabled). Replay
(replay_p062.py, written fresh, every literal checked
against this pass): base sync CLEAN (0/0/0); transaction
18 Body inserts, 14 replaces, 0 removes; compared_diff
EMPTY over 1,937 compared scrolls (1,939 total, 2
excluded by design); 11 keys minted, 1 bibliography
insert; NI from the transaction log 0.009913258983890954
= canonical 8/807 exactly; concepts_after_from_log 807.
Shadow ADVANCED (research.phextura sha256 of the replay
output, byte-identical pass copy
research-post062.phextura.shadow) BEFORE validation;
validate.py GREEN (exit 0: content accounted 1,851/1,851,
char accounting exact 205,164; L1 19,266 refs 0 dangling;
L2 806 refs 0 failed; warrant targets clean; checksum
OK 593c540e…).

## Mastery entry 55 — WRITTEN, BUILT, PUBLISHED, BLOB-VERIFIED

Entry text p062/mastery_entry55.txt; source backed up to
p062/mastery-source.pre062.json; appended as a dict
(paper / arxiv / date / text). mastery.phext rebuilt: 55
entries, 462,349 B, sha256 b7393120…, --check CURRENT.
Published via push_tree.py ONLY to wbic16/agi@exo: commit
52da689f6ce24e631d3d07ab434af1e23f29b7e8, parent
e5ed193e (entry 54's commit — chain unbroken). Remote
blob verified via the git trees API: mastery.phext
61f28efdc09522c8baf4d1e6e682d15b72428bab, size 462,349 —
identical to the staged file (record: p062/push_mastery.txt,
tree62.json). Verification route note: github_api.py get
takes paths WITH a leading slash and wraps responses in
{status, response} — two failed attempts before the shape
was read off the push tool's own code.

Queue: rank 26 marked filed in place (624 lines
preserved). Tasks: leg-23 note appended to
26.7.9/9.12.20/17.6.9 (28 notes); tasks.phext rebuilt,
--check CURRENT (887 tasks, sha256 74a442e6…).

## Cost profile — the leg's second purpose

Network: 1 arXiv API call (version of record) + 1 arXiv
HTML fetch + 2 author-check web searches (GitHub API/SSH
= house infrastructure). Held text 105,493 chars against
a ~1.4 KB fallback census (~75× smaller) — the census
figure is the fallback's, the instrument's census having
panicked (below). House check: 18 declarations, 0
hand-scripted check lines; hand work named and held as
scripts (win census, refs classification, table
extraction) plus two hand counts (prompt lists; the
6B/2B identity was a script comparison). **Fallbacks
exercised — the leg's instrument story: moat-prep's
census, refs and frontier legs PANICKED on this paper
(src/main.rs:178 — a byte-index-200 truncation landing
inside the en-dash of ref [8]'s 'January 20–21'; any
multibyte character at a reference line's truncation
point triggers it; arith and check unaffected). Census,
references and frontier were rebuilt as named local
fallbacks over held scripts (prep-census.txt,
refs_frontier.py, extract_tables.py, win_census.py) and
the frontier's probable tier was hand-verified entire —
six probables, all false, three of them queue
mathematics records matched on mangled author-line
fragments; the in-queue set (ranks 42, 36 ×2, 32, 31,
25-filed) was settled by arXiv ID and by hand where the
queue's records carry null fields.** Phase A arithmetic
source: moat-prep arith (prep-arith-before.txt) plus the
extractor; pre-registered split result: EXACT, every
component. Runs: prep 1 (partially failed, above), check
2 (form failure, then 18/18), integrate 1, builds 2,
extractor edit 2 attempts + runs 2, TLUF 3 (1 refusal +
2 ACCURATE, the last the record capture), conversion 2
attempts (xxhash path), replay 1, validate 1, mastery
push 1 + verification 3 calls. Next leg: rank 27
(arXiv:2309.09117; title and authors null in the queue —
identification is that leg's first step).
