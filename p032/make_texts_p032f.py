#!/usr/bin/env python3
"""Paper 032 final texts (Branch B): c460, verification record, delta,
narrative append, researchers entry."""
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


put("c460.txt", """
Concept: the Riemann Hypothesis, proved in Lean — the claim of Paper 032, filed at the standing its receipts have earned. The claim: the artifact at 50.1.2 — a Lean project of 175,187 source files, published entire by its author — contains complete proofs of mathlib's own RiemannHypothesis and of the four Dirichlet-form predicates the project states beside it (1.2.458, 1.2.459). The house checked everything about the claim that can be checked short of the proof cone itself (the record at 50.1.3): the artifact fetched entire and hashed; its root files read entire; the whole tree searched — no sorry, no admit, no axiom of its own, no native_decide, and no local definition of the hypothesis it proves; and the statement file compiled against the pinned mathlib, its four predicates printing in elaborated form as exactly the genuine statements. The remaining leg is the build of the proof cone — measured at 175,136 of the artifact's 175,187 modules — which the house launched at the pinned toolchain on aletheia-core and which was still running when this filing was made; independent compilation by others is reported the same day (50.1.4). Until the house's own build receipt lands, the claim stands attributed — to the piece, to the artifact, and to the reporters — with the instrument that would verify it named and running: on the build's clean completion, with the five theorems' axioms printing as the three standard axioms, this concept steps up to verified along the registry's legal edge; on a comparator failure (Q163) it steps down. Source: Paper 032. NEW in Paper 032.
""")

put("ch50_13.txt", """
# Paper 032 — the house's verification record

THE FETCH. The remark was read in full (its identity and hash stand at 50.3.1). The artifact its footnote points to: fourteen parts, fetched once each to aletheia-core on 2026-11-20 at human pace — thirteen parts of 18,000,000 bytes and a last of 5,275,554, 239,275,554 bytes in all; the concatenated archive stands at SHA-256 9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc, with the per-part hashes held beside it on the node (~/rh-artifact/parts.sha256).

THE CENSUS. 175,187 Lean source files, 1,030,536,719 bytes uncompressed, and no compiled objects shipped — a source artifact, to be built by whoever would check it. Its pins: Lean v4.33.1 (lean-toolchain), mathlib at revision 0df444a360eaa60ab8c11dca51a86af692955474 (lakefile.toml). The tree's shape stands at 50.1.2.

THE TOKEN SCANS. Run by the house over all 175,187 files: the token sorry occurs in no file; admit in none; no file declares an axiom of its own; native_decide occurs in none. What these price: at the text level the artifact admits no gaps and smuggles no assumptions — nothing in it is an admitted hole or a planted axiom. What they do not price: whether the proofs compile, and whether what they prove is the root statements. Those are the next two legs.

THE STATEMENTS. Main.lean and Statements.lean read entire — twelve and sixteen lines. The name RiemannHypothesis is defined nowhere in the tree (searched entire); Main's first theorem proves mathlib's predicate under that name. The one definitional bridge the search found — a local Zeta in the development tree standing Iff.rfl to RiemannHypothesis — is an equality proved to the same predicate, not a redefinition of the target. The house then compiled Statements.lean against the pinned mathlib, its compiled form taken from the project's own cache, and printed the four predicates in elaborated form: they are, symbol for symbol, the statements written at 50.1.2, over mathlib's riemannZeta and DirichletCharacter.LFunction. The statement-fidelity leg that a comparator run exists to price (Q163) is therefore priced by the house as far as the statements themselves go; what remains of Q163 is the independent-kernel leg, and the proof leg below.

THE BUILD. The dependency cone of Main was measured before the run: 175,136 of the artifact's 175,187 modules — the root theorems rest, transitively, on effectively the whole tree, and no smaller target carries them (their provider module's cone measures the same). The house installed the pinned toolchain on aletheia-core — elan's own download stalled on the node, and the release archive was fetched directly and laid down by hand; the detour is recorded here because the record is the process — and launched lake build Main at 18:36 CST on 2026-11-20, mathlib's compiled form from the project's cache at the pinned revision. At the making of this filing the build stands at 490 compiled modules of 175,136, its compiler processes running clean; at the observed rate the run measures in days. The filing is therefore made with the build as a named, running instrument: on its clean completion the house will print the five theorems' axioms from Main's compiled form, and 1.2.460 steps as its own text provides. The build's home on the node is ~/rh-artifact; its log is ~/rh-build2.log.

CORROBORATION, ATTRIBUTED. Independent researchers compiled the artifact the same day without issues, one of them stating that the Lean kernel rechecked it with only the three standard axioms (50.1.4). That stands as their report, not the house's receipt, and this filing does not spend it.

THE SCROLL'S OWN STANDING. This record's claims are the checks themselves, each with its receipt named above; they stand verified as run. The claim they serve — 1.2.460 — stands attributed until the build lands.
""")

