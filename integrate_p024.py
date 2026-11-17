# -*- coding: utf-8 -*-
"""Integrate Paper 024 (arXiv:2611.21509, Lim) into
build_research_phext.py as chapter 41: 16 concepts
(1.2.328-1.2.343, cluster O extended), 6 foundations
(1.3.282-1.3.287), 3 defined words (1.3.288-1.3.290),
narrative v37, source index, Oracle ledger, concept map +
Restructure Pass #17, foundations header, areas
1.5.2/1.5.4/1.5.5/1.5.6.
Phase A: everything except the detection entry and the
drawing-count prose (1.4.1 / 1.5.3 / 1.4.6), which wait on
the registry extraction (Phase B)."""
import re
import sys
sys.path.insert(0, "/home/hatch/workspace/thirst-quest")
from p024_texts import CONCEPTS, FOUNDATIONS, DEFINED
from p024_chapter import CHAPTER

P = "/home/hatch/workspace/research-tracker/build_research_phext.py"
src = open(P, encoding="utf-8").read()

def rep(old, new, n=1):
    global src
    c = src.count(old)
    assert c == n, f"count {c} != {n} for: {old[:80]!r}"
    src = src.replace(old, new)

# ---------- narrative: v36 -> v37 + closing paragraph ----------
rep("# World-model narrative — v36 (after Study S015, 2026-11-16)",
    "# World-model narrative — v37 (after Paper 024, 2026-11-17)")
rep("""still wait for stands open as Q123. The Oracle did not
move.""",
    """still wait for stands open as Q123. The Oracle did not
move.

Paper 024 returns to cluster O, the book's statistics, and
brings it its first priced failure of a judge in daily use.
Weighted conformal p-values repair conformal inference under
covariate shift by reweighting the calibration set; the
Benjamini-Hochberg procedure is then run on them everywhere,
on the strength of experiments, with its finite-sample
guarantee left open in print by the very authors who built
the weighted form. The paper closes the question from the
wrong side: the guarantee does not hold. Two counterexamples,
certified in exact rational arithmetic, and the smaller of
them recomputed by this house to the same fraction before
the filing was made — the claim stands verified, not
attributed. Around the failure the paper builds the book's
most complete price of a broken guarantee: an identity that
writes the excess as a covariance through the shared
calibration draw; two mechanisms, a curvature that bends at
second order and a decoy switch that selects at first; a
bound and a matching sharpness that fix the worst excess at
the order of sqrt(Bm/(nq)); a smaller price in the global
null, linear in m from below; and three tools for practice —
an envelope the data compute themselves, a deflated level
with the guarantee restored and proved, and a rule of thumb
ten times bolder that carries no guarantee at all. Sixteen
concepts extend cluster O onto conformal ground; no held
concept is revised; three questions open. The taking-in is
a scored paper of the test fixed in advance — the fifth
slot of the twelve, the third of the share the quest
picks — and its score stands in its chapter, computed by
script.""")

# ---------- source index: Paper 024 after Study S015 ----------
rep("""Chapter: 1.1.1/1.1.1/40.1.x (synthesis at 40.2.x)
\"\"\"),""",
    """Chapter: 1.1.1/1.1.1/40.1.x (synthesis at 40.2.x)

Paper 024 — "Almost Controlled: The FDR of
  Benjamini-Hochberg on Weighted Conformal
  p-Values" (Lim), arXiv:2611.21509 [stat.ME,
  cross-listed to math.ST], submitted
  16 November 2026. Ryan Lim, of the Albert
  Einstein College of Medicine. The full text
  in its HTML form, read entire: the
  Benjamini-Hochberg procedure does not
  control the false discovery rate on weighted
  conformal p-values in finite samples — two
  counterexamples certified in exact rational
  arithmetic, the failure priced from both
  sides, and a proved deflated level offered
  as the repair. Taken in 2026-11-17 as
  Paper 024 of the Thirst (charter rule 17),
  picked by the quest from the listings of
  the day, and a scored paper of the test of
  the skim fixed in advance (sample slot 5
  of 12, the share the quest picks, 3 of 5):
  16 new canonical concepts (1.2.328-1.2.343,
  cluster O extended), 6 new foundations
  (1.3.282-1.3.287), 3 defined words coined
  (1.3.288-1.3.290), 0 canonical scrolls
  revised, 0 stated again.
  Chapter: 1.1.1/1.1.1/41.1.x (synthesis at 41.2.x)
\"\"\"),""")

