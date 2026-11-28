# -*- coding: utf-8 -*-
"""Paper 023 (arXiv:2611.17884, Benzmüller & Kirchner) — canonical
concepts 1.2.303-1.2.316 (cluster AG founded), foundations
1.3.270-1.3.272, defined words 1.3.273-1.3.277."""

CONCEPTS = [
"""Concept: HOL in HOL — a logic held as data inside a copy of itself
The paper's frame. Church's simple theory of types — the logic
under Isabelle/HOL, HOL4, HOL Light and the THF provers — is made
an object inside Isabelle/HOL itself: its syntax a datatype (the
locally nameless representation, where a bound variable is a
number counting binders, so terms differing only in bound names
are literally equal), its Henkin semantics and its natural-
deduction calculus NK (fifteen rules, after Benzmüller, Brown
and Kohlhase, with Andrews' typed description added) defined
over that datatype. Object and meta-logic are kept strictly
apart; what is formalized is the monomorphic core: primitive
equality and typed description, no polymorphism, no choice
operator, no axiom of infinity unless one is added explicitly.
The question the frame makes askable: what can a logic certify
about a copy of itself, and where must the certifying side
become stronger than the certified one? Every theorem of the
paper is a machine-checked theorem of the two Archive of Formal
Proofs entries A1 (HOL_in_HOL_Deep) and A2
(HOL_in_HOL_Deep_Infinity_ZFC), replayed through Isabelle's
kernel (1.2.41).
Source: Paper 023. NEW in Paper 023.""",

"""Concept: The two tiers of self-certification
The paper's centre, refining Harrison's division for HOL Light.
A statement about the embedded logic stands on the first tier
when plain Isabelle/HOL proves it, and on the second when it is
proved only with a large enough set-theoretic universe added.
Tier one holds: soundness and Henkin completeness (1.2.305),
consistency without infinity (1.2.306), compactness, and model
existence conditional on consistency alone — even the countable
Henkin model of the infinity axiom is built there once its
consistency is given. Tier two holds exactly one thing first:
the consistency of the extension by Dedekind infinity and
choice, which plain Isabelle/HOL cannot prove (1.2.311), and
which the universe is bought to discharge (1.2.315). The
boundary between the tiers runs, in the paper's closing words,
between sentences that have finite models and sentences that
have none. In the hierarchy the paper writes: tier one is
HOL-with-infinity proving the consistency of HOL-without; the
reverse is what Gödel's second theorem excludes, because the
object logic without infinity interprets no arithmetic, while
with infinity and choice it interprets the meta-logic's own
monomorphic core. The tiered consistency this concept prices
stands beside the held consistency scroll (1.2.47), and does
not rewrite it: that scroll prices consistency as the empty
claim staying empty; this one prices whose hands may certify
that it stays empty, and at what strength.
Source: Paper 023. NEW in Paper 023.""",

"""Concept: Henkin completeness — the calculus matched exactly to its semantics
Theorem 2.3 of the paper, the main theorem of A1: over an
infinite signature, with a value carrier into which the
signature embeds, finitary consequence in NK coincides with
semantic consequence over all Henkin models — NK proves
exactly what holds in all of them. No purity, finiteness,
countability or closedness is asked of the context. This is
what the present formalization adds over Harrison's
self-verification of HOL Light, which proved soundness only:
a semantics that matches the calculus exactly, so every
statement about derivability below is also a statement about
all Henkin models. Its first fruit is semantic compactness
(Corollary 2.4), proved without ultraproducts: completeness
turns a semantic consequence into a derivation from a finite
part, and soundness, which holds over every carrier, turns
that derivation back into a consequence over every carrier —
the same finite part serves them all. Its second fruit is
model existence on the first tier (1.2.304): the term model
the completeness proof builds is the machine that later
produces the countermodel (1.2.310) and, from consistency
alone, the countable Henkin model of the infinity axiom.
Completeness for the extension by that axiom (Theorem 6.1) is
itself a theorem of plain Isabelle/HOL — completeness says
nothing about the axiom's consistency, and the paper keeps
the two apart throughout.
Source: Paper 023. NEW in Paper 023.""",

"""Concept: The one-individual model — consistency without infinity, by a finite standard model
Theorem 3.1 of the paper: NK derives no falsity, at every
signature. The proof exhibits a model and appeals to
soundness: whatever is derivable is true in it, and falsity
is not. The model is standard and finite — one individual,
two truth values, every function domain the full function
space, finite because its argument and result domains are,
carried by finite graphs; the logical constants are not
defined one by one but constructed over an abstract interface
(lambda_universe), with description read by Isabelle's own
definite description. This is Andrews' consistency argument
for Q0, here machine-checked. The artifact builds such a
model for any number k of individuals; the larger instances
serve the finite-model arguments that price the infinity
sentences (1.2.309). The one-element model refutes every
sentence without a finite model — an axiom of infinity among
them — which is exactly why the first tier asserts the
consistency of no such sentence and needs neither an infinite
model nor a stronger meta-theory. The consistency is proved
inside a logic that has an axiom of infinity, about a logic
that has none; no logic proves its own consistency here, and
Gödel's second theorem does not apply to the object logic,
whose finite standard model interprets no arithmetic.
Source: Paper 023. NEW in Paper 023.""",

"""Concept: The footprint audit — what a proof does not use, checked mechanically
The paper's discipline of priced absences. The tier-one claim
is not only that consistency is proved in plain Isabelle/HOL,
but that the model and the proof spend nothing the claim
forbids — and that spending is audited, mechanically. The
consistency theorem is instantiated at the finite parameter
types bool and unit (theory Footprint_Checks of A1): the
object logic may have a finite signature, the model has
finite domains at every type, no set theory is involved. A
companion theory (Footprint_Deps) checks the proof terms:
no choice operator occurs in the model's defining equations —
no SOME, no THE, except the description operator supplied by
the interface as Isabelle's definite description — while the
proofs about the model do inherit the meta-logic's choice in
four named places (the datatype package, the fresh-name
lemmas, the evaluation of abstraction and quantification, the
canonical assignment of the soundness proof). The footprint
claim is therefore the narrow one: 'no choice in the model',
not 'no choice in the proof'. An audit of this shape is an
instrument, not a remark: it is what lets the paper's tier
boundary (1.2.304) be a theorem about a proof's actual
dependencies rather than about its author's intentions, and
it is judged by the kernel standard the tracker already
holds (1.2.157).
Source: Paper 023. NEW in Paper 023.""",

"""Concept: DInf — the Dedekind axiom: one sentence with no finite model
The object-level axiom of infinity of the paper, a single
closed, pure formula of the embedded logic: there is a
self-map of the individuals that is injective and not
surjective. It mentions no parameters. Up to notation it is
HOL Light's INFINITY_AX; HOL Light and HOL4 postulate it, and
Isabelle/HOL an equivalent skolemized form. Its price is set
by two results. Finite refutation (Proposition 4.1): every
Henkin model with a finite individual domain refutes it,
under every assignment — the pigeonhole principle in semantic
form — so the finite models of the first tier (1.2.306)
cannot certify its consistency. Satisfaction (Proposition
5.2): in a Henkin model it holds exactly when some element of
the function domain is injective on the individuals and omits
a point; in a standard model, where that domain is full,
exactly when the individual domain is Dedekind-infinite as a
set. One sentence, then, whose whole weight is carried by
what the function domain happens to contain — the hinge on
which the paper's boundary (1.2.304) turns, and the premise
the second tier exists to discharge (1.2.315).
Source: Paper 023. NEW in Paper 023.""",

"""Concept: The infinity sentences — 'at least n individuals', a scheme whose every member has a finite model
The other sense of infinity. In the language of pure
equality, one sentence for each n: there are at least n
individuals, said by n pairwise distinct witnesses. Each
sentence has a finite model; the set of all of them has none.
Inside NK the scheme is priced three ways. It is consistent
(Theorem 5.3), at every signature, finite or infinite — and
the proof constructs no infinite model: a finite part of the
scheme mentions a largest n, the finite standard model with
at least n individuals satisfies it, and no finite part
derives falsity; the textbook compactness argument with the
infinite model left unbuilt. DInf derives every member
(Theorem 5.1): the witnesses are the missed point and its
iterates under the self-map, pairwise distinct by
injectivity. And the scheme does not derive DInf (Theorem
5.4, sealed by the countermodel at 1.2.310). What separates
the scheme from the axiom is therefore not the order of the
language — a first-order sentence in skolemized form can sit
on the axiom's side — but finite models: the boundary
between the tiers runs between sentences that have them and
sentences that have none.
Source: Paper 023. NEW in Paper 023.""",

"""Concept: The Henkin countermodel — a sparse function domain parts the two infinities
Theorem 5.5 of the paper, the separating witness. Over every
infinite signature there is a Henkin model — the term model
the completeness proof (1.2.305) builds to refute a
non-derivable formula, its total domain embedding into the
term type, countable over a countable signature — that
satisfies every infinity sentence (1.2.309) and refutes DInf
(1.2.308). Its individual domain is infinite, since every
'at least n' holds in it; yet DInf is false there, because
its function domain is too sparse to contain any injective,
non-surjective self-map (Remark 5.6). So in Henkin semantics
the axiom is strictly stronger than infinitude of the domain,
while at standard models the two coincide — the separation
exists only where function domains may be sparse, and only
completeness could build it: soundness alone, the paper's
lessons section notes, shows where the first tier ends but
not that the two senses of infinity differ. The construction
carries one device of its own: the reserve of unused
parameters the term model needs is created inside the
signature, by mapping the signature injectively into a part
of itself whose complement has the signature's own
cardinality, building the model there, and pulling it back
along the renaming. The tracker's second countermodel: Paper
021's (1.2.265) parted two formula sets at two states of one
model; this one parts two axiomatizations of infinity across
the whole class of Henkin models.
Source: Paper 023. NEW in Paper 023.""",

"""Concept: The carrier obstruction — one type must carry the whole tower
Section 4 of the paper: the argument that the first tier
cannot be stretched to certify DInf, in four steps — three
observations and one argument. (1) In the deep embedding the
object types are values of a datatype, not types of the
meta-logic; a formalized model is therefore one evaluation
function into one meta-level type, the value carrier
(1.3.273), inside which all domains live — the single carrier
is imposed by the formalization in simply typed HOL, not by
the notion of model itself. (2) Over an infinite individual
domain with full function spaces, that carrier must have
cardinality at least beth-omega, the supremum of the tower of
levels; plain Isabelle/HOL proves no type that large — in its
standard semantics every type is built from a countable
individual type by finitely many steps and stays below
beth-omega, so some level's injection fails there and, by
soundness, is no theorem. (3) Henkin models escape the
cardinality obstruction but need not satisfy DInf, and the
canonical one that does takes the consistency to be shown as
its premise. (4) That no other way succeeds is Gödel's second
theorem: NK with infinity and choice interprets the
meta-logic's monomorphic core, so a plain-Isabelle/HOL
consistency proof for it would prove the meta-logic's own
core consistent. Steps (1) and (3) stand in the
formalization; (2) is a meta-level cardinality argument;
(4) is discussed, not formalized — the paper marks the seam
itself, and the tracker files the concept with the seam in
it.
Source: Paper 023. NEW in Paper 023.""",

"""Concept: Choice for free at standard models — the relational choice scheme
The paper's choice result (Proposition 7.1), and why choice
adds no further requirement to the second tier. The
relational choice scheme AC-rel says, for each pair of types,
that every left-total relation — one relating each element to
at least one other — has a choice function. Every instance
is satisfied in every standard model, under every assignment:
the witnessing function is the semantic abstraction of a
meta-level Hilbert choice of related targets, and it lies in
the function domain because that domain is full. In Henkin
models, whose sparse domains need not contain the choice
function, the scheme need not hold — the same sparseness
that parts the two infinities (1.2.310) prices choice too.
Because the scheme comes free at standard models, the
consistency the abstract universe theorem (1.2.313) certifies
can be for the whole package at once — DInf together with
every instance of AC-rel — and the theory so certified is
full classical higher-order logic in Church's sense:
extensionality and typed description already in NK,
Dedekind's axiom standing in place of Church's infinity
axioms, the relational scheme in place of his selection
operator.
Source: Paper 023. NEW in Paper 023.""",

"""Concept: hol_universe — the abstract universe interface, and consistency with no set theory in it
Section 7.2 of the paper. Before any set theory is spent,
the second tier's consistency argument is stated for an
arbitrary value carrier. Theorem 7.2: if some standard model,
over any carrier at all, has a function domain containing an
element injective and not surjective on the individuals, then
NK with DInf and all of AC-rel is consistent — the proof
combines the satisfaction of DInf in such a model (1.2.308),
choice at standard models (1.2.312), and soundness. The
interface hol_universe packages exactly what such a model
needs: a carrier with domains, application and abstraction
satisfying the frame conditions — full function spaces, truth
values, extensionality, a domain-respecting parameter
interpretation — together with Dedekind-infinite individuals;
the logical constants are supplied by the lambda_universe
interface of the first tier. Any interpretation of
hol_universe yields the model Theorem 7.2 requires, and
thereby the consistency. The interface is the paper's
carrier-generic move: the consistency of full HOL is proved
once, against seven-ish stated conditions on a carrier no
one has built yet, and the building is left to a separate
theorem (1.2.314, 1.2.315).
Source: Paper 023. NEW in Paper 023.""",

"""Concept: harrison_universe — seven assumptions on four constants
Section 8.1 of the paper: the reusable core of Harrison's
universe axiom, rendered as an Isabelle locale. Harrison's
axiom I postulates a type of cardinality strictly above the
individuals, closed under power sets of smaller sets — a
strong limit above aleph-null. The interface replaces
cardinal comparison by a smallness predicate. It fixes four
constants on a carrier: an injective pairing, an injective
encoding of the small collections, a smallness predicate Sm,
and a small Dedekind-infinite collection D0 of individuals.
Seven assumptions: pairing and encoding injective; smallness
downward closed; smallness closed under products; closed
under encoded power collections — the encodings of the small
subcollections of a small collection are themselves small;
D0 small; D0 Dedekind-infinite. Theorem 8.1: from every
interpretation of harrison_universe an interpretation of
hol_universe (1.2.313) is constructed — domains as collections
of encoded functional graphs, abstraction as encoding,
application as decoding — so the consistency of full HOL
follows from the Harrison-style assumptions alone. The
carrier is closed under what building each single type
requires, but not under its own full function space, which
Cantor's theorem would make strictly larger; the carrier as
a whole is accordingly not small. No minimality is claimed:
which cardinal hypothesis the seven assumptions correspond to
exactly is left open (Q120), and no formal equivalence with
Harrison's axiom is asserted. The interface mentions neither
types nor domains nor application, and is, in the paper's
words, reusable verbatim by any consistency argument that
needs full function spaces over an infinite domain.
Source: Paper 023. NEW in Paper 023.""",

"""Concept: The realization in V — full HOL consistent, relative to set theory
Sections 8.2 of the paper: the interfaces are paid for.
Paulson's ZFC_in_HOL axiomatizes a Zermelo-Fraenkel universe
with choice as an Isabelle/HOL type V. Over it the intended
standard model is defined by three equations: the individuals
are omega, the truth values are {0, 1}, and each function
domain is the full V-function space over its argument and
result domains; application is set-theoretic application,
abstraction the formation of a function's graph. Theorem 8.2:
the V-structure satisfies harrison_universe — smallness as
Paulson's, encoding as set comprehension, D0 as omega — and
directly hol_universe, with the successor function on omega
witnessing Dedekind infinitude. Theorem 8.3, the paper's
outer result: NK with DInf and every instance of AC-rel is
consistent, at every signature — full classical higher-order
logic in Church's sense, consistent relative to set theory.
It is Theorem 8.1 applied to the instance of Theorem 8.2, and
depends on V only through the seven assumptions. Two readings
at lower strength are recorded as metatheoretic, not
formalized: choice can be dropped on the set-theory side via
Gödel's constructible universe (the result then holds relative
to ZF), and the construction uses no replacement, so it can
be carried out in Zermelo set theory with choice. And the
discharge is surgical: con{DInf} is exactly the premise the
first tier's model existence (1.2.305) was waiting for, and
the countable Henkin model of DInf is then built in plain
Isabelle/HOL, its construction never mentioning V — the
universe serves one purpose only.
Source: Paper 023. NEW in Paper 023.""",

"""Concept: The rank bound — every domain an element of V_{omega+omega}
Theorem 9.1 of the paper, the type-by-type measure of how
much universe the realization (1.2.315) spends. In the
concrete model, the rank of the individual domain is omega,
and for every object type the rank of its domain is below
omega+omega — hence every domain is an element of
V_{omega+omega}, the union of the stages reached from the
finite stages by finitely many power-set steps: the sets
Zermelo set theory already provides. The mechanism: each
function-space layer is contained in a triple power set of
the union of its argument and result domains, so it raises
the rank by at most three power-set steps, and the limit
ordinal omega+omega absorbs the finite increments. The
statement is one theorem, quantified over the object-level
type itself, a value of the datatype of types. The set of
all domains taken as one object has rank exactly
omega+omega and is not an element of V_{omega+omega} (noted,
not formalized). The bound is the formal basis of the
lower-strength readings at 1.2.315: a single derivation
mentions finitely many types, so its refutation uses only
sets of bounded rank, finitely many power-set steps above
omega — the second tier's price, stated as a number.
Source: Paper 023. NEW in Paper 023.""",
]

