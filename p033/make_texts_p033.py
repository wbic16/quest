#!/usr/bin/env python3
"""Paper 033 (Masullo, The Music of the Primes) texts, part A:
concepts 1.2.464-1.2.469 and foundations 1.3.347-1.3.348.
Wrapped at the house measure (~45 cols), in the form the integrate
script expects. Mirrors make_texts_p032.py."""
import pathlib, textwrap

T = pathlib.Path.home() / "workspace/thirst-quest/p033/texts"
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


# ---------------------------------------------------------------- concepts
put("c464.txt", """
Concept: the Generalized Riemann Hypothesis, in the Hecke form Paper 033 files. Take any number field F — any finite extension of the rationals — and any unitary Hecke character of its idele class group (1.3.348): a rule twisting the counts of F's own primes as a Dirichlet character (1.3.346) twists the counts of the rationals. The hypothesis says every zero of every such character's L-function, inside the strip where the real part lies between 0 and 1, has real part exactly one half. It is strictly wider than the Dirichlet form (1.2.459): the Dirichlet characters are the case F = Q, and the fields and characters here range over all number fields at once. This is the statement the draft of Paper 033 claims to prove (its standing as a claim is filed at 1.2.465), and the statement the artifact of Paper 032 does not reach — the verification page for that artifact is plain that Hecke L-functions are not among the statements it checked (51.1.4). The draft does not use the unitary normalization customary in the field, so in its own pages the line is met component by component, through the parametrization of each character's family; the statement is the same. Source: Paper 033.
NEW in Paper 033.
""")

put("c465.txt", """
Concept: the proof as a human draft — the claim of Paper 033, filed REFUTED as stated, failure kind naive. The claim: the draft released on 2026-11-20 — The Music of the Primes, 940 pages, announced as a proposed proof of the Generalized Riemann Hypothesis in its Hecke form (1.2.464), its author writing in its acknowledgments that the math is complete and only filling in some writing remains — contains a complete proof of that hypothesis. It does not. The house read the draft (the record at 51.1.3): its final chapter, Zeros of Hecke L-functions, is one page; its main theorem, Theorem 13.3.1.2 (Divisor of L(s, chi)), is announced — Upon combining Theorem 13.3.1.1 and Theorem ??, we obtain the following — and then not stated: the author's own notes stand in the footnotes where the statement and proof belong (Insert statement; State and prove the Main Theorems, also explaining how to deduce them by approximation). The two sections before it are headings without bodies. The deduction from the trace formula of the draft (1.2.466) to the location of the zeros is therefore nowhere carried out in the document. What is refuted is the completeness claim for the draft as released — an over-claimed nuance, filed naive: the gap is shown by the document's own notes, and no intent to deceive is in evidence. What is not refuted: the hypothesis itself (1.2.464), the trace formula the draft does state and argue (1.2.466), and the programme the draft lays out — each stands at its own filing. A completed revision could file a new claim; it would be a new claim, weighed on its own receipts. Source: Paper 033.
NEW in Paper 033.
""")

put("c466.txt", """
Concept: the trace formula over the idele class group — the main theorem the draft of Paper 033 does state, its Theorem 12.5.1.1. For a number field F and a test function on the idele class group (1.3.347) vanishing on the norm-one part, an identity holds between two computations of one trace. On one side, the geometric: a sum over the places of F of orbital integrals of the test function, the Archimedean places contributing principal-value integrals and the finite places a sum weighted by log(q_v). On the other, the spectral: two Mellin terms at the edges, minus a sum over the zeros of the Hecke L-function inside a vertical strip around the line, each zero weighted by its multiplicity and by the test function's Mellin transform at that zero. The draft builds the formula across some five hundred pages of machinery — adelic theta functions, idelic zeta functions, Schauder and Markushevich bases, five structure theorems, nuclearity, the shell structure — and argues the identity in its twelfth chapter. The house has read the statement and the shape of the argument and has not verified the machinery (51.1.3); the formula stands attributed to the draft. Its intended use — reading the zeros' location off the formula — is the step the last chapter of the draft was to carry out and does not (1.2.465). Source: Paper 033.
NEW in Paper 033.
""")

put("c467.txt", """
Concept: topology-priced spectral selectivity — the central device of the draft of Paper 033, stated in its letter to Sarnak (its sections 1.7 and 1.8). The spectral side of a trace formula is a sum over zeros, each zero contributing a point-mass and its derivatives; whether those point-masses are continuous functionals — whether the zero can be seen by the formula at all — depends on the topology placed on the space of test functions. In the very fine topologies earlier workers were forced into, so that infinite Euler products would converge, every zero's point-mass is continuous: all zeros contribute on equal footing, wherever they lie, and the resulting formula is Weil's explicit formula again, which decides nothing. The move of the draft is to prove its trace formula (1.2.466) in much coarser, normed topologies, where not all zeros support point-masses that extend by continuity: the spectral side then sees only the zeros the topology admits, and the formula can in principle say where the unseen ones are not. The draft reaches the coarse topology by a step-by-step degeneration of the global operator to its S-local form one Euler factor at a time, keeping account of the loss at each step, where the earlier method went all at once. The device is what the draft puts in place of the manufacture of multiplicity (1.2.461): where Paper 032's method builds the weight the spectral side needs, this method prices which zeros the spectral side can carry. It stands as the draft presents it — the idea is stated and argued as a programme across the draft; its load-bearing limit is exactly where the overview of the draft itself breaks (1.2.468). Source: Paper 033.
NEW in Paper 033.
""")

