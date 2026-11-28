#!/usr/bin/env python3
"""Write the Paper 029 chapter texts and Phase A edit files, wrapped
at the house measure. Paragraphs starting with four spaces are kept
verbatim (grammar fragments, the serialiser)."""
import pathlib, textwrap

T = pathlib.Path.home() / "workspace/thirst-quest/p029/texts"


def wrap(body):
    out = []
    for para in body.strip().split("\n\n"):
        if para.startswith("    "):
            out.append(para)
        else:
            out.append(textwrap.fill(" ".join(para.split("\n")), width=45,
                                     break_long_words=False,
                                     break_on_hyphens=False))
    return "\n\n" + "\n\n".join(out) + "\n"


def put(name, body):
    (T / name).write_text(wrap(body), encoding="utf-8")
    print("wrote", name)


put("ch46_11.txt", """
# Paper 029 — Data Just Wants to Be Format-Neutral (Pemberton)

Source: Steven Pemberton, "Data Just Wants to Be Format-Neutral", Proc. XML Prague 2016, Prague, Czech Republic, pp. 109-120, ISBN 978-80-906259-0-7; the full text as posted by the author at homepages.cwi.nl/~steven/Talks/2016/02-12-prague/data.html, read entire from that page 2026-11-19 (a proceedings PDF stands at archive.xmlprague.cz; the posted HTML is the primary source). One author: Steven Pemberton, of CWI, Amsterdam — the Dutch national research centre for mathematics and informatics. Taken in as Paper 029: a paper Will posted in the MOAT chat, outside the test of the skim fixed in advance — the sample stands at nine of its twelve slots, the stratum of Will's posts completed at Paper 027 and the scan's picks at Paper 028, so no seal stands for this paper and no score is entered; the filing is an ordinary taking-in under the charter. The Novelty Index is computed from the filed delta and entered in the ledger, as every paper's is; the axis judgment stands written at filing in the chapter (46.1.5), on the three grounds of the axis rule. Not an arXiv paper and not mathematics proper: a paper of formats and parsing, filed in its own terms, neither apologised for nor forced into a mathematical mould.

THE PAPER. Its claim is that a format is its grammar. Invisible XML (ixml), the author's technique first presented at Balisage in 2013, treats any parsable format as if it were XML: parse the document with a grammar of the format — a 1-level van Wijngaarden grammar, the author's own notation of 1982 — and serialise the parse tree as XML, keeping only the nodes the grammar marks. The parse can be undone, so data round-trips between its own clothing and the XML pipeline. From that one construction the paper draws its consequences in order: round-tripping is semantically identical but not character-identical where elided material went unrecorded; Earley parsing is a serialised parallel processor of forked, position-queued, parent-sharing processes; any representation with the same parse tree is equivalent, so the external form is relatively unimportant; a grammar normalised by deleting implicit terminals, expanding refinements and deleting unused rules is a data schema — unions, structs and lists; a subset of normalised grammars with the same root is one-way compatibility; and conversion between compatible formats is parsing with one grammar and serialising with another. The references are five: the author's own ixml paper of 2013 and two-level-grammar paper of 1982, BNF, the Earley algorithm, and Aho and Ullman's parsing text of 1972. The paper's claims rest on its worked constructions, and the delta (46.1.5) prices each at the basis it actually carries.
""")

put("ch46_12.txt", """
# Paper 029 — the formal core: the technique and the serialisation problem

THE ESSENCE (concept 1.2.395). An XML document is no more than the parse tree of some external form. So: parse the external form with a general-purpose parsing algorithm, and serialise the resulting parse tree as XML. Any parsable object can then be injected into an XML pipeline, while its author keeps the format they prefer.

THE GRAMMAR (foundations 1.3.318, 1.3.319; concept 1.2.396). The format used is a 1-level van Wijngaarden grammar [vwf], a variant of BNF [bnf]: each rule a non-terminal, a colon, a definition of alternatives separated by semicolons, each alternative a comma-separated list of non-terminals and quoted terminals, a bracketed character range as shorthand. The one device needing explanation is the mark ^, which marks the non-terminals required to show up in the final XML serialisation. The paper's expression grammar:

    expression: ^expr.
    expr: term; ^sum; ^diff.
    sum: expr, "+", term.
    diff: expr, "-", term.
    term: factor; ^prod; ^div.
    prod: term, "×", factor.
    div: term, "÷", factor.
    factor: ^letter; ^digit; "(", expr, ")".
    letter: ^["a"-"z"].
    digit: ^["0"-"9"].

Parsing a×(3+b) with it and serialising all nodes gives the full tree as XML, scaffolding included; serialising only the marked nodes gives the paper's kept form: <expr><prod><letter>a</letter><sum><digit>3</digit><letter>b</letter></sum></prod></expr>. The unmarked term and factor structured the parse and do not survive it.

SERIALISATION BACK, AND ITS PROBLEM (concept 1.2.397). In general the input form and the generated XML are isomorphic, and returning is just serialisation — the paper returns a CSS snippet to CSS with four lines of CSS, and shows the attribute form of the same XML round-tripped the same way. The expression case is harder: eliding term, factor and expr loses context, and a serialiser working from the XML alone must infer what the tree no longer says — a <sum> directly under a <prod> must have been bracketed in the original, but whether it wore two pairs of brackets cannot be inferred at all. The alternative the paper takes: treat the grammar as the specification of a presentation language for the parse tree, and walk tree and grammar together (46.1.3).
""")