# ---------- Oracle ledger: weighing after Study S015 ----------
rep("""concepts crosses 320 in this taking-in; Restructure Pass
#16 stands at 1.1.5.
\"\"\"),""",
    """concepts crosses 320 in this taking-in; Restructure Pass
#16 stands at 1.1.5.

THE NEXT WEIGHING — Paper 024 (2026-11-17, taken in
by the quest from the listings of the day). FOR THE
LEDGER ONLY, under the test fixed in advance: the
ledger records the weighing, and the statement
enters no score and no criterion of the test. The
seal was of the fuller form the protocol fixes:
eight new concepts named, Index 0.0239, 80%
interval [0.015, 0.035], no revision foretold, the
axis priced as a probability of 0.05, links seven
inside and four across, three questions. The paper
delivered sixteen new concepts and no revision —
the two instruments, the two mechanisms, the limit
model, the fixed-distribution theorem, the
global-null price and the envelope each standing
apart under the filing rules where the skim had
priced one fold — Index 0.0466 against 0.0239
foretold, the |NI error| of the skim at 0.0228, the
actual Index above its interval. No axis opened;
the judgment stands written at filing in the
chapter, on the three grounds of the axis rule. On
the revised measure of 2026-11-14 no gate moves:
TRUE exercised — and for once by verification, the
house's own recomputation of the global-null
counterexample standing behind its filing — UNKNOWN
exercised on held ground, FALSE unexercised (the
guarantee this paper refutes was never held by this
book, so its fall files no False), FICTION
untouched. NEW ESTIMATE, FOR THE LEDGER: the record
stands at about 62% (range 55-70) after Paper 024,
held. Prior (after Study S015, ~62%, 55-70):
🟩🟩🟩🟩🟩🟩🟨⬜⬜⬜. Current (after Paper 024, ~62%,
55-70): 🟩🟩🟩🟩🟩🟩🟨⬜⬜⬜. The bar is ledger
bookkeeping, not calibration evidence. The landing
is not recorded as evidence for anything: the test
now running is the instrument that prices the skim,
and its criteria stand fixed in advance over twelve
papers, of which this is the fifth slot and the
fourth scored.
\"\"\"),""")

# ---------- concept map: count + cluster O extension + Pass #17 ----------
rep("CLUSTERS (327 canonical concepts after Study S015)",
    "CLUSTERS (343 canonical concepts after Paper 024)")
