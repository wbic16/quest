# -*- coding: utf-8 -*-
"""Integrate Paper 023 (arXiv:2611.17884, Benzmüller & Kirchner) into
build_research_phext.py as chapter 39: 14 concepts (1.2.303-1.2.316,
cluster AG founded), 3 foundations (1.3.270-1.3.272), 5 defined words
(1.3.273-1.3.277), narrative v35, source index, Oracle ledger,
concept map, detection list, foundations header, areas
1.5.2/1.5.4/1.5.5/1.5.6.
Phase A: everything except the drawing-count prose (1.4.1 / 1.5.3 /
1.4.6), which waits on the registry extraction (Phase B).
NOTE: the section-3 insertion anchor is the end of the section-3
list itself (after the 1.3.269 scroll, before the registry section
marker) — NOT the Paper 001 chapter marker; that was the Paper 021
integration incident."""
import re
import sys
sys.path.insert(0, "/home/hatch/workspace/thirst-quest")
from p023_texts import CONCEPTS, FOUNDATIONS, DEFINED
from p023_chapter import CHAPTER

P = "/home/hatch/workspace/research-tracker/build_research_phext.py"
src = open(P, encoding="utf-8").read()

def rep(old, new, n=1):
    global src
    c = src.count(old)
    assert c == n, f"count {c} != {n} for: {old[:80]!r}"
    src = src.replace(old, new)

# ---------- narrative: v34 -> v35 + closing paragraph ----------
rep("# World-model narrative — v34 (after Study S014, 2026-11-15)",
    "# World-model narrative — v35 (after Paper 023, 2026-11-16)")
rep("""and the fleet form of that store, when it
is built, will need exactly the agreement
this talk surveys. That need stands open as
Q117. The Oracle did not move.""",
    """and the fleet form of that store, when it
is built, will need exactly the agreement
this talk surveys. That need stands open as
Q117. The Oracle did not move.

Paper 023 returns to the proving continent, and
prices a question the book had never asked its
kernels: what can a logic certify about a copy of
itself? A Bamberg formalization holds Church's
type theory as data inside Isabelle/HOL — syntax a
datatype, a Henkin semantics, a fifteen-rule
calculus — and finds the answer in two tiers.
Plain Isabelle/HOL certifies the logic without an
axiom of infinity, by a standard model with one
individual, its proof's footprint audited down to
the four places the meta-logic's choice enters.
Completeness — the property that sounds dearest —
is a first-tier theorem, and with it compactness
and model existence from consistency alone. What
costs is one consistency: the Dedekind axiom, a
single sentence with no finite model, whose two
senses of infinity the paper parts with a countable
Henkin model whose function domain is too sparse
to hold the witness. To certify that axiom, a
universe must be bought — but bought through two
small interfaces, seven assumptions on four
constants, realized in Paulson's set-theoretic
universe, and priced at the end by a rank bound:
every domain inside V_{omega+omega}. Fourteen
concepts found cluster AG; no held concept is
revised; three questions open. The taking-in is a
scored paper of the test fixed in advance — the
fourth slot of the twelve, the second of the
share the quest picks — and its score stands in
its chapter, computed by script.""")

# ---------- source index: Paper 023 after Study S014 ----------
rep("""cluster AF founded. The taking-in crossed
300 canonical concepts; Restructure Pass
#15 stands at 1.1.5.
\"\"\"),""",
    """cluster AF founded. The taking-in crossed
300 canonical concepts; Restructure Pass
#15 stands at 1.1.5.

Paper 023 — "HOL in HOL: mechanized
  soundness, completeness and consistency,
  with and without infinity" (Benzmüller &
  Kirchner), arXiv:2611.17884 [math.LO],
  submitted 13 November 2026. Christoph
  Benzmüller, of the Otto-Friedrich-
  Universität Bamberg and the Freie
  Universität Berlin, and Daniel Kirchner,
  of the Otto-Friedrich-Universität Bamberg.
  The full text in its HTML form, read
  entire: Church's simple theory of types,
  deep-embedded in Isabelle/HOL, certifies
  itself in two tiers — plain Isabelle/HOL
  without infinity; the Dedekind axiom only
  with a set-theoretic universe — and Henkin
  completeness is added over Harrison's
  self-verification of HOL Light. Taken in
  2026-11-16 as Paper 023 of the Thirst
  (charter rule 17), picked by the quest
  from the listings of the day, and a scored
  paper of the test of the skim fixed in
  advance (sample slot 4 of 12, the share
  the quest picks, 2 of 5): 14 new canonical
  concepts (1.2.303-1.2.316, cluster AG
  founded), 3 new foundations
  (1.3.270-1.3.272), 5 defined words coined
  (1.3.273-1.3.277), 0 canonical scrolls
  revised, 0 stated again.
  Chapter: 1.1.1/1.1.1/39.1.x (synthesis at 39.2.x)
\"\"\"),""")

