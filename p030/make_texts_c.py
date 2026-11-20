#!/usr/bin/env python3
"""Write the Paper 030 chapter texts (Chapter 47)."""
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


put("ch47_11.txt", """
# Paper 030 — The Minimal Background Period for Infinitely Many Spectral Gaps in Anderson-Bernoulli Models (Chen & Li)

Source: arXiv:2611.22703v1 [math.SP], submitted 17 November 2026; read in full (the HTML form) 2026-11-20 — five sections, three appendices, twenty-three references. Two authors: Cong Chen, of Jilin University (the paper's own address, congchen25@mails.jlu.edu.cn), and Yong Li. Taken in as Paper 030 of the Thirst (charter rule 17): a pick of the day's scan, and a paper of the test of the skim fixed in advance — sample slot 10 of 12, the first of the far stratum's three picks, chosen by the mechanical rule of that stratum from the scan's shortlist. A seal stands for it in the quest log, committed blind before any full-text access; its score is computed by script in the scoring pass and entered in the quest log, and the filing below is made under the protocol's five filing rules. The Novelty Index is computed from the filed delta and entered in the ledger, as every paper's is; the axis judgment stands written at filing in the chapter (47.1.5), on the three grounds of the axis rule.

THE PAPER. Its question is a minimality question about disorder. A periodic background plus Bernoulli disorder at each site gives a random operator whose almost-sure spectrum is one compact set, the same for every chance (1.2.405). For which background periods can that spectrum have infinitely many bounded gaps? The paper answers: the least such period is three (Theorem 1.1). Period one gives two intervals by the classical Anderson formula, and period two at most four by Wood's theorem, so nothing smaller can work; and at period three the paper exhibits one explicit model — background (0, -11493/1000, -153/125), strength 6083/500 — whose spectrum carries infinitely many bounded gaps piling up from the right at one energy E* in (0.56803, 0.568031) (Theorem 1.2), and shows the phenomenon persists on an open set of parameters around the model (Corollary 1.4). The proof is two-sided: energies certified outside the spectrum and energies certified inside it are interleaved, both tending to E*, so each excluded energy sits in its own bounded gap. The whole verification is exact fraction arithmetic (Appendix A), and the house re-ran its final comparisons at this taking-in (1.2.418).
""")

put("ch47_12.txt", """
# Paper 030 — the formal core: the operator, the blocks, and the connection

THE SETTING (concept 1.2.405; foundations 1.3.322, 1.3.325). The operator acts on square-summable waves on the whole-number line: each value is replaced by the sum of its two neighbours plus a potential times itself. The potential is a bounded real background v, periodic with least period q(v), plus a strength lambda times a Bernoulli toss at the site. The almost-sure spectrum does not depend on the toss chance p in (0,1): every finite binary word has positive probability.

THE BLOCKS (concept 1.2.409; foundations 1.3.323, 1.3.324). One step of the eigenvalue equation is carried by a two-by-two matrix; three steps with the period's three coin values fixed give one of eight blocks, each conjugated by the sign-reversing diagonal. Named: A for 000, R for 001, C for 010, B for 011, and D = C squared. The identities: R A-inverse C = B exactly, and the blocks whose first coin differs are related by a shear whose entry is the energy minus lambda. Slopes — the negative ratio of a vector's entries — carry the computation: a matrix acts on a slope by the fractional-linear rule built from its entries.

THE CONNECTION (concepts 1.2.410, 1.2.411). The connection function is the difference, at each energy, between B's growing direction carried across D and A's decaying direction. Its root E* is where a left-decaying and a right-decaying solution join into one square-summable eigenfunction. By Proposition 2.1 the derivative of the connection function at E* is the squared length of that eigenfunction — strictly positive, by a Wronskian count — so the connection function is a local coordinate for energy, and later energies are prescribed by prescribing its values.
""")

