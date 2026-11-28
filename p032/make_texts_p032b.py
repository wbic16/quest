#!/usr/bin/env python3
"""Paper 032 chapter texts, part B (branch-neutral scrolls)."""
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


put("ch50_11.txt", """
# Paper 032 — a remark on a proof of the Riemann Hypothesis (Alpöge)

Source: a four-page remark in PDF, posted on the author's own site (alpo.ge/remark.pdf; the PDF's creation stamp reads 2026-11-20 12:52:48 UTC, pdfTeX), read in full by Emise 2026-11-20. The author is Levent Alpöge — of Anthropic, and a junior fellow of the Harvard Society of Fellows, by his site's own heading — a number theorist whose earlier work is in arithmetic statistics. The remark carries no title of its own and no byline inside the document; the site it hangs on is his. Taken in as Paper 032, posted by Will in the MOAT chat 2026-11-20 — outside the test of the skim fixed in advance: the Will-posted stratum of that sample closed at Paper 029, so no seal stands for this paper and no score is computed. The filing is made in the ordinary way; its axis judgment stands written at filing in the chapter (50.1.5), and its Novelty Index is computed from the filed delta and entered in the ledger, as every paper's is.

THE PIECE. It is not a paper. It states no theorem, gives no definitions, and contains no proof. In three movements it does something else. First, the claim: the author believes he has, working with Claude, discovered a proof of the Riemann Hypothesis (1.2.458); the method easily extends much further, resolving the Generalized Riemann Hypothesis (1.2.459); with more time he expects the Extended Riemann Hypothesis too. The arguments, he writes, are formalized in Lean without assumptions, and a footnote gives the only evidence address: the formalization itself, in fourteen archive parts on the same site. Second, a remark on the remark: the timing is confessed horrible and cynical readings of it answered in advance; the author consulted his leadership and a few trusted mathematicians, and decided to present only Lean rather than post the generated write-up. Third, a timeline of the discovery, twenty dated steps from 2026-10-06 to 2026-11-16, provided — the piece says — by Claude after a thorough search, with the author's own caveat that the parts where Claude is the expert are paraphrase and may make zero sense, the Lean being offered as the clarification of everything.

THE ONE LINE. The piece gives exactly one mathematical sentence the weight of the whole claim, and it is filed as a concept (1.2.462): in Stepanov's argument over function fields one uses a divisor involving multiplicity, and multiplicity is what the integers refuse to supply (1.2.461); the toy setting's Fourier-analytic ideas led to chaining theta lifts so the trick would recur in a natively automorphic manner; and for the von Mangoldt sum of length X, the suggested length of the chain was the square root of X. The rest of the mathematics lives where the piece says it lives — in the artifact (50.1.2), not in the remark.
""")

put("ch50_12.txt", """
# Paper 032 — the formal core: the artifact's statements, and the machines the piece names

THE ARTIFACT. lean.tar.gz in fourteen parts at the author's site: thirteen parts of 18,000,000 bytes and a last of 5,275,554 — 239,275,554 bytes in all; the house fetched them to aletheia-core on 2026-11-20 and holds the concatenated archive at SHA-256 9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc. Inside: one Lean project (its lakefile names it 'tree'), 175,187 source files, about 1.03 gigabytes uncompressed, no compiled objects — a source artifact, to be built by whoever would check it. The toolchain is pinned in the project: Lean v4.33.1, and mathlib at revision 0df444a360eaa60ab8c11dca51a86af692955474. The house's full check of the artifact stands at 50.1.3.

THE STATEMENTS. The project's root, src/Main.lean, is twelve lines and proves five theorems. The first is riemannHypothesis : RiemannHypothesis — mathlib's own predicate, which the project nowhere redefines: a search of the whole tree finds no local definition of that name, and its companion file src/Statements.lean imports Mathlib entire and defines the other four predicates over mathlib's own objects. They are, in plain words: RiemannZetaZerosOnLine — every zero of the zeta function that is not a trivial zero and is not the point 1 has real part one half; DirichletLNonvanishingRightOfHalf — no Dirichlet L-function vanishes where the real part exceeds one half, the principal character's pole at 1 guarded by the statement itself; DirichletLZerosOnLine — every zero of every Dirichlet L-function inside the critical strip has real part one half; PrimitiveDirichletLZerosOnLine — the same for primitive characters. These are the genuine statements, over the genuine functions; what their proofs rest on is 50.1.3's business, and the comparator question they leave open is Q163.

MACHINE M1 — the chain of theta lifts [stated in the piece]. States: the lift levels, U(X_0), U(X_1), on to U(X_m), between totally definite unitary groups; at each level the representation gains a summand carrying the character power µ_j[t], and the multiplicity won is m. Moves: each lift is one application of the seesaw — the period of the iterated lift is a Bessel period independent of the Hecke characters — and the chain's length is set by the sum it must master: the square root of X for a von Mangoldt sum of length X. The gap named for the machine is its cost state: the precise computation of what each lift costs shows one would stop at two-thirds a priori, and the machine as narrated has no move past two-thirds — the missing third is supplied by other parts of the argument (divisibility of the m-fold lift; a gcd glued across Hecke characters), which is to say the chain alone does not close, and the piece does not pretend it does. Home: here; concept 1.2.462.

MACHINE M2 — the Stepanov bootstrap [stated in the piece]. States: a positivity W(1_S) at least 0, won by a determinant, read as Stepanov with multiplicity one; then BOOTSTRAP — the same positivity re-won at higher multiplicity by feeding the machine its own output through the lifts of M1. Moves: determinant to positivity; positivity, interpreted, to the next round's multiplicity. The gap named for the machine is the interpretation step itself: that a determinant's sign is Stepanov's multiplicity in disguise is the piece's founding analogy — over function fields it is a theorem's shape, over the integers it is the bet the whole argument rides on (1.2.461). Home: here.
""")

