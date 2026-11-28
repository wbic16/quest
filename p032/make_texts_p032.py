#!/usr/bin/env python3
"""Write the Paper 032 (Alpöge remark) texts, wrapped at the house
measure (~45 cols), each file in the form the integrate script expects."""
import pathlib, textwrap

T = pathlib.Path.home() / "workspace/thirst-quest/p032/texts"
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
put("c458.txt", """
Concept: the Riemann Hypothesis — the statement at the centre of Paper 032, posed by Riemann in 1859. The zeta function (1.3.345) has zeros, and the primes' irregularity is written in where they lie: the trivial zeros at the negative even whole numbers, and the rest inside the strip where the real part lies between 0 and 1. The hypothesis says every zero of the second kind has real part exactly one half — all of them on one line. The piece that brings it here opens by saying what rides on it: optimal control on the count of prime numbers of a given size. The artifact of Paper 032 states the claim in its own predicate and proves mathlib's RiemannHypothesis beside it (50.1.2); the standing of the proof is filed at 1.2.460, and the identification of the formal statement with the community's hypothesis is Q163. Source: Paper 032.
NEW in Paper 032.
""")

put("c459.txt", """
Concept: the Generalized Riemann Hypothesis, in the Dirichlet form Paper 032 files. For every Dirichlet character (1.3.346), its L-function twists the zeta function's sum by a periodic pattern; the generalized hypothesis says every zero of every such L-function inside the critical strip lies on the same line, real part one half. The artifact proves it in two strengths — for primitive characters, and for all characters — and carries the nonvanishing to the right of the line as a separate theorem: no Dirichlet L-function vanishes where the real part exceeds one half, the pole of the principal character at s = 1 excepted by the statement's own guard (50.1.2). The author expects the method to reach the Extended Riemann Hypothesis in time; that expectation stands as his, at Q165. Source: Paper 032.
NEW in Paper 032.
""")

put("c461.txt", """
Concept: multiplicity over the integers — the obstacle at the centre of Paper 032, in the piece's own framing. Over function fields, Stepanov's argument for the Riemann Hypothesis builds a divisor involving multiplicity: an auxiliary object vanishing to high order, the order counted by differentiation. Over the integers there is no differentiating whole numbers, so the multiplicity the argument wants has no native source — in the piece's words, multiplicity is hard to find over the integers, corresponding to something like differentiating whole numbers. The whole method the piece reports is a manufacture of this missing multiplicity by other means (1.2.462). Source: Paper 032.
NEW in Paper 032.
""")

put("c462.txt", """
Concept: chained theta lifts — the device of Paper 032, as the piece reports it. A theta lift carries automorphic forms from one group to another; chained, each lift mimics the multiplicity a derivative would have given (1.2.461), and the chain's length sets how much multiplicity is won. The piece gives one line as its crux: for the von Mangoldt sum of length X, the suggested length of the chain of theta lifts was the square root of X — and yet, the author asks, what else could it be? The timeline prices the device without romance: the cost of each lift is computed precisely, the naive count stops at two-thirds of what is needed, and the rest is fought for with divisibility of the iterated lift and an extra averaging across Hecke characters (50.1.4). The mechanism stands as the author reports it — the narrative is his, the mathematics is in the artifact, and the book files the device as claimed, not as checked. Source: Paper 032.
NEW in Paper 032.
""")

put("c463.txt", """
Concept: announcement before mastery — the ordering Paper 032 confesses in its own words. Its author presents the world, he writes, with a complete argument before having mastered a massive neighbourhood around its mathematics; he declines to publish the generated write-up — some massive unreadable travesty of slop, in his phrase — and presents the Lean formalization alone, meaning to understand the argument, simplify it, and write it properly afterwards. The customary order of a proof's life — master the ground, write the argument, announce, be checked — is reversed at both ends: the checking is handed to a kernel and a community first, and the author's own mastery is scheduled last. The piece is plain that the ordering was forced by feeling rather than chosen as strategy: he could not live if he waited even longer, and says so. Source: Paper 032.
NEW in Paper 032.
""")

# ------------------------------------------------------------- foundations
put("f345.txt", """
Foundation: the Riemann zeta function. For a complex number s whose real part exceeds 1, the zeta function is the sum of 1/n^s over all counting numbers n — one term per whole number, so the primes are inside it from the start: the sum factors, once and only once, as a product over the primes, and the count of primes of a given size is written in the function's behaviour. The function is continued past that first region to the whole plane but one point — s = 1, where it blows up — and the continued function has zeros: at every negative even whole number, the trivial zeros, and inside the strip where the real part lies between 0 and 1, the zeros the Riemann Hypothesis (1.2.458) is about. Builds on: the counting numbers, the primes among them, and the everyday notions of sum, product, and continuation. Source: Paper 032.
""")

put("f346.txt", """
Foundation: a Dirichlet character, and its L-function. Fix a counting number N, the modulus. A Dirichlet character of modulus N is a rule giving each whole number a value: the rule repeats with period N; it gives zero exactly on the numbers sharing a factor with N; it multiplies — the value on a product is the product of the values; and its nonzero values are roots of unity, points on the unit circle. Its L-function twists the zeta function's sum by the rule: the sum of the character's value at n, divided by n^s, factoring over the primes as the zeta function does, each prime's factor carrying the twist. A character is primitive when it is not merely a smaller modulus's rule lifted to N. Builds on: the zeta function (1.3.345), periodicity, and multiplicativity. Source: Paper 032.
""")

print("concepts + foundations done")