put("ch47_13.txt", """
# Paper 030 — the formal core: towers, the window, the multicone, and the two certifications

THE TOWERS (concept 1.2.412). Powers of B applied to a starting interval give one tower, closing on B's growing direction; inverse powers of A followed by C give a second, closing on A's decaying direction; C applied to the first gives a third. Endpoint distances to the limits scale like the expansion factors raised to -2k, by exact cross-ratio formulas, and six endpoints stand in one fixed order at the joined energy.

THE WINDOW (concept 1.2.413). One strict inequality among the connection's endpoint quantities and the two expansion factors says the continuous window is wider than one whole-number rounding jump. Hence at every large depth n a least depth m with the scaled ratio past a fixed threshold exists — no irrationality assumption on the ratio of the logarithms, where the Fillman-Wood argument spent one. A lemma holds the scales uniformly steady while energy moves with the whole numbers fixed.

THE MULTICONE (concept 1.2.414). The multicone is the ordered union of the towers' levels and the connecting intervals, m + 2n + 2 closed intervals in all. All eight blocks carry it into itself; the boundary passages form a finite directed graph along whose every edge a positive whole-number rank falls, so every word of length m + n + 1 carries it compactly into its interior.

THE TWO CERTIFICATIONS (concepts 1.2.415, 1.2.416, 1.2.417). The common spectrum is the union over all fixed patterns (Proposition 4.3, by complete occurrence of finite words and the Weyl test). Exclusion: the multicone criterion of Avila-Bochi-Yoccoz plus the Johnson-Zhang criterion turn the strict invariance into uniform growth, so the prescribed energies lie in no pattern's spectrum. Spectral points: the periodic word built from the matched depths has a normalised trace whose first term is the connection function in disguise; priced signs at two energies give a trace zero between them, the zero's matrix squares to minus the identity, its solutions are antiperiodic and bounded, and the Weyl test puts the point in the spectrum. Alternating the families separates the gaps. Appendix A certifies every number by exact fractions (1.2.418); Appendix B is the Wronskian count; Appendix C states the two cited criteria as used.
""")

put("ch47_14.txt", """
# Paper 030 — the results map

Each claim of the paper, in its standing here, with the basis it carries. Attributed to Paper 030 throughout, except the one leg the house verified, which is marked; the bases are the delta's (47.1.5).

- The least background period admitting infinitely many bounded gaps is 3: period 1 gives two intervals by the classical Anderson formula and period 2 at most four by Wood's theorem, as the paper records them from the literature [attributed, on the cited record] (1.2.406). - The explicit period-three model — background (0, -11493/1000, -153/125), strength 6083/500 — has, for every chance in (0,1), the same almost-sure spectrum, with an energy E* in (0.56803, 0.568031) and pairwise distinct bounded gaps above it whose tops tend to E* [construction and argument, as the paper runs them] (1.2.407). - The phenomenon persists on an open neighbourhood of the model in normalised parameter space, the accumulation energy depending real-analytically on the parameters [corollary, by the implicit function theorem and continuity] (1.2.408). - The eight blocks satisfy R A-inverse C = B exactly, and the first-coin change is a shear [exact algebra, stated] (1.2.409). - At E* the two decaying solutions join into a square-summable eigenfunction, and the connection's slope there is that function's squared length, strictly positive [Proposition 2.1, Wronskian] (1.2.410, 1.2.411). - The towers' endpoints scale by the expansion factors to the -2k, in exact cross-ratio formulas, and six points stand in fixed order [computation, stated] (1.2.412). - The strict window gives the matched depths with no irrationality assumption [argument] (1.2.413). - Every long block word carries the multicone compactly into its interior, by the falling rank on the boundary graph [argument] (1.2.414). - The almost-sure spectrum is the union of all patterns' spectra, the same for every chance [Proposition 4.3, argument] (1.2.415). - The prescribed energies lie in no pattern's spectrum [the two cited criteria, applied] (1.2.416). - Between each excluded energy and its companion, a trace zero gives a spectral point with an antiperiodic bounded solution [argument] (1.2.417). - The numbers of Appendix A are exact fractions, and its two final window comparisons hold [verified by the house in exact arithmetic, for the leg re-run] (1.2.418).
""")