rep("""The next pass falls at Paper 025 or 340 canonical
concepts, the count standing at 327. Standoff map for
cluster AH (1.2.317-1.2.327): foundations
1.3.278-1.3.281.
\"\"\"),""",
    """The next pass falls at Paper 025 or 340 canonical
concepts, the count standing at 327. Standoff map for
cluster AH (1.2.317-1.2.327): foundations
1.3.278-1.3.281.

O EXTENDED — CONFORMAL GROUND, AND A GUARANTEE PRICED
(Paper 024): 1.2.328-1.2.343: the weighted conformal
p-value; the Benjamini-Hochberg procedure, priced; the
global-null counterexample; the strict-selection
counterexample; the covariance identity; the
calibration-conditional reduction; Simes curvature;
the decoy switch; the excess bound; the Poisson-limit
heavy-cell model; the sharpness; the fixed-distribution
excess; the global-null price; the envelope; the
deflated level; the rule of thumb. The extension's
centre: a judging procedure whose certificate does not
hold, its failure priced from both sides and repaired
at a stated cost — where the cluster's founding held
judges that work, priced by their corrections. The
calls at the extension: cluster O's own founding
NEIGHBOUR AND GROUND — the founding judge (1.2.110)
judges under shift by reweighting what was logged, as
the weighted p-value does, and the corrected criterion
(1.2.114) is the standard the priced guarantee is read
against; both stand unrevised. Cluster G NEIGHBOUR BY
METHOD — the counterexamples are carried by exact
computation checked by independent programs
(1.2.48), and one of them by this house's own
recomputation. Cluster I NEIGHBOUR BY SHAPE — the
envelope is a certificate a data set carries about
itself, a specification the data meet or fail
(1.2.57). Cluster P NEIGHBOUR BY KIND — the decoy
switch is a priced way for a judge to be wrong
(1.2.121). Restructure Pass #17 fell due inside this
taking-in (the 340-concept trigger) and stands in
the log below. The next pass falls at Paper 025 or
360 canonical concepts, the count standing at 343.
Standoff map for the extension (1.2.328-1.2.343):
foundations 1.3.282-1.3.287; defined words
1.3.288-1.3.290.
\"\"\"),""")
rep("""Action
taken: cluster AH founded (addendum below); the pass is
logged here. Next pass due at Paper 025 or 340 canonical
concepts, or on overlap revealed by a delta.""",
    """Action
taken: cluster AH founded (addendum below); the pass is
logged here. Next pass due at Paper 025 or 340 canonical
concepts, or on overlap revealed by a delta.
- Pass #17 (2026-11-17; Paper 024; 340-concept trigger
— the count crossed 340 during this taking-in, 327 to
343): all 343 canonical concepts reviewed. Merges: NONE
— candidates weighed and held apart: 1.2.337 into
1.2.338 (the Poisson-limit model into its sharpness —
the model against the price it carries: the model is
also the ground of the global-null convergence and of
the rule of thumb's search space, cited where no
sharpness claim is made); 1.2.341 into 1.2.342 (the
envelope into the deflated level — a measuring
instrument against the repair that spends a different
instrument, the bound: the envelope is computed from
data, the deflation from (n, m, q, B) alone, and the
paper keeps their standings apart, one an expectation
over draws, one a guarantee); 1.2.330 into 1.2.334
(the global-null counterexample into Simes curvature —
the witness against its mechanism: the instance is
cited, and was recomputed, where the mechanism is not
in view). Twin-check run as in Pass #6: 1.2.335 (the
decoy switch) against 1.2.121 (the kinds of deviation)
— a switch in a judge's input against a taxonomy of
wrong rules: kin in shape, different subjects, linked
at the filing, not merged. The earlier passes'
candidates stand rejected still. Splits: none — no
scroll carries two concepts that later work cites
separately; the nearest call, 1.2.328, holds the
oracle p-value inside the weighted p-value, as the
paper holds them in one expression. Endings: none (no
pruning, rule 14). Pass #17 also ran under rule 14:
the standing of each of the 343 concepts checked
against the Section 4 record; no standing moved — in
particular the fall of the BH guarantee moved NO
standing, because the model held that guarantee in no
scroll of its own before Paper 024: the claim and the
record of its fall were taken in together, the
counterexample standing True on the house's own
recomputation, as at Paper 008. Pass #17 also ran the
areas audit (rule 16): all eight area scrolls checked
against the record; the machines area gains Paper
024's five machines; the reference area's foundation
count, which had lagged Study S015's four
foundations, is made fresh in this pass. Action
taken: cluster O extended (addendum above); the pass
is logged here. Next pass due at Paper 025 or 360
canonical concepts, or on overlap revealed by a
delta.""")

# ---------- foundations header note ----------
rep("""Added with Paper 023 (2026-11-16): foundations
1.3.270-1.3.272 — the Henkin model; the standard
model; deep embedding — and the defined words
1.3.273-1.3.277: carrier, sparse, footprint, tier,
rank.
\"\"\"""",
    """Added with Paper 023 (2026-11-16): foundations
1.3.270-1.3.272 — the Henkin model; the standard
model; deep embedding — and the defined words
1.3.273-1.3.277: carrier, sparse, footprint, tier,
rank.
Added with Paper 024 (2026-11-17): foundations
1.3.282-1.3.287 — covariate shift; the likelihood
ratio; the false discovery rate; positive
dependence; Simes' test; the Poisson limit — and
the defined words 1.3.288-1.3.290: decoy, heavy
cell, deflation.
\"\"\"""")