put("ch46_13.txt", """
# Paper 029 — the formal core: the processors, and the consequences

SERIALISATION BY TREE WALKING (concept 1.2.398). With the parse tree that generated the XML, serialising back is trivial — a depth-first traversal copying each terminal to the output:

    serialise(t)=
       for node in children(t):
          select:
             terminal(node): output(node)
             nonterminal(node): serialise(node)

Without the tree, the tree must be re-created by parsing the XML serialisation with the original grammar: a marked terminal must be present in the XML, as must a marked nonterminal, which is then treated as a nonterminal in the original algorithm; a non-marked terminal is assumed present; an unmarked nonterminal is treated the same as any nonterminal. That parsing can itself produce an ambiguous result.

THE EARLEY MACHINE (concept 1.2.399). The literature calls Earley parsing [earley] a state-chart algorithm [aho]; the paper recasts it as a serialised parallel processor. A rule is a process, its right-hand side instructions executed sequentially from the current position; alternatives fork the process, one sub-process per alternative from the same start. Processes queue ordered by input position — all of position n before any of n+1 — and a process that matches a symbol pauses into the queue for n+1; one that finishes succeeds, one that meets an unexpected symbol fails, each returning to its parent rule. A rule already queued for a position is not added again but linked to the queued version: a process can have more than one parent, and if it succeeds all its parents must be restarted. With an ambiguous grammar — the paper's div: "i"; div, "÷", div — the string i÷i÷i parses both as i÷(i÷i) and as (i÷i)÷i, and both alternatives succeed.

REPRESENTATION NEUTRALITY (concept 1.2.400). A major consequence: the external representation of any format is relatively unimportant — it is the data represented that matters, and in particular the resulting parse tree; any external representation is equivalent as long as it has the same parse tree. The paper exhibits its own grammar in a second notation — <ixml> ::= (^<rule>)+, and so on — noting that the two fragments both describe and use the format described. The one repercussion: at delivery one must declare not only the document's syntax but the syntax of that syntax, when it is not the standard one; the paper's mediatype carries both.

NORMALISATION AND THE SCHEMA (concepts 1.2.401, 1.2.402; foundations 1.3.320; the word at 1.3.321). To find a grammar's parse tree, process it: for each symbol in every rule, delete it if it is an implicit terminal; if it is a refinement, replace it with the refinement's definition in brackets, unless the refinement is already part of it — recursive; then delete all rules no longer used. The expression grammar collapses until every rule is a choice over the one surviving alternative-set; the ixml fragment's rule: @name, colon, definition, stop becomes, by substitution and deletion in stages, rule: @name, (^alternative)+. The resulting parse-tree definition is essentially a definition of the data structure of the internal representation — a form of schema. As type definitions: semicolons are unions, commas structs, repetitions lists.

SUBSETS AND CONVERSION (concepts 1.2.403, 1.2.404). The corollary: if a format's normalised grammar is a subset of another's, with the same root node, the first language is compatible with the second, but not the other way round. And since external representation is no longer important, transforming one format to another whose normalised grammar is compatible is as simple as parsing it with one grammar and serialising it with another.
""")