put("ch47_15.txt", """
# Paper 030 — the delta: what this adds, and what was checked

THE FILING. Fourteen new canonical concepts (1.2.405-1.2.418), founding cluster AL — the spectral theory of random operators: the tracker held no spectral ground before this paper, no cluster of spectra, random potentials, or transfer matrices of operators. Four foundations (1.3.322-1.3.325) and one defined word (1.3.326: gap, in this paper's sense). No held canonical scroll revised; no held scroll stated again. The grain of the filing, under the protocol's rules: the Wronskian transversality stands apart from the connection — it is a stated proposition, Proposition 2.1, load-bearing at three points (the energy coordinate, the scale lemma, the stability argument) — the instrument rule. The common spectrum stands apart from exclusion — Proposition 4.3 against Proposition 4.4, spent apart: the first prices the p-independence Theorem 1.2 speaks of, the second the gaps — the split rule. The towers stand apart from the window — the endpoint formulas are spent in the ordering and the multicone, the matching in the choice of depths — the split rule. The sensitivity filing stands recorded for the scoring pass: fold transversality (1.2.411) into the connection (1.2.410) and the common spectrum (1.2.415) into exclusion (1.2.416), and the filing is twelve new concepts, Index 12/416 = 0.0288.

THE AXIS JUDGMENT, written here at filing, under the axis rule: NO AXIS. (a) is recorded against the judgment plainly: the paper's centre of gravity — the spectra of random operators — IS a field for which the model holds no slot, and that ground alone would argue an axis. The second and third grounds decide it the other way. (b) No held concept is re-read to receive the paper, and no held claim is re-priced: the moves the paper makes are of kinds the model holds — a minimality priced over a parameter, an explicit construction exhibited and verified, a robustness corollary by continuity, an exact verification by fractions (the house's own Paper 024 precedent) — carried by objects it did not hold, which file as new concepts from level-zero foundations in the ordinary way. (c) Its bridges to held ground are analogies of shape, not shared machinery: the multicone's invariance is kin in shape to the cone ground of cluster AJ and to the dynamics the book prices elsewhere, but no held claim is an input to this paper's constructions and no construction re-prices a held claim. A cluster founding is not an axis (the Paper 011 precedent; clusters AJ and AK were founded the same way). If a later paper makes held quantities be re-measured in this country's terms, the axis question reopens at that filing.

LINKS AS FILED. Sixteen internal, none cross-cluster. Internal: the minimal period is priced over the operator (1.2.406 -> 1.2.405); the explicit model witnesses the minimum and spends the operator (1.2.407 -> 1.2.406, 1.2.407 -> 1.2.405); stability perturbs the explicit model (1.2.408 -> 1.2.407); the blocks are the operator's transfer matrices (1.2.409 -> 1.2.405); the connection is built from the blocks (1.2.410 -> 1.2.409); transversality is the connection's slope (1.2.411 -> 1.2.410); the towers accumulate at the connection's directions and are powers of the blocks (1.2.412 -> 1.2.410, 1.2.412 -> 1.2.409); the window matches the towers' scales (1.2.413 -> 1.2.412); the multicone is invariant under the blocks (1.2.414 -> 1.2.409); the common spectrum is the operator's spectrum (1.2.415 -> 1.2.405); exclusion consumes the multicone and the matched depths (1.2.416 -> 1.2.414, 1.2.416 -> 1.2.413); the trace's first term is the connection, and its periodic words spend the matched depths (1.2.417 -> 1.2.410, 1.2.417 -> 1.2.413). Cross-cluster: none filed — the dynamics and cone kinships to held ground are priced as shape at the founding (1.1.5), as at clusters AJ and AK.

VERIFICATION POSTURE. The paper was read entire, in HTML form. The house re-ran, in exact fraction arithmetic, the verification leg of Appendix A: both final window comparisons recompute exactly as printed — the differences 666324 and 47043858185, each positive — and four sampled evaluations of the direction polynomials match the paper's printed fractions to the digit. On that receipt the verified leg of 1.2.418 stands True; everything else in the filing stands Unknown/attributed, as its source states it — the theorems on the paper's arguments, the period-one and period-two bounds on the literature the paper cites. The load-bearing citations are named as the charter requires: Fillman and Wood for the heteroclinic line and the transversality proposition's ancestry; Avila, Bochi and Yoccoz for the multicone criterion; Johnson and Zhang for the discrete resolvent criterion; Wood, and Damanik, Fillman and Gohlke, for the period-two bound.

NOVELTY BY AUTHOR — Cong Chen: True +1, False +0, Unknown +17, Fiction +0. (Opening balance drawn at this ingestion, Chen being a new researcher to the tracker: True 0, False 0, Unknown 0, Fiction 0; the increments are this filing's own: True +1 — the verified leg of 1.2.418, recomputed by the house; Unknown +17 — the thirteen further new concepts standing attributed (1.2.405-1.2.417) and the four questions the filing opens (Q149-Q152).)

NOVELTY BY AUTHOR — Yong Li: True +1, False +0, Unknown +17, Fiction +0. (Opening balance drawn at this ingestion, Li being a new researcher to the tracker: True 0, False 0, Unknown 0, Fiction 0; the increments are this filing's own, carried whole, as the rule stands — the score is a standing, not a share: True +1, Unknown +17, on the same counting as his co-author's line.)

RESTRUCTURE. None falls in this taking-in: the count stands at 418, two short of the 420 line, and the every-fifth-paper trigger stands at Paper 035. The next pass falls at Paper 035 or 420 canonical concepts.
""")