# ---------- Oracle ledger: entry after Study S014 ----------
rep("""concepts crosses 300 in this taking-in;
Restructure Pass #15 stands at 1.1.5.
\"\"\"),""",
    """concepts crosses 300 in this taking-in;
Restructure Pass #15 stands at 1.1.5.

THE NEXT WEIGHING — Paper 023 (2026-11-16, taken in
by the quest from the listings of the day). FOR THE
LEDGER ONLY, under the test fixed in advance: the
ledger records the weighing, and the statement
enters no score and no criterion of the test. The
seal was of the fuller form the protocol fixes:
eight new concepts named, Index 0.0274, 80%
interval [0.016, 0.037], one revision foretold at
the held consistency scroll, the axis priced as a
probability of 0.12, links nine inside and five
across, two questions. The paper delivered
fourteen new concepts and no revision — the two
universe interfaces split apart under the split
rule, the footprint audit and the rank bound each
standing as instruments of their own, and the
tiered consistency standing beside the held
consistency scroll rather than over it, so the
foretold revision did not land — Index 0.0443
against 0.0274 foretold, the |NI error| of the
skim at 0.0169, the actual Index above its
interval. No axis opened; the judgment stands
written at filing in the chapter, on the three
grounds of the axis rule. On the revised measure
of 2026-11-14 no gate moves: TRUE and UNKNOWN
binning exercised on held ground, FALSE
unexercised, FICTION untouched. NEW ESTIMATE, FOR
THE LEDGER: the record stands at about 62%
(range 55-70) after Paper 023, held. The landing
is not recorded as evidence for anything: the
test now running is the instrument that prices
the skim, and its criteria stand fixed in advance
over twelve papers, of which this is the fourth
slot and the third scored.""")

# ---------- concept map: count + cluster AG ----------
rep("CLUSTERS (302 canonical concepts after Study S014)",
    "CLUSTERS (316 canonical concepts after Paper 023)")
rep("""AF. AGREEMENT WITHOUT A LEADER — the quorum
     designs and their tests (Study S014):
     1.2.295-1.2.302.
\"\"\"),""",
    """AF. AGREEMENT WITHOUT A LEADER — the quorum
     designs and their tests (Study S014):
     1.2.295-1.2.302.
AG. SELF-CERTIFICATION, PRICED IN TIERS (Paper
023) — 1.2.303-1.2.316: HOL in HOL, the deep
embedding; the two tiers of self-certification;
Henkin completeness; the one-individual model;
the footprint audit; DInf, the Dedekind axiom;
the infinity sentences; the Henkin countermodel;
the carrier obstruction; choice for free at
standard models; hol_universe; harrison_universe;
the realization in V; the rank bound. The centre
of gravity of the cluster is its own: a logic
certifying a copy of itself, priced by the
strength of the certifier — where every neighbour
cluster holds proving by what it proves or what
it checks. The calls at the founding: cluster F
NEIGHBOUR AND GROUND — the kernel (1.2.41) replays
every proof of the cluster, and its consistency
scroll (1.2.47) stands beside the cluster's tiered
consistency, unrevised. Cluster S NEIGHBOUR — a
logic held as an object with a semantics is S's
ground since Study S007 (1.2.171); the new logic
stands as data in a proof assistant, not in a
category. Clusters Q and W NEIGHBOURS BY STANDARD
— the footprint audit is judged by the kernel
standard of Q (1.2.157), and the Harrison
interface is a gatekeeper in W's pattern (1.2.211):
done declared by the check against stated
assumptions. Cluster Z NEIGHBOUR BY INSTRUMENT —
its countermodel (1.2.265) and this cluster's
(1.2.310) are the book's two countermodels. No
restructuring pass fell due at this taking-in;
the next falls at Paper 025 or 320 canonical
concepts, the count standing at 316. Standoff
map for cluster AG (1.2.303-1.2.316): foundations
1.3.270-1.3.272; defined words 1.3.273-1.3.277.
\"\"\"),""")