FOUNDATIONS = [
"""Foundation: Henkin model — a frame whose function domains may be sparse
A model of a type theory in which each type has a domain,
application is defined between them, every well-formed term
denotes, and the logical constants behave as their rules
require — but a function domain need not contain every
function between its argument and result domains: it contains
the functions the terms of the logic can name, and may omit
others. Named for Leon Henkin, whose completeness proof for
type theory (1950) works over exactly this class. Builds on:
model, function, domain.
Source: Paper 023. NEW in Paper 023.""",

"""Foundation: Standard model — a frame whose function domains are full
The special case of a Henkin model in which every function
domain is the full function space: every set-theoretic
function between the argument and result domains is present.
At standard models, properties that turn on a domain
containing a particular function — a Dedekind witness, a
choice function — are decided by the underlying sets alone;
at Henkin models they are decided by what the domain happens
to hold. Builds on: Henkin model (1.3.270), function space.
Source: Paper 023. NEW in Paper 023.""",

"""Foundation: Deep embedding — a logic's syntax made into data of another logic
One logic (the object logic) is formalized inside another
(the meta-logic) by representing its expressions as values of
a datatype of the meta-logic, and defining its semantics and
its calculus as functions and predicates over that datatype,
the two logics kept strictly apart. Contrasts with a shallow
embedding, where object expressions are translated into
meta-logic expressions of the same shape and no syntax
datatype exists. Only a deep embedding can state and prove
theorems about the object logic's own derivability.
Builds on: datatype, syntax, semantics.
Source: Paper 023. NEW in Paper 023.""",
]

DEFINED = [
"""Defined word: carrier — the one meta-level type inside which all of a formalized model's domains live, since a formalized model's single evaluation function cannot vary its codomain with the object type.
Source: Paper 023. NEW in Paper 023.""",

"""Defined word: sparse — of a function domain in a Henkin model: missing functions the full function space over the same domains would contain; the sparseness is what can make an axiom fail while its semantic shadow holds.
Source: Paper 023. NEW in Paper 023.""",

"""Defined word: footprint — the recorded account of what a proof or a model uses and does not use — which operators, which principles, which sizes of type — kept narrow enough to be checked mechanically.
Source: Paper 023. NEW in Paper 023.""",

"""Defined word: tier — a level of certification, priced by the strength of the certifying system a statement about a logic requires: plain, or strengthened by a universe.
Source: Paper 023. NEW in Paper 023.""",

"""Defined word: rank — of a set in the cumulative universe: the first stage at which it appears as a subset; a bound on rank is a bound on how much of the universe a construction spends.
Source: Paper 023. NEW in Paper 023.""",
]