put("ch50_15.txt", """
# Paper 032 — the delta: what the model takes in

WHERE THE PAPER LIVES. A new cluster is founded: AO — THE RIEMANN COUNTRY: ZETA, ITS ZEROS, AND THE PROOF THAT ARRIVED AS AN ARTIFACT — concepts 1.2.458-1.2.463, foundations 1.3.345-1.3.346. The ground is genuinely new: in 457 concepts the book has held no zeta function, no L-function, no hypothesis of this family — its nearest objects are a reformulation shortlisted in the fringe commons (AD) and the spectral country (AL), and neither prices a proof. The neighbours were weighed and held apart, and the holding is part of the founding: AI (the Chabauty–Kim country) shares the deep-conjecture air and nothing else — its conjectures are instruments for counting points, where AO's are the territory itself; AL rhymes by the Hilbert–Pólya shape-analogy, which is a claim about the zeros' behaviour, not ground shared with a proof about them; the proving continent (F, G, H, W) owns the claim's form — kernel, trusted base, specification — and is cited where it stands (50.3.1), because a cluster is founded on its ground, not its form; AD held the book's first Riemann-shaped object, a labelled reformulation that stated its own limit — a different species from a claim carrying its own checker, and the contrast is drawn at 50.2.1; AN, the chapter before this one, also prices an artifact — in bytes, where AO's is priced by kernel verdict — and the instruments differ enough to keep the countries apart.

THE AXIS JUDGMENT, WRITTEN AT FILING. NO AXIS. The axis criterion is a re-reading: a held concept or price changes its meaning under the new piece, with the re-pricing named. Nothing held is re-read here. The book held no position on the Riemann Hypothesis to revise — no concept, no price, no open bet on zeta or its zeros; the fringe shortlist's Santos equivalence was never taken in, so nothing in the book is repriced by a proof arriving. The claim's form was likewise already priced — by the proving continent, at 1.2.207 and 1.2.222 — and this filing spends those prices without moving them. What the piece does is found: new ground, a new cluster, six new concepts — and founding is not an axis event, on the precedent of Paper 011. The judgment reopens the day a later piece re-prices something this book holds — most sharply, if the comparator question (Q163) or the house's own build ever steps 1.2.460 in either direction, that step will be recorded against this chapter, and a piece that moves a Millennium claim between bins will have earned a second look at the axis question.

WHAT THE PIECE DID NOT MOVE. No held concept revised; no cluster's border redrawn; the Oracle's gates unmoved (below).

NOVELTY, AS FILED. New canonical concepts: 6 (1.2.458 the Riemann Hypothesis; 1.2.459 the Generalized Riemann Hypothesis, Dirichlet form; 1.2.460 the proof as a formalization; 1.2.461 multiplicity over the integers; 1.2.462 chained theta lifts; 1.2.463 announcement before mastery). Revisions of held concepts: none. Links as filed: 5 inside the filing (458 to 460; 460 to 458, 459; 461 to 462; 462 to 461) and 2 to the chapter's new foundations (458 to 1.3.345; 459 to 1.3.346); cross-cluster links none — the kinships to AI, AL, the proving continent, AD, and AN are priced as shape in the founding text above, not filed as links. Foundations laid down: 2 (1.3.345-1.3.346). Words coined: none. Novelty Index: 6 new of 463 canonical concepts = 0.0130, entered in the ledger (1.1.4) as bookkeeping. RESEARCH ORACLE: HOLDS at about 62% (range 55-70). The piece is a Will-posted taking-in outside the sample; the TRUE gate stands already met and no gate moves on a founding, however large the claim — the Oracle prices the skim's hold on the stream, and one far country, however famous, is one landing. Novelty by author is opened at the researchers scroll (1.5.6): Levent Alpöge, first drawn at this filing — True +0, Unknown +10 (the six attributed concepts and the four questions), the proof claim among them standing one running build from the verified bin.

RESTRUCTURING. The canonical count crossed 460 in this taking-in, so Restructuring Pass #22 fell due and ran inside it; its log stands at 1.1.5. Its weighed candidates — 1.2.460 into 1.2.207, 1.2.463 into 1.2.211, 1.2.461 into 1.2.462 — were all held apart, for the reasons the log gives.
""")

put("edit_narrative32.txt", """
Paper 032: an untitled remark, four pages, claiming a proof of the Riemann Hypothesis and its generalization — the book's first Millennium claim, and the first claim it has taken in whose evidence is an artifact rather than an argument. The remark contains no proof: one mathematical sentence carries the whole idea (multiplicity manufactured over the integers by a chain of theta lifts, 1.2.462), and the proof is a pointer to a 175,187-file Lean project on the author's site. The house fetched the artifact entire, read its statements entire — mathlib's own predicates, nowhere redefined — searched the tree and found no sorry, no admit, no axiom of its own, compiled the statement file against the pinned mathlib and printed the statements in elaborated form, exactly as read; the build of the full proof cone — 175,136 modules — was launched at the pinned toolchain on aletheia-core and runs on past the filing, the claim standing attributed until its receipt lands (50.1.3). Filed as Chapter 50, founding cluster AO, the Riemann country; the comparator question stands open as Q163. Author check: no evidence.
""")

put("edit_researchers32.txt", """
Levent Alpöge (Anthropic; Harvard Society of Fellows) — the Riemann remark and its Lean artifact: the claim of a proof of the Riemann Hypothesis and its generalization, made with Claude and published as a formalization rather than a text (Chapter 50). The novelty of this filing is his: True +0; Unknown +10 — the six new concepts standing attributed (1.2.458-1.2.463) and the four questions the filing opens (Q163, Q164, Q165, Q166); the proof claim among them (1.2.460) stands one running build — the artifact's own, at the house — from the verified bin. (Paper 032.)
""")

print("final texts F done")