# ---------- detection list: protocol entry for Paper 023 ----------
rep("""stood
exactly where the house's own store must
grow (Q117).
\"\"\"),""",
    """stood
exactly where the house's own store must
grow (Q117).

THE NEXT SCORED PAPER — Paper 023, 'HOL in HOL'
(Benzmüller & Kirchner), taken in 2026-11-16
(Chapter 39): a scored paper of the test fixed in
advance (sample slot 4 of 12 — slot 3 was Paper
022, counted without a seal; the share the quest
picks, 2 of 5). One correction of record: the
seal's metadata line called this slot 3 of 12;
Paper 022's chapter records that paper as slot 3,
so this paper is slot 4; no sealed quantity is
affected. The seal was of the fuller form the
protocol fixes: 8 new concepts named, 1 revised,
the axis a probability of 0.12 against, Index
0.0274 with the 80% interval [0.016, 0.037], the
count interval [5, 11], 14 links (9 inside, 5
across), 2 questions, and the Oracle statement
entered in the ledger only, as the protocol
directs. Actual, filed under the five filing
rules of the protocol: 14 new, 0 revised — the
foretold revision at the held consistency scroll
did not land, the tiered consistency standing
beside it as new concepts under the revision
rule — no axis, the judgment written at filing,
before any score, on the three grounds of the
axis rule — Index 0.0443 (miss 0.0169), above its
interval; count +6, above its interval; 25 links
(19 inside, 6 across); 3 questions. The
sensitivity line the protocol requires: under
the two folds recorded at filing as permitted
alternatives (the footprint audit into the
one-individual model; the rank bound into the
realization in V), the filing gives 12 new and
Index 0.0382 (miss 0.0108), the Index still above
its interval's top and the count still one above
its interval's top. The flat rules on this paper,
scored by the same script: the flat rule (Index
0.05, axis 0.05, count implied 15.89) misses the
Index by 0.0057 and the count by 1.89, its axis
Brier at 0.0025 — the flat rule beats the skim on
every line of this paper; the expanding-mean
rules (Index 0.0609, count 10.0 over Papers
008-021; the same-cluster rule falling back to
that global mean, no scored paper standing in
the founded cluster) miss the Index by 0.0166
and the count by 4.0, their axis Brier at 0.0816.
The skim's axis Brier stands at 0.0144. The
calibration at n=10, the window now running over
the last ten scored papers: the rolling mean of
the Index miss stands at 0.0189. The running
tally of the sample, against the criteria fixed
in advance: three papers scored of the twelve
slots taken (020, 021, 023; slot 3, Paper 022,
carries no seal and no score); the Index misses
stand at 0.0187, 0.0109 and 0.0169 against the
flat rule's 0.0037, 0.0128 and 0.0057 — on this
tally the skim stands behind the flat rule on
the Index, recorded as a tally, not a verdict.
Intervals: one of three covered. Axis: no
axis-positive paper has yet arrived in the
sample; the axis part stands untested, as the
protocol provides. Three scored papers is a
line, not a verdict; the criteria stand fixed in
advance and are judged on the twelve.
\"\"\"),""")

# ---------- foundations header note (section 3 header scroll) ----------
rep("""Added with Paper 021 (2026-11-14): foundations
1.3.257-1.3.259 — the Kripke model; bisimulation; the
semilinear set — and the defined words 1.3.260-1.3.266:
interpolant, test-free, countermodel, semilinear,
bisimulation, propositional, reflexive.
""",
    """Added with Paper 021 (2026-11-14): foundations
1.3.257-1.3.259 — the Kripke model; bisimulation; the
semilinear set — and the defined words 1.3.260-1.3.266:
interpolant, test-free, countermodel, semilinear,
bisimulation, propositional, reflexive.
Added with Paper 023 (2026-11-16): foundations
1.3.270-1.3.272 — the Henkin model; the standard
model; deep embedding — and the defined words
1.3.273-1.3.277: carrier, sparse, footprint, tier,
rank.
""")