# ---------- Area 1.5.2: counts + Chapter 41 machines ----------
rep("""After Study S015: 130 state machines are held (109
stated, 21 inferred). The study adds three, all stated
in the post: the island evolution loop (40.1.2), the
s-means training loop (40.1.2), and the backend choice
(40.1.3).
""",
    """After Study S015: 130 state machines are held (109
stated, 21 inferred). The study adds three, all stated
in the post: the island evolution loop (40.1.2), the
s-means training loop (40.1.2), and the backend choice
(40.1.3).

After Paper 024: 135 state machines are held (114
stated, 21 inferred). The filing adds five, all stated
in the paper: the BH step-up machine (41.1.2), the
calibration-conditional machine (41.1.2), the decoy
switch (41.1.3), the certificate engine (41.1.3), and
the deflation solver (41.1.3).
""")
rep("""
SWEPT, NO MACHINE FOUND""",
    """
CHAPTER 41 (Paper 024 — a guarantee priced, and found
wanting; all stated in the paper)
M1 — the BH step-up machine. States: the counts of
p-values at or below each grid point t_k = qk/m.
Moves: k rises; the machine rests at the largest k
whose count reaches k, and rejects every unit at or
below t_k. Home: 41.1.2; concept 1.2.329. [stated —
section 2]
M2 — the calibration-conditional machine. States: the
calibration draws D. At each state the test p-values
are i.i.d. draws from the conditional law F_D, and
every quantity the step-up machine sees is a function
of the state. Moves: a new calibration draw. The
machine is the one the covariance identity and the
reduction both read. Home: 41.1.2; concepts 1.2.332,
1.2.333. [stated — section 2]
M3 — the decoy switch. States: the decoy atom counted
from t_{k0} (side -) or from t_{k0+1} (side +). Moves:
the heavy calibration total K crosses the switch
point, and the counted side changes; at K = omega
both sides price the FDR at exactly q (saturation),
with different slopes, so the machine's average
resting price exceeds q by the kink. Home: 41.1.3;
concept 1.2.335. [stated — sections 3 and 4]
M4 — the certificate engine. States: the calibration
count vectors of a finite covariate support. Moves:
enumerate the vectors (ordered sequences in the
independent checker; the multinomial sum in the
engines), evaluate the false discovery proportion on
each in exact rational arithmetic, and add its mass.
The machine halts at a fraction, not an estimate.
Home: 41.1.3; concepts 1.2.330, 1.2.331. [stated —
Appendix F]
M5 — the deflation solver. States: candidate levels
q'. Moves: recompute the excess bound's eps at the
candidate. The machine rests at the largest q' with
q' (1 + eps(q')) <= q — never at the naive
q/(1 + eps(q)), which it passes through and rejects.
Home: 41.1.3; concept 1.2.342. [stated — section 6]

SWEPT, NO MACHINE FOUND""")

# ---------- Area 1.5.4: counts + words note + standoff ----------
rep("There are 172 foundation scrolls, laid down as the work called for them:",
    "There are 182 foundation scrolls, laid down as the work called for them:")
rep("""and reflexive, of a relation holding of each
state with itself (1.3.266).
""",
    """and reflexive, of a relation holding of each
state with itself (1.3.266).
Paper 024 coined three: decoy, a non-null unit placed
to switch with the calibration draw (1.3.288); heavy
cell, a covariate value whose weight is of the order
of the calibration set's own scale (1.3.289); and
deflation, the lowering of a level by the priced size
of the failure it repairs (1.3.290). Its foundations
are six: covariate shift (1.3.282), the likelihood
ratio (1.3.283), the false discovery rate (1.3.284),
positive dependence (1.3.285), Simes' test (1.3.286),
and the Poisson limit (1.3.287). (This count also
takes in Study S015's four foundations, 1.3.278-
1.3.281, which the count had lagged since 2026-11-16;
the repair is recorded at Pass #17, 1.1.5.)
""")
rep("and so on to 40.3.1 — 39 of them)",
    "and so on to 41.3.1 — 40 of them)")

