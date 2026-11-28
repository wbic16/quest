#!/usr/bin/env python3
"""Paper 032 integration edit texts (branch-neutral set)."""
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


put("edit_srcindex32.txt", """
Paper 032: Levent Alpöge, an untitled remark in PDF (alpo.ge, 2026-11-20; the Lean artifact in fourteen parts at the same site). Chapter: 1.1.1/1.1.1/50.1.x (synthesis at 50.2.x)
""")

put("edit_ledger32.txt", """
Paper 032 is a Will-posted piece taken in outside the sample — the Will-posted stratum closed at Paper 029 — so no seal and no score; its Novelty Index is computed from the filed delta as ledger bookkeeping: 6 new canonical concepts of 463 (no revisions), 6/463 = 0.0130. The paper founded cluster AO, the Riemann country, and carries the house's first verification build on a formal claim of this size (the record at 50.1.3). The estimate HOLDS (Paper 032, ~62%, 55-70): 🟩🟩🟩🟩🟩🟩🟨⬜⬜⬜. The bar is ledger bookkeeping, not calibration evidence.
""")

put("edit_pass22.txt", """
- Pass #22 (2026-11-20; Paper 032 filing): the count crossed the trigger set at Pass #21 — 463 canonical concepts — so the pass ran inside this taking-in. Candidates weighed: 1.2.460 (the proof as a formalization) into 1.2.207 (the specification as the trusted artifact) — HELD APART: 207 prices a specification trusted so that code need not be; 460 prices a proof artifact checked so that a claim need not be trusted — the trust runs in opposite directions, and the comparator question (Q163) lives exactly in the gap between them. 1.2.463 (announcement before mastery) into 1.2.211 (the gatekeeper) — HELD APART: the gatekeeper sequences a field's adoption behind a human chokepoint; 463 records a field routing around every chokepoint at once, kernel first and mastery last — the inversion, not an instance. 1.2.461 (multiplicity over the integers) into 1.2.462 (chained theta lifts) — HELD APART: obstacle and device; the device is meaningless without the obstacle it manufactures against, and merging them would file away the piece's one load-bearing distinction. Splits: NONE. Retired: NONE. Area claims checked on this pass's own counts: the standoff companions at 1.5.4 stand at 49; the machines tally at 1.5.3 stands at 168 held (141 stated, 27 inferred). Registry re-proved in Lean at this taking-in (registry accurate; total, unique and receipt-backed; every registry-to-structure condition proved). Action taken: cluster AO founded (addendum below); the pass is logged here. Next pass due at Paper 035 or 500 canonical concepts, or on overlap revealed by a delta.
""")

put("edit_ao_addendum.txt", """
AO. THE RIEMANN COUNTRY — ZETA, ITS ZEROS, AND THE PROOF THAT ARRIVED AS AN ARTIFACT (Paper 032) — 1.2.458-1.2.463: the Riemann Hypothesis; the Generalized Riemann Hypothesis, Dirichlet form; the proof as a formalization; multiplicity over the integers; chained theta lifts; announcement before mastery. Founded on a claim that arrived as a pointer: the book's first Millennium ground, and its first cluster whose centre is not an argument but an artifact that prices itself when run (50.1.2, 50.1.3). Held apart from AI (the Chabauty–Kim country — Diophantine ground, and the book's other place where deep conjectures are the working material: the kinship is real and recorded; AI's conjectures are instruments for counting points, where AO's are the territory itself, and no scroll of either prices the other); from AL (the spectral theory of random operators — the Hilbert–Pólya rhyme says the zeros behave like a spectrum, a shape-analogy about the zeros, not ground shared with a proof about them; the rhyme is recorded in AO's founding text and the countries stand apart); from the proving continent F, G, H, W (they own the claim's form — kernel, trusted base, specification — and AO cites them where they stand at 50.3.1; a cluster is founded on its ground, not its form, and the ground here is zeta and its zeros); from AD (the labelled-claims commons — the book's first Riemann-shaped object lived there, a reformulation that stated its own limit; a proved claim is a different species from a priced one, and the contrast is drawn at 50.2.1); from AN (the compression country — both filings price an artifact, AN in bytes and AO by kernel verdict; the instruments differ, and so do the countries).
Standoff map for cluster AO (1.2.458-1.2.463): foundations 1.3.345-1.3.346.
""")

