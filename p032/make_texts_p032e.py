#!/usr/bin/env python3
"""Paper 032 machines catalogue texts, in the catalogue's own style."""
import pathlib, textwrap

T = pathlib.Path.home() / "workspace/thirst-quest/p032/texts"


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


put("edit_machines32.txt", """
CHAPTER 50 (Paper 032 — the Riemann remark)

M1 — the chain of theta lifts. States: the lift levels between totally definite unitary groups, the representation at each level carrying a summand with the character power µ_j[t]; the multiplicity won, m. Moves: each lift is one application of the seesaw — the period of the iterated lift a Bessel period independent of the Hecke characters — and the chain's length is set by the sum it must master, the square root of X for a von Mangoldt sum of length X. The gap named for the machine, stated by the piece: the cost computation stops the chain at two-thirds a priori; the missing third is supplied outside the chain (divisibility of the m-fold lift; a gcd glued across Hecke characters), so the chain alone does not close. Home: 50.1.2; concept 1.2.462. [stated]

M2 — the Stepanov bootstrap. States: a positivity W(1_S) at least 0, won by a determinant, read as Stepanov with multiplicity one; then the same positivity re-won at higher multiplicity by feeding the machine its own output through M1's lifts. Moves: determinant to positivity; positivity, interpreted, to the next round's multiplicity. The gap named for the machine: the interpretation step itself — that a determinant's sign is Stepanov's multiplicity in disguise is over function fields a theorem's shape, and over the integers the bet the whole argument rides on. Home: 50.1.2; concept 1.2.461. [stated]
""")

put("edit_machines32_inferred.txt", """
M3 — the claim-checking machine. States: ANNOUNCED (a claim and a pointer); ARTIFACT (the checkable object published entire); KERNEL CHECK (the object compiled by parties other than its author, its axioms printed); COMPARATOR (the statement audited symbol by symbol, the code compiled under independent kernels); EXPOSITION (a human text that masters the argument). Moves, as the piece ran them: ANNOUNCED and ARTIFACT together; KERNEL CHECK within the day by strangers, the house's own run of the full cone still building at filing; COMPARATOR named and awaited; EXPOSITION deferred by the author's own plan. The illegal combinations it cannot rule out: KERNEL CHECK green while COMPARATOR fails — a proved statement that is not the intended one, with every earlier state reporting success; and EXPOSITION never firing at all. Home: 50.2.1; concepts 1.2.460, 1.2.463. [synthesis]
""")

print("machines catalogue texts done")