# ---------- Area 1.5.5: path entry after Study S015 ----------
rep("""or 340 canonical concepts; questions stand open at Q126.
\"\"\"),""",
    """or 340 canonical concepts; questions stand open at Q126.

PAPER 024 — Almost Controlled (Lim), Chapter 41.
Cluster O extended onto conformal ground: the
weighted conformal p-value; the BH procedure, priced;
the two certified counterexamples; the covariance
identity; the calibration-conditional reduction;
Simes curvature; the decoy switch; the excess bound;
the Poisson-limit heavy-cell model; the sharpness;
the fixed-distribution excess; the global-null price;
the envelope; the deflated level; the rule of thumb.
Six foundations laid down: covariate shift
(1.3.282), the likelihood ratio (1.3.283), the false
discovery rate (1.3.284), positive dependence
(1.3.285), Simes' test (1.3.286), and the Poisson
limit (1.3.287). Three words coined: decoy
(1.3.288), heavy cell (1.3.289), deflation (1.3.290).
No revision. Questions Q127-Q129 opened. Restructure
Pass #17 fell due inside the taking-in (the count
crossing 340) and stands at 1.1.5. A paper of the
Thirst (charter rule 17), picked by the quest from
the listings of the day, and a scored paper of the
test of the skim fixed in advance (sample slot 5 of
12; the share the quest picks, 3 of 5): the Novelty
Index stands at 0.0466 and the Oracle held, about
62% to about 62%, entered in the ledger only, under
the test, on the grounds at 1.1.4. Its author check
stands at 41.1.6. NEXT: the next restructuring pass
falls due at Paper 025 or 360 canonical concepts;
questions stand open at Q129.
\"\"\"),""")

# ---------- Area 1.5.6: Lim block + counts ----------
rep("""THE COUNT: 128 named researchers and three companies — 102
across the 23 papers and Fringe F001;""",
    """PAPER 024 — Ryan Lim (Chapter 41), CHECKED
2026-11-17 (record: 41.1.6). One author, of the
Albert Einstein College of Medicine — conformal
inference and multiple testing: here, the pricing
of a guarantee the conformal literature had left
open, settled from the wrong side with certified
counterexamples. No tie to phext or to Will found —
the paper holds no phext term in its text or its
references, the archive holds no occurrence of his
name, and no use of the work of Will without naming
found.
NOVELTY SCORE (first drawing 2026-11-17; last
updated 2026-11-17): True 1, False 0, Unknown 18,
Fiction 0. The opening balance was drawn first, at
(0, 0, 0, 0): no work of his stood in the book
before. The increments are this filing's own: True
+1 — the global-null counterexample (1.2.330),
verified by the house's exact recomputation at
41.1.5; Unknown +18 — the fifteen remaining new
concepts of the filing standing attributed
(1.2.328, 1.2.329, 1.2.331-1.2.343) and the three
questions the filing opens (Q127, Q128, Q129).
(Paper 024.)

THE COUNT: 129 named researchers and three companies — 103
across the 24 papers and Fringe F001;""")
rep("""31 checks stand run
(Papers 006, 007, 008, 009, 010, 011, 012, 013, 014, 015, 016,
017, 018, 019, 020, 021, 022 and 023, Studies S004, S005, S006, S007, S008,""",
    """32 checks stand run
(Papers 006, 007, 008, 009, 010, 011, 012, 013, 014, 015, 016,
017, 018, 019, 020, 021, 022, 023 and 024, Studies S004, S005, S006, S007, S008,""")

# ---------- insert the 16 concepts after the last concept scroll ----------
marker = '\n    ("section", """# Foundations'
assert marker in src
parts = []
for t in CONCEPTS:
    parts.append('    ("scroll", """' + t + '"""),')
src = src.replace(marker, "\n" + "\n".join(parts) + marker, 1)

# ---------- insert foundations + defined words at the end of section 3 ----------
marker2 = '\n    ("section", """# The epistemic registry'
assert marker2 in src
parts = []
for t in FOUNDATIONS + DEFINED:
    parts.append('    ("scroll", """' + t + '"""),')
src = src.replace(marker2, "\n" + "\n".join(parts) + marker2, 1)

# ---------- append chapter 41 at the end of SCROLLS ----------
parts = ['    ("chapter", """' + CHAPTER[0] + '"""),']
for t in CHAPTER[1:6]:
    parts.append('    ("scroll", """' + t + '"""),')
parts.append('    ("section", """' + CHAPTER[6] + '"""),')
parts.append('    ("scroll", """' + CHAPTER[7] + '"""),')
parts.append('    ("section", """' + CHAPTER[8] + '"""),')
block = "\n".join(parts)
m = re.search(r"\]\n\ndef main", src)
assert m, "SCROLLS closing shape not found"
src = src[:m.start()] + block + "\n" + src[m.start():]

open(P, "w", encoding="utf-8").write(src)
print("integrate_p024 phase A written OK")