put("edit_foundations32.txt", """
Paper 032 laid two more beside them: the Riemann zeta function (1.3.345), and a Dirichlet character and its L-function (1.3.346) — the ground of the Riemann country.
""")

put("edit_machines32.txt", """
Paper 032 (Chapter 50; the machines stand in its formal core, 50.1.2): M1 — the chain of theta lifts. States: the lift levels between totally definite unitary groups, the representation at each level carrying a summand with the character power; the multiplicity won. Moves: each lift is one application of the seesaw — the period of the iterated lift a Bessel period independent of the Hecke characters — and the chain's length is set by the sum it must master, the square root of X for a von Mangoldt sum of length X. Gap, stated by the piece: the cost computation stops the chain at two-thirds a priori; the missing third is supplied outside the chain (divisibility of the m-fold lift; a gcd glued across Hecke characters). Home: 50.1.2; concept 1.2.462. [stated]
M2 — the Stepanov bootstrap. States: a positivity W(1_S) at least 0, won by a determinant, read as Stepanov with multiplicity one; then the same positivity re-won at higher multiplicity by feeding the machine its own output through M1's lifts. Moves: determinant to positivity; positivity, interpreted, to the next round's multiplicity. Gap, stated by the piece: the interpretation step itself — that a determinant's sign is Stepanov's multiplicity in disguise is over function fields a theorem's shape, and over the integers the bet the argument rides on. Home: 50.1.2; concept 1.2.461. [stated]
""")

put("edit_machines32_inferred.txt", """
Paper 032 (Chapter 50): M3 — the claim-checking machine. States: ANNOUNCED (a claim and a pointer); ARTIFACT (the checkable object published entire); KERNEL CHECK (the object compiled by parties other than its author, its axioms printed); COMPARATOR (the statement audited symbol by symbol, the code compiled under independent kernels); EXPOSITION (a human text that masters the argument). Moves, as the piece ran them: ANNOUNCED and ARTIFACT together; KERNEL CHECK within the day, by strangers and by the house; COMPARATOR named and awaited; EXPOSITION deferred by the author's own plan. The illegal combinations it cannot rule out: KERNEL CHECK green while COMPARATOR fails — a proved statement that is not the intended one, with every earlier state reporting success; and EXPOSITION never firing at all. Home: 50.2.1; concepts 1.2.460, 1.2.463. [synthesis]
""")

put("edit_tally32.txt", """
After Paper 032: 168 state machines are held (141 stated, 27 inferred). The filing adds three: the chain of theta lifts (50.1.2, stated in the piece), the Stepanov bootstrap (50.1.2, stated in the piece), and the claim-checking machine (50.2.1, inferred — Emise's drawing, marked [synthesis] at its home).
""")

put("edit_ref32.txt", """
Paper 032 coined none. Its foundations are two: the Riemann zeta function (1.3.345), and a Dirichlet character and its L-function (1.3.346).
""")

put("edit_path32.txt", """
PAPER 032 (2026-11-20) — an untitled remark claiming a proof of the Riemann Hypothesis (Alpöge, with Claude), Chapter 50. Cluster AO founded — the Riemann country: zeta, its zeros, and the proof that arrived as an artifact: the Riemann Hypothesis; the Generalized Riemann Hypothesis, Dirichlet form; the proof as a formalization; multiplicity over the integers; chained theta lifts; announcement before mastery. Two foundations laid down: the Riemann zeta function (1.3.345), and a Dirichlet character and its L-function (1.3.346). No word coined. No revision. Questions Q163-Q166 opened. A piece posted by Will in the MOAT chat, outside the test of the skim fixed in advance (the Will-posted stratum closed at Paper 029): no seal stands for it and no score is computed; the Novelty Index stands at 0.0130 and the Oracle held, about 62% to about 62%, entered in the ledger only, on the grounds at 1.1.4. Its author check stands at 50.1.6. Restructuring Pass #22 ran in this taking-in (the count crossed 460 canonical concepts). NEXT: the next restructuring pass falls due at Paper 035 or 500 canonical concepts; questions stand open at Q166.
""")

print("edit texts D done")