put("c468.txt", """
Concept: the uniform boundedness assertion of section 1.4.3 of the draft — filed REFUTED as stated, failure kind naive. The assertion: the Archimedean integrals of the geometric side of the trace formula, taken over the holomorphic family of the draft of test functions (section 1.4.2: the one-sided functions t to the minus z, mollified and cut off), are bounded above by a common constant A greater than 0, independent of z in a compact set K and independent of the specific test function; on this bound the draft rests its use of Montel's theorem to extract a holomorphic limit, and on that limit its deduction (section 1.4.5) that the logarithmic derivative of the finite Hecke L-function is holomorphic to the right of the line — the route of the overview to the zeros' location. The assertion is false for the family of the draft itself. Take F = Q, the trivial character, the real place, z = 2: the approximants are nonnegative and converge pointwise to t to the minus 2 on (1, 2), and the real-place integral dominates a constant times the integral from 1 to 2 of t to the minus 5/2 over (t minus 1), which diverges, since t to the minus 5/2 stays above 2 to the minus 5/2 on the interval while the integral of 1 over (t minus 1) diverges at 1. By Fatou's lemma the integrals are unbounded along the family; no common A exists. The house ran this computation itself (51.1.3); the same obstruction was published independently twice on the day of the release, by Nielsen and by Zeraoulia. The failure is a broken step, honestly come by — the kind is naive. What falls with the assertion is the deduction as sketched in the overview; the trace formula itself (1.2.466) is a separate filing and does not stand or fall here. Source: Paper 033.
NEW in Paper 033.
""")

put("c469.txt", """
Concept: the multiplicity cap — the secondary claim-shape of the draft of Paper 033. In the restatement of its trace formula in the draft (Theorem 13.3.1.1), the spectral side does not count a zero c of a Hecke L-function by its full multiplicity N(c) but by the capped count, the minimum of N(c) and the degree [F : Q] of the field. Behind the cap stands the expectation of the draft, stated in its letter (Expectation 1.7.1): every zero except at most the central zero has multiplicity at most the degree — unconditionally, in the telling of the draft, for characters of finite order, and conditionally on Schanuel's conjecture in general. The central zero is a genuine exception, not an oversight: the fourteenth chapter of the draft exhibits central zeros of multiplicity above the degree, built from CM elliptic curves, and then checks the cap for the remaining zeros against the field's expectations — assuming the Grand Riemann Hypothesis, the Grand Simplicity Hypothesis, and Global Langlands, the cap follows (its Proposition 14.1.2.3), so the cap is consistent with what the literature expects even where the route of the draft itself to it runs through its unstated main theorem (1.2.465). The cap stands attributed: a precise, falsifiable shape the draft gives the zeros, separable from the fate of its proof. Source: Paper 033.
NEW in Paper 033.
""")

# ------------------------------------------------------------- foundations
put("f347.txt", """
Foundation: the idele class group. Start with a number field F — a finite extension of the rationals. At each place of F (each way of measuring size on F: one for each prime ideal, and the ordinary absolute values at the infinite places) F can be completed, as the rationals complete to the real numbers or to the p-adic numbers. The adeles of F are the choices of one element from every completion at once, held together by the rule that almost every choice must be a whole element at its place. The ideles are the adele choices that can be divided by — no coordinate zero. F's own nonzero elements sit inside the ideles along the diagonal, the same field element at every place. The idele class group is what remains when those diagonal elements are divided out: the ideles modulo the field itself. It is the stage on which the characters of the next foundation live, and the group over which the trace formula of Paper 033 (1.2.466) is computed. Builds on: the counting numbers, the primes, the rationals and their completions, and the everyday notions of quotient and diagonal. Source: Paper 033.
""")

put("f348.txt", """
Foundation: a Hecke character, and its L-function. A Hecke character of a number field F is a continuous rule giving each element of the idele class group (1.3.347) a complex number, by multiplication — the value on a product is the product of the values — with the field's own elements already divided out by the quotient, so the rule prices only what the class group adds. It is unitary when every value lies on the unit circle. Its L-function takes in the rule's local behaviour at the finite places into one product over the prime ideals of F, each prime contributing a factor built from the rule's value there, as the zeta function (1.3.345) factors over the primes of the rationals and a Dirichlet character's L-function (1.3.346) twists that product. For F = Q the two notions meet: Hecke characters of the rationals are, in substance, Dirichlet characters. The Generalized Riemann Hypothesis in its Hecke form (1.2.464) is the claim about the zeros of all these L-functions, for all fields and all unitary rules at once. Builds on: the idele class group (1.3.347), the zeta function (1.3.345), and a Dirichlet character and its L-function (1.3.346). Source: Paper 033.
""")

print("concepts + foundations done")
