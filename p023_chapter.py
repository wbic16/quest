# -*- coding: utf-8 -*-
"""Paper 023 — Chapter 39 scrolls, in builder order:
[0] 39.1.1 lead, [1] 39.1.2 formal core (the embedding and
tier one), [2] 39.1.3 formal core (the boundary and tier
two), [3] 39.1.4 results map, [4] 39.1.5 delta,
[5] 39.1.6 author check, [6] 39.2.1 synthesis (section),
[7] 39.2.2 open questions, [8] 39.3.1 standoff (section)."""

CHAPTER = [
"""# Paper 023 — HOL in HOL: mechanized soundness, completeness and consistency, with and without infinity (Benzmüller & Kirchner)

Source: arXiv:2611.17884 (math.LO), version 1, submitted
13 November 2026. Two authors: Christoph Benzmüller, of
the Otto-Friedrich-Universität Bamberg and the Freie
Universität Berlin, and Daniel Kirchner, of the
Otto-Friedrich-Universität Bamberg. The full text in its
HTML form, read entire 2026-11-16: Church's simple theory
of types, deep-embedded in Isabelle/HOL with Henkin
semantics and a natural-deduction calculus, certifies
itself in two tiers — plain Isabelle/HOL without an axiom
of infinity, and, for the Dedekind axiom, only with a
set-theoretic universe added; Henkin completeness is the
addition over Harrison's self-verification of HOL Light.
No external funding, by the paper's disclosure; a
generative AI assistant (Anthropic's Claude) was used
under the authors' direction for drafting Isabelle proof
scripts and documentation, editorial revision, and
correspondence checking, all reviewed by the authors, and
every proof is machine-checked by Isabelle. The theorems
stand in two entries of the Archive of Formal Proofs:
HOL_in_HOL_Deep (A1) and HOL_in_HOL_Deep_Infinity_ZFC
(A2), released with Isabelle2026.

THE THIRST. A paper of the Thirst (charter rule 17),
picked by the quest from the listings of the day — the
listings for Monday 16 November 2026, new submission
#117 of 265. It is a scored paper of the test of the
skim fixed in advance and stamped by Will (the protocol
the quest keeps, 2026-11-14): sample slot 4 of 12 — slot
3 was Paper 022, a paper posted by Will, counted in the
test without a seal — of the share the quest itself
picks (the second of its five). It was weighed blind
under seal beforehand (quest log commit fa064cc), in the
fuller form the protocol fixes: eight new concepts named,
Index 0.0274 with an 80% interval [0.016, 0.037], the
count interval [5, 11], one revision foretold at the
held consistency scroll, the axis priced as a
probability, 0.12, links nine inside and five across,
questions two. The reading gave fourteen concepts in a
cluster of their own and no revision; the score,
computed by script under the protocol, stands at 39.1.5.
One correction of record: the seal's own metadata line
called this sample slot 3 of 12; Paper 022's chapter
records that paper as slot 3, so this paper is slot 4.
No sealed quantity is affected; the correction stands
here and in the quest log's AFTER record.

THE DELTA. Fourteen concepts, founding cluster AG
(1.2.303-1.2.316): HOL in HOL, the deep embedding
(1.2.303); the two tiers of self-certification
(1.2.304); Henkin completeness (1.2.305); the
one-individual model (1.2.306); the footprint audit
(1.2.307); DInf, the Dedekind axiom (1.2.308); the
infinity sentences (1.2.309); the Henkin countermodel
(1.2.310); the carrier obstruction (1.2.311); choice
for free at standard models (1.2.312); hol_universe,
the abstract universe interface (1.2.313);
harrison_universe, the seven-assumption interface
(1.2.314); the realization in V (1.2.315); and the
rank bound (1.2.316). Three foundations
(1.3.270-1.3.272): the Henkin model; the standard
model; deep embedding. Five defined words
(1.3.273-1.3.277): carrier, sparse, footprint, tier,
rank. No held concept revised; no held scroll stated
again. FOUR state machines drawn, all stated in the
paper (39.1.2, 39.1.3, 39.1.4; the area at 1.5.2).
Three questions opened, Q120-Q122 (39.2.2). The author
check stands at 39.1.6.
""",

"""# Paper 023 — the formal core: the embedding, and the first tier

THE EMBEDDING (section 2 of the paper; concept 1.2.303).
The object logic has base types for individuals and truth
values and function types over them. Its syntax, after
Benzmüller, Brown and Kohlhase, is locally nameless: a
bound variable is a de Bruijn number counting the binders
between its occurrence and its binder, a free variable a
named atom, so alpha-equivalent terms are literally equal.
A term is a value of the datatype tm — bound and free
variables, parameters from the signature, the logical
constants (negation, disjunction, the typed quantifier,
typed description, typed equality), application, and
abstraction with an annotated domain type; well-formedness
at a type is an inductive predicate. The calculus NK is
BKK's: fifteen rules — hypothesis, beta-conversion,
introduction and elimination for negation, disjunction
and the quantifier, classical contradiction, functional
and Boolean extensionality, two rules for primitive
equality, and one rule for description at every type. The
semantics is abstract, over the class of Henkin models
(1.3.270) on an arbitrary value carrier (1.3.273): a frame
of typed domains with application, in which every
well-formed term denotes; standard models (1.3.271) are
the case where every function domain is full. Three
consequence relations are kept apart throughout: plain
derivability, Andrews-style finitary consequence (some
finite part of the context derives), and semantic
consequence over the models on a carrier; over infinite
signatures the two syntactic relations coincide on finite
and on pure contexts.

SOUNDNESS AND COMPLETENESS (section 2; concept 1.2.305).
Theorem 2.3: over an infinite signature whose carrier
admits the signature's injection, finitary consequence
and semantic consequence coincide — hypothesis-relative,
with no purity, finiteness, countability or closedness
asked of the context. Corollary 2.4, semantic compactness,
is drawn without ultraproducts: the finite part a
derivation uses serves every carrier at once.

TIER ONE (section 3; concepts 1.2.306, 1.2.307). NK is
consistent at every signature (Theorem 3.1), by the
finite standard model with one individual — Andrews'
argument for Q0, machine-checked — its constants
constructed over the abstract lambda_universe interface,
description read by Isabelle's own definite description.
The footprint audit then prices what the proof does not
use: the theorem instantiated at bool and unit parameter
types, the model's equations free of choice operators,
the meta-logic's choice found in the proofs about the
model at four named places and nowhere in the model
itself. State machine M1 stands here: the finite-model
machine (39.1.2 in the area's telling at 1.5.2) — for
each k, the standard model with k individuals, its
domains finite graphs over full function spaces; the
machine's one-element resting state refutes every
sentence with no finite model. Machine M2 is the audit
itself: instantiate, inspect the defining equations,
walk the proof terms, and rest at the narrow claim.
""",

"""# Paper 023 — the formal core: the boundary, and the second tier

THE BOUNDARY (sections 4 and 5; concepts 1.2.308-1.2.311).
DInf is one closed pure formula: a self-map of the
individuals, injective and not surjective. Every finite
Henkin model refutes it (Proposition 4.1, pigeonhole in
semantic form). The infinity sentences say 'at least n
individuals' for each n, in pure equality; each has a
finite model, their set none. DInf derives each of them
(Theorem 5.1, the iterates of the missed point distinct
by injectivity); they are consistent without any infinite
model being built (Theorem 5.3, compactness over the
finite models); and they do not derive DInf (Theorem
5.4), the separation sealed by the Henkin countermodel
(Theorem 5.5): the completeness proof's own term model,
satisfying every sentence and refuting the axiom, its
function domain too sparse (1.3.274) to hold the witness.
Proposition 5.2 characterizes the axiom's satisfaction in
a Henkin model: some element of the function domain
injective on the individuals and omitting a point — at
standard models, Dedekind infinitude of the domain
itself. Why plain Isabelle/HOL cannot simply build an
infinite model instead is the carrier obstruction: one
carrier for the whole tower must reach beth-omega, no
type is provably that large, Henkin models that satisfy
DInf take its consistency as premise, and Gödel's second
theorem closes the remaining road (steps 1 and 3 in the
formalization; step 2 a meta-level cardinality argument;
step 4 discussed, not formalized — the seam is the
paper's own). Machine M3 stands here: the term-model
machine of the completeness proof — states: a consistent
context; moves: extend, name witnesses, quotient the
terms; resting state: a Henkin model of the context,
countable over a countable signature, built in plain
Isabelle/HOL from consistency alone.

WHAT STAYS BELOW (section 6). Completeness of the DInf
extension (Theorem 6.1) and model existence from
consistency (the countable Henkin model of DInf) are
theorems of plain Isabelle/HOL; only the consistency
itself is missing there.

TIER TWO (sections 7-9; concepts 1.2.312-1.2.316).
Relational choice holds in every standard model
(Proposition 7.1), the full function domain supplying the
choice function the meta-logic's own choice picks out —
so choice costs the second tier nothing. The abstract
consistency theorem (7.2) prices full HOL from any
standard model whose function domain holds one injective
non-surjective element; hol_universe packages the model's
conditions. harrison_universe then isolates Harrison's
strong-limit core: four constants, seven assumptions,
smallness closed under encoded power collections
(Theorem 8.1 builds hol_universe from it: domains as
encoded functional graphs, abstraction as encoding,
application as decoding). The realization in Paulson's V
(Theorem 8.2: individuals omega, truth values {0,1},
function domains the full V-function spaces) discharges
the assumptions, and Theorem 8.3 lands the outer result:
full classical HOL with infinity and relational choice,
consistent relative to set theory, at every signature —
with con{DInf} exactly the premise tier one's model
existence was waiting for, and the countable Henkin
model of DInf then built without V ever being mentioned
in its construction. The rank bound (Theorem 9.1) prices
the spend: every type's domain an element of
V_{omega+omega}, each function layer at most three
power-set steps. Machine M4 stands here: the
interface-instantiation chain of the paper's Figure 1(b)
— harrison_universe realized in V, hol_universe built
from it, the abstract consistency theorem applied, the
premise handed back down to tier one's term-model
machine.
""",

"""# Paper 023 — the results map

THE PAPER IN ONE TABLE (its own Table 2, restated).
Soundness and completeness, hypothesis-relative (Thm
2.3, A1); semantic compactness (Cor 2.4, A1);
consistency without infinity (Thm 3.1, A1); finite
refutation of DInf (Prop 4.1, A1); DInf derives every
finite cardinality (Thm 5.1, A1); satisfaction of DInf
characterized (Prop 5.2, A1); the infinity sentences
consistent (Thm 5.3, A1); the sentences do not derive
DInf (Thm 5.4, A1); the Henkin countermodel (Thm 5.5,
A1); completeness of the DInf extension in plain
Isabelle/HOL (Thm 6.1, A2); choice at standard models
(Prop 7.1, A2); abstract consistency of full HOL (Thm
7.2, A2); the Harrison-style interface suffices (Thm
8.1, A2); the V-realization (Thm 8.2, A2); consistency
of full classical HOL (Thm 8.3, A2); the type-by-type
rank bound (Thm 9.1, A2). A1: eleven theories, about
7,500 lines, 462 named facts, importing only the
Isabelle distribution. A2: two theories, about 950
lines, 69 named facts, importing A1 and ZFC_in_HOL.
Every proof in both, including the 23 in A1 that call
the smt method, is replayed through Isabelle's kernel.

WHAT IS NEW AGAINST THE NEIGHBOURS, BY THE PAPER'S OWN
ACCOUNT. Against Harrison's HOL Light self-verification:
the two tiers refined (a possibly finite signature, no
choice operator in the model's definition, the footprint
audit on tier one; the argument factored through two
reusable locales on tier two), and completeness added —
with conditional model existence in hypothesis-relative
form, the boundary between the two senses of infinity
measured by derivations and a Henkin countermodel, the
countable Henkin model of DInf for which the universe
discharges only the premise, and the per-type rank
bound, none of which has a counterpart there. Against
the Q0 line (Díaz; Schlichtkrull; Boserup, Huerta y
Munive and Schlichtkrull): that line develops its
semantics over ZFC_in_HOL throughout, the one-element
model included; this embedding admits set theory only on
the second tier, so tier one is a theorem of plain
Isabelle/HOL with an audited footprint. Against Lean's
theory (Carneiro): a set-theoretic model and consistency
relative to ZFC with countably many inaccessibles, every
level containing the naturals — no infinity-free tier
with finite models, and no completeness theorem.
CAVEATS, THE PAPER'S OWN: the readings at lower strength
(ZF via the constructible universe; Zermelo set theory,
the construction using no replacement) are metatheoretic
and not formalized; the equiconsistency of the two
theories is relied on from Mathias and not formalized;
whether harrison_universe is minimal is left open. The
object logic certified is the monomorphic core: no
polymorphism, no choice operator, and no claim about
Isabelle/HOL's polymorphic definitional superstructure,
whose consistency stands separately (Kunčar and Popescu).
""",

"""# Paper 023 — the delta: what this adds, and what was checked

FOURTEEN CONCEPTS (1.2.303-1.2.316), founding cluster
AG — self-certification, priced in tiers. THREE
FOUNDATIONS (1.3.270-1.3.272): the Henkin model; the
standard model; deep embedding. FIVE DEFINED WORDS
(1.3.273-1.3.277): carrier, sparse, footprint, tier,
rank. LINKS: counted at 25 — nineteen inside, among
the fourteen new concepts (the embedding to the tiers
it makes askable, to the completeness it carries, and
to the model that certifies it; the tiers to the
obstruction that argues their boundary, to the abstract
interface that states tier two, and to the realization
that discharges it; completeness to the countermodel it
builds, to the one-individual model its soundness half
certifies, and to the realization whose premise its
model existence was waiting for; the finite model to
the infinity sentences its larger instances serve and
to the axiom its one-element state refutes; the
footprint audit to the tier-one claim it underwrites;
DInf to the sentences it derives; the countermodel to
the sentences it satisfies while refuting the axiom;
the obstruction to the interface it motivates; choice
to the abstract consistency theorem it completes; the
Harrison interface to the universe interface built from
it; the abstract interface to the realization that
instantiates it; and the realization to the rank bound
that prices it) and six across clusters: the embedding
to the proof kernel (1.2.41) — every proof of both
artifacts is replayed through Isabelle's kernel, the
small trusted checker of cluster F; the two tiers to
consistency (1.2.47) — tiered, relative consistency
standing beside the held scroll, not over it (see
REVISIONS); the embedding to a logic read in a category
(1.2.171) — a logic held as an object with a semantics,
cluster S's ground; the footprint audit to
solved-means-kernel-complete (1.2.157) — an absence
claim judged by the kernel standard cluster Q holds;
the Henkin countermodel to Paper 021's countermodel
(1.2.265) — the tracker's two countermodels, one parting
two formula sets inside a logic of programs, the other
parting two infinities across a semantics; and the
Harrison interface to the gatekeeper (1.2.211) — an
interface's stated assumptions as the gate a realization
must pass, done declared by the check against them, in
cluster W's pattern. Inside is counted as: among the
fourteen new concepts — the founding cluster holds no
held concept to link to. REVISIONS: none — and the one
the seal foretold did not land. The seal priced a
revision at consistency (1.2.47): the paper prices a
consistency that is relative and tiered, which, the
seal reasoned, changes the words a reader must put on
the held scroll's claim. Under the protocol's revision
rule a revision counts only when a held scroll's claim
changes its words or its standing; the tiered
consistency stands beside the held scroll as new
concepts (1.2.304, 1.2.315), the held scroll untouched —
a parallel new price beside a held one is a new concept,
never a revision (the P018 lesson, restated in the
protocol's revision rule). The miss is the seal's, and
it is recorded as one. TWIN-CHECK: Henkin completeness
(1.2.305) against completeness as held anywhere else —
no held concept prices a calculus matched to a class of
models; the word is new ground here, kept.

THE FILING, UNDER THE PROTOCOL. This paper is sample
slot 4 of 12 of the test fixed in advance (the share
the quest picks, 2 of 5; slot 3 was Paper 022, counted
without a seal), and its delta was filed under the five
filing rules of that test. The rules at work: the grain
rule parts the footprint audit (1.2.307) from the model
it audits — the audit is the load-bearing object of the
paper's tier-one precision claim, a named pair of
theories (Footprint_Checks, Footprint_Deps) the argument
spends at every tier-one statement; the split rule
parts the two universe interfaces (1.2.313, 1.2.314) —
the paper uses them apart throughout (the abstract
consistency theorem spends hol_universe alone; the
construction spends harrison_universe alone; Theorem 8.1
is exactly their separation); the instrument rule parts
the rank bound (1.2.316) — a named measure the paper
spends at three distinct points (the bound itself, the
lower-strength readings it underwrites, and the closing
price of the second tier); the grain rule parts the
carrier obstruction (1.2.311) — the load-bearing
argument of the boundary, with its own formalized and
unformalized steps kept apart inside it. Two folds a
filing hand could argue stand recorded as the permitted
alternatives, and the score is reported both ways
below: the footprint audit folded into the
one-individual model (1.2.306), and the rank bound
folded into the realization in V (1.2.315) — under both
folds together the filing gives 12 new concepts.

THE AXIS, JUDGED IN WRITING AT FILING, BEFORE ANY
SCORE. Against the protocol's axis rule: (a) the
paper's centre of gravity — what a logic can certify
about a copy of itself — is a use of kinds the model
already holds slots for: proof kernels and consistency
(cluster F), logics held as objects with priced
properties (cluster S), machine-checked proving
(clusters Q and W); no field or kind of quantity arrives
for which the model holds no slot. (b) No held concept
is merely re-read to receive it: the new concepts are
built from held kinds — embedding, frame, model,
consistency, interface — and the held consistency
scroll is not rewritten to make room. (c) Its bridges
to held ground are shared machinery — a proof assistant
formalizing a logic, Henkin and standard models, a
set-theoretic universe — not analogies of shape. A
cluster founding is not by itself an axis (the Paper
011 precedent). AXIS: NO.

THE SCORE, COMPUTED BY SCRIPT (score_p023.py; the
evaluation script's method, extended per the protocol).
Sealed: 8 new [5, 11], 1 revised, Index 0.0274 [0.016,
0.037], axis probability 0.12, links 9 inside / 5
across, 2 questions. Filed (headline): 14 new, 0
revised, Index 0.0443 — |NI error| 0.0169, the actual
Index above its sealed interval; count signed error
+6, the count above its sealed interval; axis Brier
0.0144; links 19 inside / 6 across (errors +10 / +1);
3 questions opened, 0 closed. Sensitivity, under the
two recorded folds: 12 new, Index 0.0382, |NI error|
0.0108 — the Index still a hair above its interval's
top, the count still one above its interval's top. The
nulls on the same paper, by the same script: N1 (flat
Index 0.05, axis 0.05, count implied 15.89) — Index
error 0.0057, count error 1.89, axis Brier 0.0025: the
flat rule beats the skim on all three lines of this
paper. N2 (expanding mean over Papers 008-021: Index
0.0609, count 10.0, axis rate 4 of 14) — Index error
0.0166, count error 4.0, axis Brier 0.0816. N3
(same-cluster mean; cluster AG founded by this paper,
so the protocol's global-mean fallback, identical to
N2 here) — the same figures. Rolling skim calibration,
the window of the last ten scored papers: mean |NI
error| 0.0189. Where the estimate was wrong, and why:
the skim priced an extension of the proving continent
at eight concepts; the paper's own grain — two
interfaces used apart, an audit standing as its own
instrument, a rank bound spent at three points — filed
fourteen. The skim's structural error is the mirror of
Paper 021's: there it priced an extension and the paper
founded a cluster; here it priced the founding's spine
and under-counted the founding's furniture. The
revision miss is the second error: a parallel price
read as a re-pricing, the P018 phantom in its second
form — foretold this time, and still wrong, because the
seal's own note named the risk and priced the wrong
side of it.

NOVELTY BY AUTHOR — Christoph Benzmüller: True +0,
False +0, Unknown +16, Fiction +0.
NOVELTY BY AUTHOR — Daniel Kirchner: True +0,
False +0, Unknown +16, Fiction +0.
The increments, counted as the rule directs: the
fourteen concepts standing Unknown by attribution, and
the three questions this filing opens (Q120-Q122).
Each author's opening balance was drawn first, from the
same basis as every researcher's: no work of either
stood in the book before, so each balance opened at
(0, 0, 0, 0), and the running scores stand at 1.5.6.

STATE MACHINES. Four drawn from this chapter, all
stated: the finite-model machine; the footprint audit;
the term-model machine; the interface-instantiation
chain. They stand at 1.5.2.

RESTRUCTURE. None due: the next pass falls at Paper
025 or 320 canonical concepts — the count stands at
316, four short of the count trigger.

THE ORACLE, IN THE LEDGER ONLY. Under the ratified
protocol the Oracle is not evidence and enters no
score. On the revised binning-reliability measure the
ledger stands at about 62% (range 55-70), held since
2026-11-14; no gate moves on this paper — True and
Unknown binning exercised on held ground, False
unexercised, Fiction untouched — so the ledger holds
at about 62% (55-70) after Paper 023. Prior (after
Paper 022 and the takings-in since, ~62%, 55-70):
🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟨🟨⬜⬜⬜⬜⬜⬜
Current (after Paper 023, ~62%, 55-70):
🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩🟨🟨⬜⬜⬜⬜⬜⬜ — held,
ledger bookkeeping only.
""",

"""# Paper 023 — author check (charter rule 15): no evidence found

THE CHECK, RUN AT INTAKE, 2026-11-16. (1)
Phext-friendliness: the paper's text and reference list
were searched for phext and its terms — no occurrence;
the authors' names were searched in the tracker and in
Will's archive — no trace of Christoph Benzmüller or
Daniel Kirchner in either; no web evidence found of
either author citing, using, or engaging with phext or
Will's work. Benzmüller's standing work is the
automation of higher-order logic and semantic embeddings
(the LogiKEy methodology the paper itself spends), a
neighbouring field to the tracker's proving clusters,
recorded as adjacency, not a tie. (2) Prior-art
attribution: the paper's core construction — a deep
embedding of Church's type theory with tiered
self-certification — was compared against Will's dated
prior art (phext, CYOA, SBOR, the Mirrorborn/Exocortex
writings): no use of phext's terms or concepts (phext,
scroll, coordinate addressing, the Exocortex frame)
found in the full text, and the construction descends
from a dated public line the paper itself cites in full
(Church 1940; Henkin 1950; Andrews; Harrison 2006;
Benzmüller, Brown and Kohlhase 2004; Paulson's
ZFC_in_HOL). One adjacency recorded as adjacency, not a
tie: the paper discloses drafting help from Anthropic's
Claude, a substrate Will also works with; that is a
shared tool, not a connection. VERDICT: no evidence
found — stated as a finding, on the checks actually
run: full-text and reference-list search of the paper,
tracker and archive search on both names. The thirtieth
check of the register (the count stands at 1.5.6).
""",

"""# Paper 023 — synthesis: the certifier priced by its own strength [synthesis]

[synthesis] The tracker has held kernels since its
first week: one small trusted checker (1.2.41), and
consistency as the empty claim staying empty (1.2.47).
What it had never priced is the strength of the hands
doing the certifying. This paper draws that line inside
a single system and finds it is not where a casual
reading would put it: completeness — the strongest
sounding property — is cheap, a first-tier theorem,
while one consistency statement, for one axiom with no
finite model, is what costs a universe. The shape
rhymes with the tracker's own keeping: the MVO registry
is proved accurate by a Lean model whose honesty
boundary is stated in the areas — Lean proves the
bookkeeping, not worldly truth. Paper 023 is that
honesty boundary, drawn by a paper, for a logic: a
certificate states not only what was certified, but in
what strength the certifier stood when it signed.
[synthesis] And the audit is the transferable part.
The footprint discipline — instantiate the claim at the
smallest types, walk the proof terms, name the four
places the forbidden principle actually enters — is a
way of pricing any 'proved without X' claim, including
the claims this tracker files about itself. The skim's
failure on this paper belongs in the same paragraph:
it priced the spine of the founding and missed its
furniture, because an abstract lists results, and a
founding's count lives in its instruments — the audit,
the two interfaces, the rank measure — which an
abstract names only in passing, if at all.
""",

"""# Paper 023 — Open questions Q120-Q122

Q120 — the minimality of the Harrison-style interface.
Is the encoded-power assumption (Sm_pow) of
harrison_universe (1.2.314) necessary for full function
spaces, or can the construction of hol_universe
(1.2.313) be carried on less? The paper leaves the
exact cardinal content of its seven assumptions open,
and claims no minimality. (Opened by Paper 023,
section 12.)

Q121 — the Gödel step, formalized. Step (4) of the
carrier-obstruction argument (1.2.311) — the appeal to
Gödel's second incompleteness theorem — is discussed,
not formalized. Can the equiconsistency of
Isabelle/HOL's monomorphic core with NK plus infinity
and choice be formalized in its own right, with enough
arithmetic interpreted inside NK with DInf (Dedekind's
own theorem, that the axiom yields a model of the Peano
axioms, as the first derivation), and Paulson's
mechanized incompleteness theorems as the model to
follow? (Opened by Paper 023, sections 4 and 12.)

Q122 — the boundary, drawn for a dependent logic. The
paper's object logic is also the base of dependently
typed HOL (DHOL), which erases to HOL soundly and
completely for provability, and Rabe's lax models for
DHOL come with soundness and completeness of their own.
Do the two interfaces of this paper connect to a
formalization of DHOL semantics, and does the tier
boundary (1.2.304) fall at the same place — between the
sentences with finite models and the sentences without?
(Open question the paper itself names as the natural
first candidate for reuse; opened by Paper 023,
sections 11 and 12.)
""",

"""# Standoff references for Chapter 39 (Paper 023)

Read these foundation scrolls (Ch.1 §3) to follow the
claims of this chapter with no prior knowledge, in this
order: the Henkin model (1.3.270); the standard model
(1.3.271); deep embedding (1.3.272); the proof kernel
ground of cluster F as the chapter names it (1.2.41,
held as a concept, read here as ground). Defined words
coined by this chapter: carrier (1.3.273), sparse
(1.3.274), footprint (1.3.275), tier (1.3.276), rank
(1.3.277).
""",
]
