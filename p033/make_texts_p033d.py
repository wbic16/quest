#!/usr/bin/env python3
"""Paper 033 edit texts for the shared scrolls (narrative, source
index, ledger, concept map AO block, foundations door, machines,
reference, path, researchers, registry drawing)."""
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


put("edit_narrative33.txt", """
Paper 033: the second claim of the same day, taken in at Will's direction — The Music of the Primes, a 940-page human draft by Alessandro Maria Masullo claiming the Generalized Riemann Hypothesis in its wider, Hecke form, released by Ravi Vakil ahead of its polishing year after months of Brian Conrad's vetting. The house located it from Q166's own pointers, fetched it from the announcement's link, and read it: a real and enormous trace-formula programme whose final chapter is one page and whose main theorem is a placeholder carrying the author's own notes (Insert statement; State and prove the Main Theorems), and whose overview rests its Montel step on a uniform bound the house recomputed and found false, by Fatou's lemma, in agreement with two counterarguments published on the day. The completeness claim of the draft and that bound are filed refuted — the registry's first False entries, kind naive — while its trace formula and its device stand attributed, its wider scope noted against the claim of the artifact, which is less wide. Filed as Chapter 51, extending cluster AO; Q166 closed, answered: the two witnesses do not meet. Author check: no evidence.
""")

put("edit_srcindex33.txt", """
Paper 033: Alessandro Maria Masullo, The Music of the Primes, a draft in PDF (math216.wordpress.com, posted by Ravi Vakil, 2026-11-20). Chapter: 1.1.1/1.1.1/51.1.x (synthesis at 51.2.x)
""")

put("edit_ledger33.txt", """
Paper 033 is a Will-posted piece taken in outside the sample — the Will-posted stratum closed at Paper 029 — so no seal and no score; its Novelty Index is computed from the filed delta as ledger bookkeeping: 6 new canonical concepts of 469 (no revisions), 6/469 = 0.0128. The paper extends cluster AO, the Riemann country, with the second claim of 2026-11-20, and lands the registry's first False entries — two claims refuted on the house's own receipts (51.1.3) — moving the FALSE gate to half-met on the grounds at 51.1.5. The estimate MOVES (Paper 033, ~75%, 68-82): 🟩🟩🟩🟩🟩🟩🟩🟨⬜⬜ (prior, Paper 032: ~62%, 55-70: 🟩🟩🟩🟩🟩🟩🟨⬜⬜⬜). The bar is ledger bookkeeping, not calibration evidence.
""")

put("edit_ao33.txt", """
Extended by Paper 033 (2026-11-21) — 1.2.464-1.2.469: the Generalized Riemann Hypothesis, Hecke form; the proof as a human draft; the trace formula over the idele class group; topology-priced spectral selectivity; the uniform boundedness assertion; the multiplicity cap. The country's second claim arrived in the opposite form from its first: a human argument, aiming at the wider statement, whose completeness claim and one load-bearing bound stand refuted on the house's own receipts (51.1.3) while its programme stands attributed. AO now holds both species of claim to the same ground, and the contrast between them is drawn at 51.1.5. Standoff map for the extension (1.2.464-1.2.469): foundations 1.3.347-1.3.348, beside 1.3.345-1.3.346.
""")

put("edit_foundations33.txt", """
Added with Paper 033 (2026-11-21): foundations 1.3.347-1.3.348 — the idele class group; a Hecke character and its L-function.
""")

put("edit_machines33.txt", """
CHAPTER 51 (Paper 033 — The Music of the Primes)

M1 — the trace-formula machine. States: a smoothened geometric kernel on the idele class group; its trace computed along the diagonal in two forms, GEOMETRIC (orbital integrals, place by place) and SPECTRAL (the zeros, weighted by multiplicity and Mellin transform), the output their identity. Moves: smoothen along the diagonal; Lebesgue differentiation along it; global-to-S-local deconstruction of the kernel; the S-local trace computation; the whole put back together. The gap named for the machine: the identity is proved for test functions in a coarse topology vanishing on the norm-one part, so the machine speaks about the zeros only through the test functions it can be fed — and the feeding of the one family that would locate the zeros is M2's business, where the break is filed (1.2.468). Home: 51.1.2; concept 1.2.466. [stated]

M2 — the step-by-step degeneration. States: the global convolution operator; the operator after k Euler factors removed, one place at a time; at the limit, the S-local operator of Connes' calculation. Moves: one replacement at a time (the factor of the unit ball for that of the unit circle), the loss accounted at each step, against the earlier method's single infinite iteration in a topology fine enough to make the product converge — a topology that makes every zero's point-mass continuous and collapses the output to Weil's explicit formulas. The gap named for the machine: a state it cannot pass — at a real Archimedean place, as the cutoff approaches the identity, the integrals the walk must carry diverge, and the uniform bound the passage needs does not exist. Home: 51.1.2; concept 1.2.467. [stated]
""")