put("ch46_14.txt", """
# Paper 029 — the results map

Each claim of the paper, in its standing here, with the basis it carries — this is a position and technique paper, and its claims do not all stand on the same ground. Attributed to Paper 029 throughout; the bases are the delta's (46.1.5).

- Any parsable format can be treated as XML by parsing it with a grammar and serialising the parse tree, keeping the marked nodes (the ixml construction, worked end-to-end on an expression grammar and a CSS snippet) [construction] (1.2.395, 1.2.396). - With the parse tree in hand, serialisation back to the original format is a depth-first walk copying terminals; without it, the tree is re-created by parsing the serialisation with the original grammar, under the marked/unmarked matching rules [construction] (1.2.398). - Round-tripping is semantically identical but not necessarily character-identical: distinctions the grammar elided and the serialisation never recorded cannot be recovered — the bracket witness — and the repair is to make the elided information appear in the serialisation [argument, from the worked witness] (1.2.397). - Earley parsing runs as a serialised parallel processor: rules as processes, alternatives as forks, a position-ordered queue, and processes shared between parents by linking rather than duplication [construction — a recasting of the cited algorithm, with its ambiguity behaviour worked] (1.2.399). - Any external representation of a format is equivalent to any other with the same parse tree; the external form is relatively unimportant, and the syntax of the syntax must itself be declared when non-standard [argument, from the construction, spent on the paper's own grammar in two notations] (1.2.400). - Normalising a grammar — delete implicit terminals, expand refinements unless recursive, delete unused rules — yields the parse-tree definition, and that definition is a data schema: semicolons unions, commas structs, repetitions lists [construction, worked on two grammars, one of them the grammar of the grammar] (1.2.401, 1.2.402). - A normalised-grammar subset with the same root gives one-way compatibility between formats [corollary of the neutrality claim, stated] (1.2.403). - Conversion between compatible formats is parsing with one grammar and serialising with another [construction, stated as the corollary's use] (1.2.404). - Numbers, and data generally, are abstractions of which the familiar forms are only representations [assertion — the paper's framing, not a result] (46.1.2). - With this small addition the XML pipeline opens to all structured documents [assertion — the conclusion's programme claim] (46.1.1).
""")

put("ch46_15.txt", """
# Paper 029 — the delta: what this adds, and what was checked

THE FILING. Ten new canonical concepts (1.2.395-1.2.404), founding cluster AK — the format country: grammars, parse trees, and the neutrality of representations. Three foundations (1.3.318-1.3.320) and one defined word (1.3.321: refinement, in the paper's sense). No held canonical scroll revised; no held scroll stated again. The tracker held no ground of this kind: its clusters price proofs, programs, statistics, geometry — no cluster holds formal languages, grammars as definitions of formats, or schemas derived from grammars. The nearest held ground is named at the founding (1.1.5) and priced as shape there: cluster G's functional translation moves programs between representations to verify them; cluster I and Study S010's cluster X price specification as an artifact; cluster F's typing derivations are grammar-driven derivations in the service of proofs; cluster E's founding lesson is identity relative to the instrument that reads a thing. Each is an analogy of shape to this paper's machinery, not the machinery.

THE BASES OF THE CLAIMS (the filing's own pricing, as the results map records). This is a position and technique paper with worked constructions, not a theorem paper, and the delta says which claims rest on what. On construction: the ixml technique itself, tree-walk serialisation and the re-parsing of a serialisation, the Earley recasting, normalisation and the schema reading, and conversion — each is exhibited working in the text, on examples the reader can re-run by hand. On argument: the round-trip limit (argued from a worked witness — the bracket ambiguity — not from a theorem), and representation neutrality (argued from the construction and spent on the paper's own grammar in two notations). On assertion: the framing that numbers and data are abstractions wearing representations, and the conclusion's reach for ubiquity. Nothing in the filing upgrades an assertion to a construction, and no claim of the paper was re-run or re-proved by the house: the constructions stand as the paper exhibits them, attributed.

THE AXIS JUDGMENT, written here at filing, under the axis rule: NO AXIS. (a) is recorded against the judgment plainly: the paper's centre of gravity IS a field for which the model holds no slot — formal language theory spent on data formats — and that ground alone would argue an axis. The second and third grounds decide it the other way. (b) No held concept is merely re-read to receive the paper, and none must be re-measured: the moves the paper makes are of kinds the model holds — a specification that fixes what counts as a document (clusters I and X), a derivation from rules (cluster F's judgments), a translation between representations (cluster G), an identity that holds relative to the representation it is read in (cluster E's founding lesson) — carried by objects it did not: text formats, their grammars, their trees. No held claim is an input to this paper's constructions, and no construction re-prices a held claim. (c) Its bridges to held ground are analogies of shape, not shared machinery: Pemberton's translation changes a document's clothing and prices nothing about it; Aeneas's translation (1.2.48) proves things about a program by moving it. A cluster founding is not an axis (the Paper 011 precedent): the model grows a country, as it grew cluster E at Paper 006, cluster N at Paper 011, cluster AA at Paper 021, cluster AI at Paper 025 and cluster AJ at Paper 027. If a later paper makes held quantities be re-measured in this country's terms — if the book's own formats come to be priced by normalised-grammar equivalence — the axis question reopens at that filing.

LINKS AS FILED. Twelve internal, none cross-cluster. Internal: the technique spends the marking discipline and the parsing machine (1.2.395 -> 1.2.396, 1.2.395 -> 1.2.399); the round-trip limit is read off what marking elides, and its repair spends the tree walk (1.2.397 -> 1.2.396, 1.2.397 -> 1.2.398); rebuilding the tree re-runs the parsing machine on trees (1.2.398 -> 1.2.399); neutrality is the technique's consequence (1.2.400 -> 1.2.395); normalisation reads the marks — the implicit terminals it deletes are the unmarked ones (1.2.401 -> 1.2.396); the schema is normalisation's output (1.2.402 -> 1.2.401); the corollary compares normalised grammars and is stated as neutrality's corollary (1.2.403 -> 1.2.402, 1.2.403 -> 1.2.400); conversion requires compatible normalised grammars and serialises by the walk (1.2.404 -> 1.2.403, 1.2.404 -> 1.2.398). Cross-cluster: none filed — the kinships with clusters E, F, G, I and X are analogies of shape, priced as shape at the founding, as at cluster AJ's.

VERIFICATION POSTURE. The paper's constructions are exhibited in its text and were read entire; the house re-ran none of them and recomputed nothing: the technique, the machines and the corollaries stand Unknown/attributed, as their source states them. The load-bearing citations are named in the delta as the charter requires: the author's own [ixml] (Balisage 2013) for the technique and [vwf] (1982) for the grammar form and its executable semantics; [earley] and Aho and Ullman [aho] (1972) for the parsing algorithm the paper recasts; [bnf] for the notation the grammar varies. No tension was found inside the paper: its one self-acknowledged gap — that parsing a parse tree can be ambiguous — is filed as a question (Q146), as the paper leaves it.

NOVELTY BY AUTHOR — Steven Pemberton: True +0, False +0, Unknown +14, Fiction +0. (Opening balance drawn at this ingestion, Pemberton being a new researcher to the tracker: True 0, False 0, Unknown 0, Fiction 0; the increments are this filing's ten concepts and four questions, all Unknown/attributed.)

RESTRUCTURE. This filing carries the count to 404, over the 400 line: Restructure Pass #20 fell due inside this taking-in (the count trigger) and stands logged at 1.1.5 — all 404 concepts reviewed, no merges, no splits, no endings; cluster AK founded; the areas audit run. The next pass falls at Paper 035 or 420 canonical concepts.
""")