# ---------- Area 1.5.2: counts + Chapter 39 machines ----------
rep("""After Study S014: 123 state machines are
held (102 stated, 21 inferred). The study
adds six, all stated in the talk: the
quorum commit (38.1.2), the duelling
proposers (38.1.2), QuePaxa's lockstep
(38.1.3), the leading edge (38.1.3),
Accord's timestamp order (38.1.3), and the
unordered pool (38.1.3).
""",
    """After Study S014: 123 state machines are
held (102 stated, 21 inferred). The study
adds six, all stated in the talk: the
quorum commit (38.1.2), the duelling
proposers (38.1.2), QuePaxa's lockstep
(38.1.3), the leading edge (38.1.3),
Accord's timestamp order (38.1.3), and the
unordered pool (38.1.3).

After Paper 023: 127 state machines are
held (106 stated, 21 inferred). The filing
adds four, all stated in the paper: the
finite-model machine (39.1.2), the footprint
audit (39.1.2), the term-model machine
(39.1.3), and the interface-instantiation
chain (39.1.3).
""")
rep("""
SWEPT, NO MACHINE FOUND""",
    """
CHAPTER 39 (Paper 023 — self-certification, priced
in tiers; all stated in the paper)
M1 — the finite-model machine. States: a count k of
individuals, and the standard model with k
individuals — finite domains at every type, the full
function spaces carried by finite graphs. Moves: k
rises by one; the model's parameter reading
distinguishes any prescribed finite family of
constants. The machine rests, for the consistency
theorem, at k = 1: the one-element state refutes
every sentence with no finite model. Home: 39.1.2;
concept 1.2.306. [stated — section 3]
M2 — the footprint audit. States: a proved theorem
and the record of what its proof spends. Moves:
instantiate the theorem at the smallest parameter
types (bool, unit); read the model's defining
equations for forbidden operators (SOME, THE beyond
the interface's own description); walk the proof
terms and name every place a priced principle
enters — for this paper, the meta-logic's choice at
four places, and nowhere in the model. The machine
halts at the narrow claim: no choice in the model,
not no choice in the proof. Home: 39.1.2; concept
1.2.307. [stated — section 3, theories
Footprint_Checks and Footprint_Deps]
M3 — the term-model machine. States: a consistent
context of object formulas, a reserve of unused
parameters, and the terms built so far. Moves:
extend the context by witnesses for its existential
claims, drawing the reserve down (the reserve itself
made inside the signature, by an injective renaming
into a part of itself); quotient the terms by
provable equality; read the quotient as a Henkin
model. The machine rests at a model of the context
— countable over a countable signature — built from
consistency alone, in plain Isabelle/HOL. Gap: the
machine builds nothing until consistency is handed
to it; for the Dedekind axiom that premise is the
whole price of the second tier. Home: 39.1.3;
concepts 1.2.305, 1.2.310. [stated — sections 2, 5
and 6]
M4 — the interface-instantiation chain. States: the
two interfaces (harrison_universe, hol_universe)
uninterpreted; then harrison_universe interpreted
in Paulson's V; then hol_universe constructed from
it (domains as encoded functional graphs,
abstraction as encoding, application as decoding);
then the abstract consistency theorem applied.
Moves: each state is one theorem — 8.2, 8.1, 7.2 —
and the chain halts at con{DInf}, which is handed
back down to M3 as its missing premise. The chain
is the paper's Figure 1(b), drawn as a machine.
Home: 39.1.3; concepts 1.2.313, 1.2.314, 1.2.315.
[stated — sections 7 and 8, Figure 1(b)]

SWEPT, NO MACHINE FOUND""")

# ---------- Area 1.5.4: counts + words note + standoff ----------
rep("There are 169 foundation scrolls, laid down as the work called for them:",
    "There are 172 foundation scrolls, laid down as the work called for them:")
rep("""bisimulation, a pairing of states matched step for step
(1.3.264); propositional, standing for whole claims
(1.3.265); and reflexive, of a relation holding of each
state with itself (1.3.266).
""",
    """bisimulation, a pairing of states matched step for step
(1.3.264); propositional, standing for whole claims
(1.3.265); and reflexive, of a relation holding of each
state with itself (1.3.266).
Paper 023 coined five: carrier, the one type all of a
model's domains live in (1.3.273); sparse, of a function
domain missing functions its full space would hold
(1.3.274); footprint, the checked account of what a
proof spends (1.3.275); tier, a level of certification
priced by the certifier's strength (1.3.276); and rank,
the first stage of the universe at which a set appears
(1.3.277). Its foundations are three: the Henkin model
(1.3.270), the standard model (1.3.271), and deep
embedding (1.3.272).
""")
rep("and so on to 38.3.1 — 37 of them)",
    "and so on to 39.3.1 — 38 of them)")