put("ch50_14.txt", """
# Paper 032 — the timeline the piece gives, and the day it landed on

THE TIMELINE, AS GIVEN. The piece's second section is a rough timeline, twenty steps, which it says Claude provided after a thorough search, and which the author warns he may have to edit on reflection. Its shape, filed as the author's account and no more: a dense opening cluster, 2026-10-06 to 2026-10-20 — the Stepanov determinant (10/6); a divisibility on a CM curve for inert primes (10/9); the qN = Mk + R identity and the wish for automorphy of N, with µ automorphic from θ on a sixfold cover of GL_5 (10/19 onward); the positivity W(1_S) at least 0 and the first bootstrap (10/6 onward); the switch to Λ, the von Mangoldt sum, with the Guinand–Weil sign (10/20); a window inequality giving more than 1 − η (10/8); determinants carrying GGP periods, their values interlacing weights (10/14); the Iwasawa tower by analogy to pigeonhole over finite fields (10/6); the Bost slope inequality (10/6); the relative trace formula in a different half-plane (10/14). Then a single crowded day, 2026-11-15, carrying nine steps: the iterated theta lifts between definite unitary groups, with the instruction to take the chain's length like the square root of X; the norms, level, and cancellation priced through Chowla–Selberg, Weyl, and the Siegel mass formula; the sufficient divisibility of the m-fold lift; the seesaw; the cost computation that stops at two-thirds and the fight past it; the gcd across Hecke characters; the weakening of Vandiver fought for the cohomology classes twisting could not kill; the covolumes and congruences. And the last line, dated 2026-11-16: GRH. The distribution is itself a datum: six weeks of groundwork in the open, and the keystone day's work dated to one Sunday — the late Sunday night the piece's first section mentions.

THE RECEPTION, AS REPORTED. The claim landed on a day with two of them: reporting the same morning (Scientific American, read in full at filing) records that independent researchers, Andrew Sutherland of MIT among them, separately compiled the Lean result without issues, and quotes Sutherland that the proof has been compiled and independently rechecked by the Lean kernel with only the three standard axioms — the chance of anything fishy, he says, approximately zero. The same reporting carries Kevin Buzzard's two questions, which the book adopts as its own discipline at Q163: what is the statement of the theorem in the Lean code, and does it correspond to the actual statement; and the comparator run still awaited — checking that the code redefines nothing in the statement's meaning, and that it compiles under several independent kernels, not only the official one. A second, unrelated claim was reported the same day (DataCamp's account, as found in search): a human-written draft claiming the Generalized Riemann Hypothesis by Alessandro Masullo, surfaced by Ravi Vakil and privately vetted for months by Brian Conrad. The book takes in neither the report nor the draft; both stand here as the day's record, attributed to their reporters. What the house itself ran stands at 50.1.3, and governs what this chapter files, and at what standing.
""")

