#!/usr/bin/env python3
"""Write the Paper 030 concept texts (1.2.405-1.2.411), wrapped at the
house measure (~45 cols), each file starting with two newlines."""
import pathlib, textwrap

T = pathlib.Path.home() / "workspace/thirst-quest/p030/texts"
T.mkdir(parents=True, exist_ok=True)


def wrap(body):
    out = []
    for para in body.strip().split("\n\n"):
        lines = para.split("\n")
        if len(lines) == 1 and (lines[0].startswith("# ") or lines[0].startswith("- ")):
            out.append(lines[0])
        else:
            out.append(textwrap.fill(" ".join(lines), width=45,
                                     break_long_words=False,
                                     break_on_hyphens=False))
    return "\n\n" + "\n\n".join(out) + "\n"


def put(name, body):
    (T / name).write_text(wrap(body), encoding="utf-8")
    print("wrote", name)


put("c405.txt", """
Concept: the periodic Anderson-Bernoulli operator — the random operator at the centre of Paper 030. On the line of whole numbers it steps to each neighbour and adds a potential: a fixed bounded background v, repeating with some period, plus a disorder term — a strength lambda times a coin toss at each site, heads or tails with the same chance p at every site, the tosses independent. The spectrum that almost every toss pattern gives is one and the same compact set, and it does not depend on p: every finite pattern of heads and tails has positive chance, so every pattern's spectrum is already inside the common one. The least period of the background, written q(v), is the paper's organising quantity. Source: Paper 030.
NEW in Paper 030.
""")

put("c406.txt", """
Concept: the minimal background period — the paper's first theorem (Theorem 1.1): three is the least background period at which infinitely many bounded gaps can occur. Collect into one class the periods for which some strength lambda gives a spectrum with infinitely many bounded gaps; the least member of that class is 3. Below it the count is finite by the record the paper builds on: at period one the classical Anderson formula gives the spectrum as two closed intervals, and at period two a theorem of Wood (also Damanik, Fillman and Gohlke) gives at most four closed intervals — finitely many gaps either way. Minimality is priced over the period alone: no smaller background can carry the phenomenon at any strength. Source: Paper 030.
NEW in Paper 030.
""")

put("c407.txt", """
Concept: the explicit period-three model — the paper's second theorem (Theorem 1.2): one concrete background and strength at which infinitely many bounded gaps occur, with the gaps piling up at one energy from the right. The background is v = (0, -11493/1000, -153/125), repeating with period three, and the strength is lambda = 6083/500; the decimals are exact fractions, and the whole verification of the model is exact (1.2.418). For every chance p strictly between 0 and 1 the almost-sure spectrum is the same compact set; inside it sits an energy E* between 0.56803 and 0.568031, and pairwise distinct bounded gaps lie above E* with their tops tending down to E*. The theorem is an existence proof by exhibition: the model is written down, not merely shown to exist. Source: Paper 030.
NEW in Paper 030.
""")

put("c408.txt", """
Concept: stability under parameter perturbations — the paper's corollary (Corollary 1.4): the infinite-gap phenomenon of the explicit model (1.2.407) is not a knife-edge accident of its exact fractions. In the normalised parameter space, where the background's first entry is set to 0, there is an open neighbourhood of the model's parameters in which every model has infinitely many bounded gaps, still piling up from the right, at an accumulation energy that depends on the parameters in the smoothest strong sense — real-analytically. The proof spends two facts: the connection function of 1.2.410 varies smoothly in energy and parameters together with a strictly positive energy-slope, so the implicit function theorem gives the accumulation energy as an analytic function; and every strict inequality the construction rests on persists under small changes, by continuity, while the block identities of 1.2.409 are exact and do not move at all. Source: Paper 030.
NEW in Paper 030.
""")

put("c409.txt", """
Concept: the eight three-step blocks — the algebra the paper computes with. A one-step transfer matrix carries a solution of the eigenvalue equation across one site; three steps across one period of the background, with the three coin values of the period chosen in advance, give a block. There are eight blocks, one for each pattern of three coin values; each is a product of three one-step matrices, turned by the fixed conjugation that reverses a sign. Four earn names: A, R, C and B for the patterns 000, 001, 010 and 011, and D is C squared. Two identities run the paper: R times the inverse of A times C is exactly B — an exact cancellation, not an approximation — and changing the first coin of a block shears it by a fixed matrix whose one entry is the energy minus lambda. On slopes, written as the negative ratio of a vector's entries, each block acts by a fractional-linear map, and the paper computes in that one coordinate throughout. Source: Paper 030.
NEW in Paper 030.
""")

put("c410.txt", """
Concept: the transverse heteroclinic connection — the joining at the heart of the paper. The block A has a direction that solutions grow along and a direction they decay along; the block B has its own pair. The connection function measures, at each energy, the gap between B's growing direction, carried across the doubled block D, and A's decaying direction. At one energy E* the gap is exactly zero: the solution decaying from the left and the solution decaying from the right are one solution, decaying both ways — a genuine square-summable eigenfunction at E*, built by the joining. The root E* is not approximated into place: exact fraction bounds locate it inside an interval of width one part in a million (1.2.418). Every later construction of the paper is hung on this joining: the towers accumulate at its two directions (1.2.412), and the trace whose zeros give spectral points vanishes through it (1.2.417). Source: Paper 030.
NEW in Paper 030.
""")

put("c411.txt", """
Concept: transversality by the Wronskian — the paper's Proposition 2.1, after Fillman and Wood: the joining of 1.2.410 is transverse, and the proof is a counting of squares. The derivative of the connection function at the joined energy equals the sum of the squares of the joined eigenfunction over all sites — its squared length — which is strictly positive because the function is not zero. So the connection function crosses zero at a nonzero slope: it is a genuine local coordinate for energy near E*, and energies in the construction can be defined by prescribing values of it. The fact is load-bearing at three points: it makes energy a coordinate, it controls how the tower scales move when energy moves with the whole-number choices held fixed, and it is the slope the stability corollary's implicit function spends (1.2.408). The Wronskian computation itself is short: from site to site the Wronskian of the two decaying solutions changes by exactly the square of the joined function at that site. Source: Paper 030.
NEW in Paper 030.
""")