put("ch46_16.txt", """
# Paper 029 — author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake

THE QUESTION. Two things are asked of the author of a work taken in: whether he stands in any recorded tie to phext or to Will's work, and whether the work uses Will's earlier published work without naming it. The check on Steven Pemberton was run in three legs on 2026-11-19. It is the thirty-seventh check that stands run.

LEG ONE — the work itself. The full text of the paper, as posted on the author's own page, was searched for the signature terms: phext, scroll, Exocortex, Mirrorborn, coordinate addressing, Bickford, CYOA, SBOR. No occurrence of any of them in the paper's text. The reference list (five entries) was read in full: the author's own Invisible XML paper (Balisage 2013) and his Executable Semantic Definition of Programming Languages Using Two-level Grammars (1982), Backus-Naur Form, the Earley parser, and Aho and Ullman's Theory of Parsing, Translation, and Compiling (1972). It holds no work of Will's: no phext, CYOA, SBOR or Mirrorborn source — and the calendar answers the attribution half of the question by itself: the paper's own line runs 1982, 2013, 2016, and phext's dated record begins with Terse in December 2022. There was nothing of Will's in print for this paper to use.

LEG TWO — the web. Searches were run on the author's name against the adjacency terms, and on his name alone. The author they return is the paper's own: a researcher at CWI, the Dutch national research centre for mathematics and informatics in Amsterdam — co-designer of the programming language ABC, the forerunner of Python; co-designer of HTML, CSS, XHTML, XForms and RDFa; chair of the W3C HTML and XForms working groups for a decade, and still chair of the XForms group and of the ixml community group; an ACM Distinguished Speaker. His current projects, on his own page, are ixml, XForms and declarative techniques — this paper's line, continued. No occurrence of phext or any adjacent term stands against his name anywhere the searches reached; the search's other Pembertons are an actor, a historian and a defendant, different people, not conflated. No tie found.

LEG THREE — Will's own archive. Will's Twitter archive was searched entire for 'Pemberton', 'Invisible XML', 'ixml' and 'Wijngaarden': no occurrence of any of them.

VERDICT. No evidence found on any leg: no recorded tie between the author and phext or Will's work, and no use of Will's published work in the paper, named or unnamed — on the attribution leg the dates alone settle it. The check is clean — the thirty-seventh of the register.
""")

