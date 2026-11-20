#!/usr/bin/env python3
"""Write the Paper 030 concept texts (1.2.412-1.2.418), the four
foundations (1.3.322-1.3.325) and the defined word (1.3.326)."""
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


put("c412.txt", """
Concept: the interval towers — three families of shrinking intervals of slopes, built by iterating the blocks of 1.2.409, whose endpoints price the construction. One tower applies the block B again and again to a fixed starting interval; its levels close in on B's growing direction, the direction of the connection (1.2.410). A second applies the inverse of A again and again, then the block C; its levels close in on A's decaying direction. A third is C applied to the first tower. The spacing is exact, not estimated: the distance from the k-th level's endpoints to the limit direction shrinks like a fixed ratio raised to the power -2k, by cross-ratio formulas the paper writes down — the ratios are the expansion factors of the two blocks at their fixed directions. Six named points, drawn from the towers' ends and the connection's directions, stand in one fixed order at the joined energy, and that ordering is the scaffold the window of 1.2.413 and the multicone of 1.2.414 are built on. Source: Paper 030.
NEW in Paper 030.
""")

put("c413.txt", """
Concept: the strict window and integer scale matching — the paper's device for choosing, at each depth n of the second tower, a depth m of the first, so the two scales meet. The window is one strict inequality among the connection's four endpoint quantities and the two expansion factors: in words, the continuous window is wider than one jump of whole-number rounding. Because the window is strict and wide, the least whole number m whose scaled ratio clears a fixed threshold exists at every large depth n — with no assumption that the ratio of the logarithms of the two expansion factors is irrational. That assumption is exactly what the earlier Fillman-Wood argument spent, in two of its lemmas; the strict window buys the matching without it. A companion lemma keeps the scales under uniform control while the energy moves and the whole numbers stand fixed, which is what lets the construction prescribe energies by the connection function of 1.2.411. Source: Paper 030.
NEW in Paper 030.
""")

put("c414.txt", """
Concept: the multicone and eventual strict invariance — the paper's exclusion engine, in the sense of Avila, Bochi and Yoccoz. A multicone here is a union of many closed intervals of slopes at once: the two towers' levels, two limit intervals, and the connecting pieces, m + 2n + 2 intervals in all, laid out in one fixed order. Each of the eight blocks of 1.2.409 carries the whole multicone into itself, by four rules; the passages of boundary pieces under the blocks form a finite directed graph, and along every edge of that graph a positive whole-number rank strictly falls. A rank that falls along every passage cannot fall forever, so after a fixed number of steps — the sum of the two depths plus one — every word in the blocks carries the multicone compactly into its own interior. That eventual strict invariance is the hypothesis the multicone criterion consumes (1.2.416). Source: Paper 030.
NEW in Paper 030.
""")

put("c415.txt", """
Concept: the common spectrum — the paper's Proposition 4.3: the almost-sure spectrum of the operator (1.2.405) is the union of the spectra of all its fixed toss patterns, and is therefore the same set for every chance p. One direction is the definition of almost-sure: nearly every pattern's spectrum is the common one. The other direction is occurrence: by the second Borel-Cantelli fact, nearly every infinite pattern contains every finite word, at positions aligned to the background's period, arbitrarily far out in both directions. A spectral point of any one fixed pattern is then witnessed inside nearly every pattern, by cutting the witness down to a finite word and finding that word far out, where the boundary cannot reach — the Weyl test for spectrum, moved by translation. So no pattern, however unlucky, carries spectrum the common set lacks, and the set the theorems speak of is one set, not a family indexed by chance. Source: Paper 030.
NEW in Paper 030.
""")

put("c416.txt", """
Concept: spectral exclusion by uniform hyperbolicity — how the paper proves its chosen energies lie in no spectrum at all. Two cited criteria are chained. The multicone criterion of Avila, Bochi and Yoccoz: a word of blocks that carries a multicone compactly into its own interior expands every vector it moves, uniformly. Johnson's theorem, in Zhang's discrete form: an energy is outside the spectrum of a fixed pattern exactly when its transfer matrices grow uniformly in this sense. The construction of 1.2.414 gives the strict invariance for every long word at once, so at each chosen energy the growth is uniform over all patterns simultaneously — the energy is in the resolvent set of every fixed pattern, hence outside the common spectrum (1.2.415). These excluded energies are the points the gaps of Theorem 1.2 are hung on: each one is certified absent from the spectrum, at every realisation, not merely almost surely. Source: Paper 030.
NEW in Paper 030.
""")