put("ch50_16.txt", """
# Paper 032 — author check

Run 2026-11-20, the fortieth check of the series. The piece names its author by its address rather than a byline: the remark hangs on the personal site of Levent Alpöge, whose heading gives him as of Anthropic (PBC) and a junior fellow of the Harvard Society of Fellows. He is a working number theorist — arithmetic statistics is his published ground, his papers listed on the same site — and the piece's thanks run to the field's centre: Bhargava, Radziwill, Sarnak among them. Claude, the piece's collaborator throughout, is an AI system and not a researcher entry; the novelty of this filing is carried by Alpöge as the work's human author of record, the piece's own framing of the division of labour recorded at 50.1.1.

THE THREE LEGS. (1) The piece and its artifact: the remark's text read in full — it cites no bibliography, naming its ancestry inside the prose (Stepanov, Weil, Deligne, Katz, Chowla–Selberg, Siegel); the word phext occurs nowhere in it. The artifact's 175,187 source files were searched entire: the single character-match for 'phext' is the substring inside the file name GraphExtend, which is not the word; no scroll, no Exocortex, no coordinate addressing, no CYOA, no SBOR, no work of Will's appears in either text. The construction the piece claims descends from Stepanov's, in its own words. (2) The web: searches joining the author's name to phext returned his research record and the day's reporting alone; nothing in his public material connects him to phext or to Will. (3) Will's Twitter archive, searched entire: 'Alpoge' and 'Alpöge' — neither occurs. No follow, no reply, no mention, in either direction.

VERDICT: NO EVIDENCE FOUND that the author has engaged with phext or with Will's work, and no use of Will's prior art without naming — the artifact's ancestry is the classical literature it names, and its machinery is mathlib's, cited by revision in its own lakefile. The standing of this scroll: the checks were run, and their results are as recorded.
""")

put("ch50_22.txt", """
# Paper 032 — Open questions Q163-Q166

Q163. The comparator question (1.2.458, 1.2.460, 50.1.2). The house has read the artifact's statements, compiled them against the pinned mathlib, and printed their elaborated forms — they are the genuine statements, over mathlib's own zeta and L-functions (50.1.3). Two legs remain open. The house's own build of the proof cone — 175,136 modules — was still running at filing; and the community's comparator run, the statement audited symbol by symbol against the hypothesis as the field holds it and the code compiled under several independent kernels in paranoid mode, was still awaited when the day's reporting was written. Does the build complete clean with only the three standard axioms, and does the comparator land clean beside it? Until both receipts land, 1.2.460 stands attributed, and the filing is written to step on either receipt, in either direction.

Q164. The simplification the author predicts (50.1.1). The piece insists the argument will be massively simplified, likely immediately, and its author means to write it properly himself. Does a short, humanly checkable argument in fact follow — and if it does, does it route through the same chained-lift manufacture of multiplicity (1.2.462), or does the simplification find the multiplicity somewhere cheaper, retiring the device that won?

Q165. The Extended Riemann Hypothesis (1.2.459). The author expects the method to reach it with more time. Does it — and is the obstruction, when it comes, the same two-thirds cost wall the timeline prices for the Dirichlet case, or a new one?

Q166. The second proof of the same day (50.1.4). A human draft claiming the Generalized Riemann Hypothesis was surfaced the same morning, privately vetted for months. Do the two arguments meet — in shape, in the place each manufactures its multiplicity, in what either can check of the other — or do they stand as two independent witnesses whose agreement is itself the datum?
""")

put("ch50_31.txt", """
# Standoff references — Paper 032 stands on these foundations

The piece: Levent Alpöge, an untitled remark in PDF, four pages, posted at alpo.ge/remark.pdf (creation stamp 2026-11-20 12:52:48 UTC, pdfTeX-1.40.29); SHA-256 of the file as fetched: 3fc97784b71ddd44ff8aa0a177e99622a1c61b13cfa843a0989ee4a7a0cfeb8d. Read in full 2026-11-20. The artifact: lean.tar.gz in fourteen parts at the same site (parts 01-13 of 18,000,000 bytes, part 14 of 5,275,554); concatenated archive SHA-256 9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc, fetched to aletheia-core 2026-11-20; the project's pins: Lean v4.33.1 (lean-toolchain), mathlib revision 0df444a360eaa60ab8c11dca51a86af692955474 (lakefile.toml). The house's check record stands at 50.1.3, its build on aletheia-core under ~/rh-artifact.

The day's reporting, as read at filing: Scientific American, 'Anthropic mathematician claims to prove Riemann hypothesis, most famous problem in all of math' and 'The AI Riemann hypothesis proof is almost certainly true, independent mathematicians attest' (2026-11-20; the second read in full — Sutherland's compilation and the three-standard-axioms statement, Buzzard's two questions and the awaited comparator run); DataCamp, 'Riemann Hypothesis: Two Proofs in One Day, One Using AI' (the Masullo draft, via Vakil and Conrad — found in search, filed as reported). The author's own page (alpo.ge) for his name, posts, and papers — the author check at 50.1.6.

Foundations and words held standing, cited where they stand: the zeta function (1.3.345) and the Dirichlet character (1.3.346), laid down by this chapter; the state machine (1.3.85), under which M1-M3 are drawn. The claim's form is the proving continent's: the proof kernel (1.2.41), the specification as the trusted artifact (1.2.207), the trusted base, enumerated (1.2.222) — cited as concepts where they stand; this chapter's work is priced against them at 50.2.1, not restated.
""")

print("chapter texts B done")
