#!/usr/bin/env python3
"""Paper 032 chapter texts, part C (synthesis)."""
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


put("ch50_21.txt", """
# Paper 032 — synthesis: the claim that prices itself [synthesis]

WHAT THE BOOK LEARNS FROM THE SHAPE. [synthesis] The proving continent of this book — clusters F, G, H, W — was built on artifacts whose statements a reader could audit by eye: a borrow checker's ledger, a handshake's secrecy, a specification short enough to be the trusted thing (1.2.207). Paper 032 inverts the scale. The statement here is one of the most audited sentences in mathematics, and the proof is 175,187 files that no reader will ever audit by eye. Trust does not vanish; it moves — off the text, onto two named instruments: the kernel that checks the artifact, and the comparator discipline that checks the statement against the claim (Q163). The book has held both instruments as concepts for some time. This filing is the first time the territory they guard is a Millennium problem, and the first time the house has set the kernel instrument running itself on a claim of this size rather than only reading about someone else's run (50.1.3).

THE FRINGE CONTRAST. [synthesis] The fringe stream (Study S013) was designed for claims that arrive as texts: a deposit states its result, wears a label for how much of it is human, and is priced line by line — the stream's first Riemann-shaped object, Santos's equivalence, stated its own limit in its abstract and was shortlisted, never taken in. Paper 032 is the opposite species on every axis the stream measures: a credentialed author, an announcement that contains no argument at all, and an artifact that prices itself when run. The labels the stream keeps (Q114) say how a text was made; they say nothing about whether a claim carries its own checker. After this filing the book holds both species, and the difference between them — priced text versus self-checking artifact — is the difference the next fringe pass will have to price explicitly.

MACHINE M3 — the claim-checking machine [synthesis]. States: ANNOUNCED (a claim, and a pointer to its evidence); ARTIFACT (the checkable object published entire); KERNEL CHECK (the object compiled by parties other than its author; its axioms printed); COMPARATOR (the statement audited symbol by symbol against the claim as the field holds it, and the code compiled under independent kernels); EXPOSITION (a human text that masters the argument and imparts it). Moves, as this piece ran them: ANNOUNCED and ARTIFACT landed together, in one note; KERNEL CHECK ran within the day for the strangers who compiled it (50.1.4), and the house's own run of the full cone was launched the same day and still building at filing (50.1.3); COMPARATOR was named, scheduled, and still awaited at filing; EXPOSITION is deferred by the author's own plan to the end of the line. The illegal combinations the machine cannot rule out from inside itself: KERNEL CHECK green while COMPARATOR fails — every state before the audit reports success on a proved statement that is not the intended one; and EXPOSITION never firing at all — no state in the machine forces the last move, and a proof can stand checked and compared with no human mastery anywhere in it, which the piece's author names of his own case before anyone else can (1.2.463). Home: here.

WHAT WOULD STEP THIS FILING DOWN. [synthesis] The registry's transitions are receipt-driven, and this chapter is written to be stepped on if the receipts turn: a comparator audit that finds the statement redefined, or an independent kernel that refuses the code, lands as a refutation receipt against 1.2.460, and the claim steps down along the legal edge with its history kept. Until such a receipt exists, the filing stands as 50.1.3 scopes it — the statements verified as the genuine statements, the proofs' kernel verdict still running, and the identification of those statements with the hypothesis of 1859 carried as the open question it still is. The step runs both ways: the build's clean completion, with the five theorems printing only the three standard axioms, is a verification receipt, and on it 1.2.460 steps up to verified along the same legal edge.
""")

print("synthesis done")