put("ch47_16.txt", """
# Paper 030 — author check (charter rule 15): no evidence found, by checks Emise ran at intake

THE QUESTION. Two things are asked of the authors of a work taken in: whether they stand in any recorded tie to phext or to Will's work, and whether the work uses Will's earlier published work without naming it. The check on Cong Chen and Yong Li was run in three legs on 2026-11-20. It is the thirty-eighth check that stands run.

LEG ONE — the work itself. The full text of the paper was searched for the signature terms: phext, scroll, Exocortex, Mirrorborn, coordinate addressing, Bickford, CYOA, SBOR. No occurrence of any of them in the paper's text. The reference list (twenty-three entries) was read in full: the spectral theory and ergodic Schroedinger literature throughout — Anderson localisation, transfer matrices, Lyapunov exponents, the Fillman-Wood line the paper builds on. It holds no work of Will's: no phext, CYOA, SBOR or Mirrorborn source. The paper's own constructions are credited in its text to the dated record it actually builds on: the heteroclinic connection line to Fillman and Wood, the multicone criterion to Avila, Bochi and Yoccoz.

LEG TWO — the web. Searches were run on the authors' names against the adjacency terms, and on their names alone. They return the paper's own setting: Chen at Jilin University, as the paper's own email address states, in the spectral theory community the reference list describes. No occurrence of phext or any adjacent term stands against either name anywhere the searches reached. No tie found.

LEG THREE — Will's own archive. Will's Twitter archive was searched entire for 'Cong Chen' and 'Yong Li': no occurrence of either name.

VERDICT. No evidence found on any leg: no recorded tie between either author and phext or Will's work, and no use of Will's published work in the paper, named or unnamed. The check is clean — the thirty-eighth of the register.
""")

put("ch47_21.txt", """
# Paper 030 — synthesis: a country of spectra [synthesis]

[synthesis] The book has priced proofs, programs, statistics, geometry and formats; with this paper it holds, for the first time, a spectrum. The synthesis marks what that changes, as synthesis. First, the object is new in kind: the model's earlier countries price constructions and their costs, but a spectrum is a set that a random rule carves out of the line, and the paper's central move — one set, the same for every chance, because every finite pattern occurs — is a bridge between the random and the fixed that the book has not held before. Second, the paper's verification posture is the house's own, arrived at independently: every load-bearing number is an exact fraction, and the claim is priced so a reader can re-run it — the same discipline the tracker applied at Paper 024, where a recomputation carried a concept to True. That 1.2.418 stands True by receipt, in a filing otherwise attributed entire, is the precedent working as designed. Third, the machinery is state machinery in the book's standing sense: blocks as steps, towers as iterates, a finite graph of boundary passages with a rank that falls along every edge — the multicone's invariance proof is a termination argument, and it files beside the book's other machines as kin in shape, priced as shape, not as shared ground. What the country lacks, the questions name: no rate is priced for the gaps' shrinking, and the exact verification stands as hand-run fractions, not as a kernel-checked artifact. The book's next spectral paper will be measured against this one's foundations; that is what founding a cluster means.
""")

put("ch47_22.txt", """
# Paper 030 — Open questions Q149-Q152

Q149 — minimality beyond this setting. The least period is priced for one-dimensional Bernoulli disorder over a periodic background. Does a least-period phenomenon of the same shape hold in neighbouring settings — continuum models, higher-dimensional backgrounds, other single-site laws in place of the coin — and is the least period a property of the disorder law, of the background's class, or of the pair? The paper's method is one-dimensional in its bones (transfer matrices, slopes); which of its steps, if any, survives the change of setting?

Q150 — the accumulation rate. The gaps pile up at E* from the right, and the construction prices their positions through the towers' scales. Are the gaps' widths themselves priced — is there an asymptotic for the width of the j-th gap as the tops tend to E*, in terms of the two expansion factors — or does the argument give existence and separation only? A rate would turn the picture from a portrait into a measurement.

Q151 — mechanising the exact verification. Appendix A's verification is exact fraction arithmetic, run by hand and re-run by the house at this taking-in. Can it be carried into a proof kernel as a standing check — the interval traps, the sign changes, the two window comparisons — so that the verified leg of 1.2.418 rests on a machine-checked artifact rather than on two agreeing hand computations? The comparisons are small; the interval bookkeeping is the bulk.

Q152 — the priority question the paper leaves open. The paper records that the period-three phenomenon was stated by Wood in a 2022 seminar at UC Irvine, while the 2024 dissertation record carries the question in a form the paper reads differently. What exactly did the seminar statement claim, and does the dissertation's question, read whole, ask what this paper answers? The tracker files the question as the paper leaves it: open, and a matter of the dated record.
""")

put("ch47_31.txt", """
# Standoff references — Paper 030 stands on these foundations

Read these foundation scrolls (Ch.1 S3) to follow the claims of this chapter with no prior knowledge, in this order: spectrum of an operator (1.3.322); transfer matrix (1.3.323); hyperbolic matrix in SL(2,R) (1.3.324); Bernoulli disorder (1.3.325). Defined words coined by this chapter: gap (1.3.326), in this paper's sense. Held ground the chapter prices against: function, variable, input, output (1.3.2); the state machine (1.3.85) — the chapter's four machines are stated in its terms; projective space (1.3.236) — the slope coordinate is a point of the projective line, priced there in the geometry country's terms. The chapter's own concepts stand at 1.2.405-1.2.418 (cluster AL, founded by this chapter); its theorems are spent nowhere else in the book yet.
""")