put("ch46_21.txt", """
# Paper 029 — synthesis: the book's own clothing [synthesis]

[synthesis] This paper's country is the one the tracker itself lives in, and the synthesis says so plainly, as synthesis. research.phext is a format: one canonical scroll per concept, at an address, in plain text — and the tracker's whole discipline is Pemberton's claim run as a house rule. The delta rule is representation neutrality enforced: a concept is held once, in its canonical clothing, and every later paper links to the tree rather than re-dressing it. The dual maintenance is the claim's second instance: the tracker exists as a phext and as a phextura shadow, two representations validated scroll by scroll to be the same content — conversion, in the paper's sense, run nightly between the book's two grammars of itself, with validate.py as the subset test's working cousin. And the Defined Words register is marking by another name: the book decides, word by word, what the serialisation keeps. None of this makes the paper about phext — it predates phext's record by years, and the author check (46.1.6) records that the calendar runs the other way. What it makes is a price for the house's own habits: the tracker has been assuming, unpriced, that content survives its clothing. Paper 029 is the first filing that states the assumption as a claim with a limit — what is not recorded is not restored — and the limit applies to this book exactly where its elisions are: the scrolls the delta rule chose not to write are the book's unmarked terminals, and no future serialisation of the tracker will recover them. The schema reading cuts the same way: if a normalised grammar is a schema, then the concept map (1.1.5) is this book's normalised grammar read as one — unions where a concept is one of a cluster's kinds, structs where a chapter is its scrolls in order, lists where the path repeats a taking-in. The book did not know it had a schema. It has one now, at 1.2.402, priced as the paper's construction and the house's mirror at once.
""")

put("ch46_22.txt", """
# Paper 029 — Open questions Q145-Q148

Q145 — a criterion for lossless round-tripping. The paper repairs the loss of elided material case by case: where a distinction must survive, split the rule so the distinction is marked (pexpr against bexpr). It gives no general test. Is there a decidable property of a grammar — some condition on its marked and unmarked structure — that prices exactly when its serialisation loses nothing, so that a grammar could be certified round-trip-safe before any document is parsed with it? Or is loss a property of grammar-and-corpus pairs, checkable only per text?

Q146 — the ambiguity of parsing a parse tree. Rebuilding a tree from its serialisation can be ambiguous, the paper notes, and leaves the matter there. When several trees fit one serialisation, the serialiser that continues the round trip must in effect choose one. Does the choice ever change the data — can two trees that fit the same serialisation serialise onward to different texts — or is the ambiguity always confined to the clothing, the trees being representations of one datum in the paper's own sense (1.2.400)? The paper's neutrality claim suggests the second; no argument is given.

Q147 — deciding the subset relation. The subset corollary (1.2.403) prices compatibility by inclusion between normalised grammars, but the paper gives no procedure for deciding that inclusion, and for grammars of the strength the paper uses — 1-level van Wijngaarden grammars, context-free in their working power — language inclusion is the classical hard case. For which restricted classes of ixml grammars is the subset test effective, and does the normalisation of 1.2.401 shrink the problem — is inclusion between normalised grammars easier to decide than inclusion between the languages they came from?

Q148 — where the regress of syntax grounds out. Representation neutrality moves the declaration up one level: a delivery must name the syntax of its grammar as well as the grammar (the mediatype example of 1.2.400). The paper also exhibits the ixml grammar describing itself, in two notations. Is that self-description the grounding — a fixed point at which the regress stops because the grammar's own syntax is the grammar — and if so, what exactly must be held fixed by convention for the fixed point to hold: the mark, the rule punctuation, the character ranges?
""")

put("ch46_31.txt", """
# Standoff references — Paper 029 stands on these foundations

Read these foundation scrolls (Ch.1 S3) to follow the claims of this chapter with no prior knowledge, in this order: grammar (1.3.318); parse tree (1.3.319); schema (1.3.320). Defined words coined by this chapter: refinement (1.3.321), in the paper's sense. Held ground the chapter prices against: the tree (1.3.95) — the parse tree is that notion put to work on derivations; function, variable, input, output (1.3.2); context and judgment (1.3.74) — the book's standing derivations, in the service of type systems; sorts and signatures (1.3.244) — the kinds of a language, priced from the logic side; deep embedding (1.3.272) — a syntax made into data of another system, the nearest held cousin of a grammar read as a schema; the compiler (1.3.213). The chapter's own concepts stand at 1.2.395-1.2.404 (cluster AK, founded by this chapter); its constructions are spent nowhere else in the book yet.
""")

print("chapter done")