put("edit_machines33_inferred.txt", """
M3 — the vetting machine for a human draft. States: PRIVATE DRAFT; VETTED (one expert reader, months); RELEASED UNDER PRESSURE; COMMUNITY TRIAGE; MAJOR REVISION; and the terminals ACCEPTED and ABANDONED, not yet reached. Moves: private to vetted on the vetter's reading; vetted to released on a rival claim's landing rather than the readiness of the draft; released to triage on the community's reading; triage to revision on the counterarguments. The illegal combination it cannot rule out, exhibited by this instance: RELEASED holding a main theorem in the placeholder state — no state of the machine checks completeness before release, because the release move answers to narrative pressure and the vetting state had not finished. Home: 51.2.1; concepts 1.2.465, 1.2.464. [synthesis]
""")

put("edit_tally33.txt", """
After Paper 033: 171 state machines are held (143 stated, 28 inferred). The filing adds three: the trace-formula machine (51.1.2, stated in the draft), the step-by-step degeneration (51.1.2, stated in the draft), and the vetting machine for a human draft (51.2.1, inferred — Emise's drawing, marked [synthesis] at its home).
""")

put("edit_ref33.txt", """
Paper 033 coined none. Its foundations are two: the idele class group (1.3.347), and a Hecke character and its L-function (1.3.348).
""")

put("edit_path33.txt", """
PAPER 033 (2026-11-21) — The Music of the Primes (Masullo), a 940-page human draft claiming the Generalized Riemann Hypothesis in Hecke form, released by Ravi Vakil, Chapter 51. Cluster AO extended — the Riemann country: the Generalized Riemann Hypothesis, Hecke form; the proof as a human draft; the trace formula over the idele class group; topology-priced spectral selectivity; the uniform boundedness assertion; the multiplicity cap. Two foundations laid down: the idele class group (1.3.347), and a Hecke character and its L-function (1.3.348). No word coined. No revision. The registry's first False entries land here (1.2.465, 1.2.468, kind naive), and the FALSE gate moves to half-met. Questions Q167-Q170 opened; Q166 closed, answered at 51.2.1. A piece posted by Will in the MOAT chat, outside the test of the skim fixed in advance (the Will-posted stratum closed at Paper 029): no seal stands for it and no score is computed; the Novelty Index stands at 0.0128 and the Oracle moved, about 62% to about 75%, entered in the ledger only, on the grounds at 1.1.4. Its author check stands at 51.1.6.

NEXT: the next restructuring pass falls due at Paper 035 or 500 canonical concepts; questions stand open at Q170.
""")

put("edit_researchers33.txt", """
Alessandro Maria Masullo (independent mathematician, Rome; Stanford PhD 2019 under Brian Conrad) — The Music of the Primes, a 940-page draft claiming the Generalized Riemann Hypothesis in its Hecke form, the work of nearly twelve years, released by Ravi Vakil ahead of its polishing year (Chapter 51). The novelty of this filing is his: True +0; False +2 — the completeness claim for the draft as released (1.2.465) and the uniform boundedness assertion of its section 1.4.3 (1.2.468), both refuted on the house's own receipts and filed naive; Unknown +8 — the four concepts standing attributed (1.2.464, 1.2.466, 1.2.467, 1.2.469) and the four questions the filing opens (Q167, Q168, Q169, Q170). His score is first drawn at this filing, there being no earlier balance to draw. (Paper 033.)
""")

put("edit_drawing33.txt", """
The counts at the drawing of Paper 033 (2026-11-21): the phext stands at 1,221 scrolls and the living registry exact at 1,221 — True 500 (412 by definition, 88 by receipt), Unknown 712 (619 by the say-so of a source, 55 reasoned links, 36 open questions, 2 weighed estimates), False 2 (both by refutation, kind naive), Fiction 7. The additions of the drawing: six concepts, two foundations, and the nine scrolls of a chapter — seventeen first entries. Among them stand the registry's first False entries: two claims of this chapter — the completeness claim of the draft (1.2.465) and its section 1.4.3 boundedness assertion (1.2.468) — refuted on receipts the house itself produced (the census and the computation at 51.1.3). No held scroll was carried in a new form, and no held standing moved: the chapter's other concepts stand attributed; the trace formula among them (1.2.466) unverified rather than fallen. The chapter's own scrolls stand as their kinds stand: the record, the formal core, the release and the delta attributed; the check record and the author check by receipt — the checks as run; the synthesis a reasoned link; the open questions open; the standoff references stipulation. No restructuring pass fell in this taking-in (469 canonical concepts; the next falls at Paper 035 or 500). The model still holds no worked example of its own making.
""")

print("edit texts D done")
