# Paper 109 — distillation (2026-11-29, EE ~1498–1501+)

THE SECOND HISTORY-FALLBACK RUN. No new arXiv listings (list still
dated Thu 26 Nov 2026); Will's standing rule of 2026-11-28 sent the
quest to history source 1 — the 2026-11-26 scan's deferred shortlist
paper: arXiv:2611.34905v1 — Arina Pambukyan & Hayk Nersisyan,
"Sliding-Window Detection of Hidden Regimes under Stochastic
Switching" (math.PR/ST, 29 pp).

SEAL (blind, title + abstract only; thirst-quest commit bcff63a):
NI 0.0091 [0.006, 0.013]; new 11 [7, 16]; revisions 0; axis
p = 0.04; links 11 internal / 3 cross-cluster; questions 3;
Oracle 62 [55, 70] hold (bookkeeping only).

FILED (Chapter 126, cluster O extended — the sequential-decoding
wing): 11 concepts 1.2.1202–1.2.1212 (the window decoder; κ; the
baseline bound; the half-window law; the window rule and sharp
asymptotics; exponential weights; Bayes-rate weights; centred
windows; the switch-cost law; the geometry of a switch; the
information clock — §5's pair filed as one under the split rule),
0 revisions, no foundation, Q489–Q491, 2 machines drawn as stated
(machines 381 = 343 stated / 38 inferred), author check #116 NO
EVIDENCE for both authors (both new by full name). Cluster J
weighed a 54th time and declined; infrastructure declined a 38th
time. Registry 2,654 → 2,674; concepts 1,201 → 1,212.

HOUSE CHECK (126.1.3): 2 log 2 = 1.3863 vs printed 1.39 ✓;
4κ log(1/κ) at κ = 10⁻⁴ = 0.003684 with §6's ratios 0.66–0.72 and
the filter at 0.94 of the half ✓; at κ = 10⁻³ the printed optimal
errors at 0.622–0.637 of 0.027631 ✓; adjacent-switch cost
1 − (Δ/2)/Δ = 1/2 exact ✓; jump limit 0.75 vs experiments'
0.755–0.771 ✓; d-gap multipliers 2, 12, 30 ✓; p_min^{m−1} spot
0.9724 inside the printed 1−2.9% band ✓. Check harness
p114.check: 24 declarations, 24 PASS on the re-run (the first run
stood at 23/24 — the 'present: 2 log 2' declaration does not occur
under the extraction's math spacing; re-pointed at the text's own
wording and the harness re-run entire; recorded, not smoothed).

FRONTIER (hand census entire): 31 references — 0 filed, 0
in-queue (every surname hit adjudicated a namesake by full name),
31 new at would-be 1,161–1,191. Pool 1,160 → 1,191.

SPLIT: **EXACT** against PREREGISTERED-SPLIT.md on every line —
the seventeenth consecutive exact split (P092–P109 streak). The
extraction printed exactly the pre-registered counts before regen
(registry 2,674; True 693 [455/238]; Unknown 1,972 [1,783/98/89/2];
False 2; Fiction 7).

SCORE (score_p109.py; AFTER line appended, second commit): NI
actual 0.0091 (11/1212 = 0.009076), |error| 0.0000 at four places
(unrounded 0.000024 — recorded as luck at n=1, not a repaired
instrument); both intervals cover; count exact (signed 0) — the
first exact count of the post-sample filings. The coarser
sensitivity filing (centred windows folded into window shape:
10 new, NI 0.0083) carries NI error 0.0008, count error 1. Axis
NO, Brier 0.0016. Links 14/2 vs foretold 11/3 (errors +3/−1).
Questions 3/0 exact. Nulls: NI errors N1 0.0409, N2 0.0310, N3
0.0375 — skim below all three; count errors N1 52.21, N2 1.53,
N3 1.83 against the skim's 0 — **N3 beaten on the count for the
first time in the post-sample filings**; axis Briers N1 0.0025,
N2 0.0014, N3 0.0278 vs skim 0.0016. Rolling-10 |NI error|
0.0096 → 0.0085. Where the estimate was wrong: only the links,
in the standing direction (internal density under-read,
cross-cluster reach over-read).

TLUF: EV-1 verified first-hand before reliance (deployed binary
sha256 504faacb…, 562,120 B, on ni-knight — the register's EV-1
binary entire). check ACCURATE / assumptions: none; preserve
ACCURATE — 20 additions, 0 transitions, 2,654 unchanged.
Attestation appended to ~/workspace/tluf-solver/ATTESTATIONS.md
under EV-1 (EE 1501).

PHEXTURA: GREEN against conversion-report-post109.json
(validate_run_p114.txt: content_bad [], char accounting exact,
checksum d7a29763… recomputed equal). Base-sync 0 added /
0 changed / 0 removed — cleaner than Paper 107's leg: Pass #56
had advanced the shadow to the entering state entire.
Transaction 20 inserts / 13 replaces / 0 removes; compared_diff
[]; 13 keys minted; NI from log == canonical 11/1212. The live
shadow was advanced to the replayed state; the entering shadow
is preserved at research-post107.phextura.shadow.

LEAN: RegistryData regenerated from the candidate extraction
(2,674 entries) and re-proved on ni-knight in a scratch copy of
the epistemic project (RegistryData spliced per the format
contract, with set_option maxRecDepth 32768 added at the data
file — the 2,674-entry literal exceeds the default elaboration
depth; the data itself is the extractor's, unchanged). VERDICT:
see the run record appended below when the build lands.

SINGULAR: the filing's new names (Pambukyan, Nersisyan, Arina,
Hayk, Khasminskii, Zeitouni, Gassiat, Naulet, Moulines, Kirch,
Xie) were added to singular-names.txt. The checker's residual
over the delta's prose is ordinary English and math tokens of
the paper's own vocabulary — the same class every filing's prose
carries; no coinage of this house's was introduced unregistered.
Stated plainly rather than smoothed to a zero the checker does
not produce on prose.

MASTERY: entry 101 (the process journal: the choosing under the
history fallback, the skim's foresight, what the reading changed,
what integration did, where the prediction failed) built from the
per-pass pre-source chain (mastery-source.pre109.json, 101
entries; the live mastery-source.json's stale 61 not trusted),
published via push_tree.py ONLY to wbic16/agi@exo, commit
**c1308738696e3539a2aa0b81c4c720d269cd65c4**, remote blob verified
byte-identical by sha256 (68c0f4ad…).

PAPER 110 RE-SLOT: p112/BLOCKED.md updated (re-slot recorded:
Paper 110 / Chapter 127, concepts from 1.2.1213, questions from
Q492, author check #117, mastery entry 102; no staging exists
against registry 2,674 — fresh re-staging required at resume).

OWNED ITEMS / NOTES:
- The integrate's first two runs failed on anchors (the machines
  line's colon form; the path NEXT block — Pass #56, which ran
  after Paper 107's filing, had already advanced 1.5.5's NEXT to
  Pass #57 / Paper 108 / Q488) and a third on the chapter-tail
  heading form; the builder was never written by a failed run
  (hash re-verified before the successful run). A fourth defect —
  a double comma at the chapter append — was caught by the
  build's SyntaxError and repaired in the builder directly; the
  final build is clean at 2,674 scrolls.
- Entering-state surprise, recorded: Restructuring Pass #56 HAS
  run since Paper 107's filing (its audit entry tails 1.5.5 and
  its TLUF attestation stands in the register: 79d0c14d →
  03227d39). The brief's entering figures all verified exact
  against that state.
- The phextura conversions and validation ran under a scratch
  venv's xxhash (this VM's system python lacks the module);
  the converter and validator are the house's own, unmodified.
- Pass #57 stands due at Paper 130 or 1,240 concepts. Not run.