# ---------- Area 1.5.5: NEXT line + path entry ----------
rep("""NEXT, AS THE RECORD NOW STANDS: the next restructuring pass
falls due at Paper 025 or 320 canonical concepts — the count
stands at 302. The open questions of the tracker stand at Q119.""",
    """NEXT, AS THE RECORD NOW STANDS: the next restructuring pass
falls due at Paper 025 or 320 canonical concepts — the count
stands at 316. The open questions of the tracker stand at Q122.""")
rep("""given to a rejected paper, and the pair of
receipts that priced it.

STUDY S014 — 'Please Implement A Quorum
Database' (Miller), Chapter 38, taken in
2026-11-15. A talk given at HPTS'26, taken
in as a study at rule-12 weight: no NI; the
Oracle does not move. Eight concepts founded
cluster AF — the book's first ground in
replication. Restructure Pass #15 fell due
inside the taking-in (the count crossing
300) and stands at 1.1.5. Questions
Q117-Q119 opened. Its author entered at
1.5.6 with author check #29; novelty drawn
for him, Unknown +11. The Oracle does not
move.
\"\"\"),""",
    """given to a rejected paper, and the pair of
receipts that priced it.

STUDY S014 — 'Please Implement A Quorum
Database' (Miller), Chapter 38, taken in
2026-11-15. A talk given at HPTS'26, taken
in as a study at rule-12 weight: no NI; the
Oracle does not move. Eight concepts founded
cluster AF — the book's first ground in
replication. Restructure Pass #15 fell due
inside the taking-in (the count crossing
300) and stands at 1.1.5. Questions
Q117-Q119 opened. Its author entered at
1.5.6 with author check #29; novelty drawn
for him, Unknown +11. The Oracle does not
move.

PAPER 023 — HOL in HOL (Chapter 39). Cluster
AG founded: the deep embedding; the two tiers;
Henkin completeness; the one-individual model;
the footprint audit; DInf; the infinity
sentences; the Henkin countermodel; the carrier
obstruction; choice at standard models;
hol_universe; harrison_universe; the
realization in V; the rank bound. Three
foundations laid down: the Henkin model
(1.3.270), the standard model (1.3.271), and
deep embedding (1.3.272). Five words coined:
carrier (1.3.273), sparse (1.3.274), footprint
(1.3.275), tier (1.3.276), rank (1.3.277). No
revision. Questions Q120-Q122 opened. No
restructure pass fell due inside this
taking-in. A paper of the Thirst (charter rule
17), picked by the quest from the listings of
the day, and a scored paper of the test of the
skim fixed in advance (sample slot 4 of 12;
the share the quest picks, 2 of 5): the
Novelty Index stands at 0.0443 and the Oracle
held, about 62% to about 62%, entered in the
ledger only, under the test, on the grounds at
1.1.4. Its author check stands at 39.1.6.
\"\"\"),""")

# ---------- Area 1.5.6: author blocks + counts ----------
rep("""THE COUNT: 125 named researchers and three companies — 100
across the 22 papers and Fringe F001;""",
    """PAPER 023 — Christoph Benzmüller and Daniel
Kirchner (Chapter 39), CHECKED 2026-11-16
(record: 39.1.6). Two authors, of Bamberg (and,
for Benzmüller, the Freie Universität Berlin) —
higher-order logic: its automation, its semantic
embeddings (the LogiKEy methodology), and here
its self-certification, formalized in the Archive
of Formal Proofs. No tie to phext or to Will
found — the paper holds no phext term in its text
or its references, the archive holds neither name,
and no use of the work of Will without naming
found. One adjacency recorded as adjacency: the
paper spends the LogiKEy methodology, whose
embedded logics are certified by this paper's
first tier, in the open; and its disclosure names
Anthropic's Claude as a drafting tool, a substrate
shared with this house, not a connection. The
record of the check stands at 39.1.6.
NOVELTY SCORE (first drawing 2026-11-16; last
updated 2026-11-16): True 0, False 0, Unknown 16,
Fiction 0 — for EACH of the two authors, the
whole of the work's increments carried in full:
the fourteen concepts of cluster AG standing
Unknown by attribution (1.2.303-1.2.316) and the
three questions the filing opens (Q120, Q121,
Q122). The opening balances were drawn first, at
(0, 0, 0, 0): no work of either stood in the book
before. (Paper 023.)

THE COUNT: 127 named researchers and three companies — 102
across the 23 papers and Fringe F001;""")
rep("""29 checks stand run
(Papers 006, 007, 008, 009, 010, 011, 012, 013, 014, 015, 016,
017, 018, 019, 020, 021 and 022, Studies S004, S005, S006, S007, S008,""",
    """30 checks stand run
(Papers 006, 007, 008, 009, 010, 011, 012, 013, 014, 015, 016,
017, 018, 019, 020, 021, 022 and 023, Studies S004, S005, S006, S007, S008,""")

# ---------- insert the 14 concepts after the last concept scroll ----------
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

# ---------- append chapter 39 at the end of SCROLLS ----------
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
print("integrate_p023 phase A written OK")