put("c417.txt", """
Concept: trace zeros of periodic words — how the paper proves its second family of points lies inside the spectrum. At each depth the matched whole numbers of 1.2.413 give one periodic word: a power of A, then the doubled block D, then a power of B. Its normalised trace is written as a sum of three terms, and the first of them is, up to a fixed nonzero factor, the negative of the connection function of 1.2.410 — so it vanishes exactly where the connection joins. The other two terms are priced by the tower orderings: at the excluded energy of the same depth the trace is positive, and at a second, companion energy it is negative, so between them the trace is zero at some point. A two-by-two matrix of determinant one and trace zero squares to minus the identity; its solutions are antiperiodic — they flip sign over one period of the word — hence bounded, and bounded solutions pass the Weyl test: the zero of the trace is a point of the spectrum. Alternating the two families then cuts the line into distinct bounded gaps accumulating at the joined energy. Source: Paper 030.
NEW in Paper 030.
""")

put("c418.txt", """
Concept: exact rational verification — the paper's Appendix A: every number the construction rests on is certified by arithmetic with fractions, never by floating point. Each terminating decimal of the model is read as the exact fraction it names. On the small interval holding the joined energy, the entries of the two blocks are trapped between their values at the interval's ends, tabulated once. The fixed directions of the blocks are trapped by sign changes of three explicit squared polynomials: each direction lies in a named short interval, and the expansion factors are bounded outright. The connection function's sign change across the interval is certified through one explicit polynomial, and the strict window of 1.2.413 is reduced to two comparisons of whole numbers, both printed: one difference is 666324, the other 47043858185, each positive as required. The house re-ran the verification's final comparisons and sampled evaluations in exact fraction arithmetic at this taking-in, and they matched the paper to the digit; this concept's verified leg stands True by that receipt, on the precedent of Paper 024. Source: Paper 030.
NEW in Paper 030.
""")

put("f322.txt", """
Foundation: spectrum of an operator An operator is a rule that turns each member of a space of waves into another member of the same space. Some numbers have this property: a wave that the rule simply stretches by that number — the number is an eigenvalue and the wave its eigenfunction. The spectrum of the operator is the set of all numbers that are eigenvalues, together with every number that almost is one: numbers at which waves exist that the rule stretches by nearly that number, with the error as small as one pleases relative to the wave's size. The spectrum is where the operator acts in a lasting way; its complement, the resolvent set, is where the operator can be undone stably. A gap is an open stretch of the complement lying between two parts of the spectrum (1.3.326). Builds on: function, variable, input, output (1.3.2). Source: Paper 030.
""")

put("f323.txt", """
Foundation: transfer matrix Many rules that act site by site along a line can be followed one step at a time. When the rule at each site ties a value to its two neighbours, the pair of neighbouring values at one site determines the pair at the next, by a two-by-two array of numbers — a matrix — that depends on the site and on the energy being tested. That array is the step's transfer matrix. A long stretch of the line is then one product of many small matrices, and questions about waves on the whole line — whether they grow, decay, or stay bounded — become questions about how that product stretches directions. A direction is written as a slope, the ratio of the pair's entries, and each matrix acts on slopes by a fractional-linear rule. Builds on: spectrum of an operator (1.3.322). Source: Paper 030.
""")

put("f324.txt", """
Foundation: hyperbolic matrix in SL(2,R) SL(2,R) is the family of two-by-two arrays of real numbers whose determinant — the signed area factor by which the array scales shapes — is exactly one. Such an array is hyperbolic when it stretches one direction and shrinks another by the same factor, larger than one: it has two fixed slopes, one attracting under repeated application and one repelling, and the stretching factor is read off its trace, the sum of its diagonal entries — a trace beyond two in size is exactly the hyperbolic case. Powers of a hyperbolic matrix drive every slope but the repelling one toward the attracting one, at a rate set by the factor. Builds on: transfer matrix (1.3.323). Source: Paper 030.
""")

put("f325.txt", """
Foundation: Bernoulli disorder A Bernoulli trial is a single coin toss: one of two values, taken with a fixed chance. Bernoulli disorder is a whole line of such tosses, one at each site of a line, all with the same chance and all independent — no toss learns anything from any other. A potential built this way is as rough as a potential can be: it has no pattern, yet its statistics are the same at every site. Two facts carry weight in Paper 030: every finite pattern of tosses has positive chance, however long the pattern; and in an endless line of tosses, every finite pattern occurs, again and again, arbitrarily far out. Builds on: (everyday language only). Source: Paper 030.
""")

put("w326.txt", """
Defined word: gap (spectral gap) In the sense of Paper 030: a bounded open interval of energies that meets the spectrum of an operator nowhere, while both its ends are approached by the spectrum — a hole in the spectrum with spectrum on both sides, not the open stretch beyond the spectrum's edge. A gap is bounded when its length is finite, as every gap in this book is: the spectrum here is a compact set, so any hole inside its span is bounded automatically. Not the everyday sense of any absence or shortfall: a spectral gap is a priced absence, certified by showing its energies are in the resolvent set of every realisation at once (1.2.416). Coined here as a defined word of the book: the word is the paper's, the register entry is the tracker's, fixing which absences the theorems of 1.2.406 and 1.2.407 count. Source: Paper 030.
""")
