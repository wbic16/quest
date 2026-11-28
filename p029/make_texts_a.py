#!/usr/bin/env python3
"""Write the Paper 029 concept/foundation/word texts, wrapped at the
house measure (~45 cols), each file starting with two newlines."""
import pathlib, textwrap

T = pathlib.Path.home() / "workspace/thirst-quest/p029/texts"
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


put("c395.txt", """
Concept: Invisible XML (ixml) — a method for treating any parsable format as if it were XML. Parse the external form with a general-purpose parsing algorithm, using a grammar of the format, and serialise the resulting parse tree as XML: the document enters an XML pipeline without its author writing XML. The parsing can be undone, so the XML can be serialised back to the original format — round-tripping. The grammar is written in a 1-level van Wijngaarden grammar, a variant of BNF: rules of alternatives of terminals and non-terminals, with the mark ^ deciding what the serialisation keeps (1.2.396). The founding concept of cluster AK: the paper's whole country is the claim that a format is its grammar, and its data the grammar's parse trees. Source: Paper 029.
NEW in Paper 029.
""")

put("c396.txt", """
Concept: marking — the ^ of an ixml grammar, the mark that decides what the serialisation keeps. A non-terminal or terminal marked ^ in the grammar is required to show up in the final XML serialisation; an unmarked one is elided — it structures the parse without surviving it. In the paper's expression grammar, expr, sum, prod, letter and digit are marked, while term and factor are not: the serialisation of a×(3+b) keeps <expr><prod><letter>a</letter><sum>... and drops the scaffolding between. Marking is the grammar's one discretionary act, and everything the paper prices later is priced off it: what is elided is what round-tripping cannot promise to restore (1.2.397), and normalisation deletes exactly the unmarked terminals (1.2.401). Source: Paper 029.
NEW in Paper 029.
""")

put("c397.txt", """
Concept: round-tripping and its limit — the return of generated XML to its original format by serialisation, and the exact point where the return stops being faithful. With the parse tree in hand the return is exact (1.2.398). From the serialisation alone it is semantically identical but not necessarily character-identical: material the grammar elided and the serialisation never recorded cannot be recovered. The paper's witness: a grammar allowing several sorts of brackets with no separate meaning gives (b+1) and {b+1} the identical serialisation, so no serialiser can tell which stood in the original — and nested double brackets cannot even be inferred. The repair the paper prices: effective information about the elided characters has to appear in the serialisation, for instance by splitting one factor rule into marked pexpr and bexpr rules, so the distinction is carried as structure. What is not recorded is not restored: the limit is information, not effort. Source: Paper 029.
NEW in Paper 029.
""")

put("c398.txt", """
Concept: serialisation by tree walking, and parsing a parse tree — the two directions between a parse tree and its text. Serialisation with the tree in hand is a depth-first walk: at a terminal, copy it to the output; at a non-terminal, recurse — the paper gives it as a five-line program. The hard direction is the general case, where only the XML serialisation survives: the tree must be re-created by parsing the serialisation itself with the original grammar. The matching rules are the paper's: a marked terminal must be present in the XML, as must a marked nonterminal, which is then treated as a nonterminal of the original parse; an unmarked terminal is assumed present; an unmarked nonterminal is treated as any nonterminal. The rebuilt tree then serialises by the walk. The paper notes, and leaves unpriced, that this second parse can itself be ambiguous (Q146). Source: Paper 029.
NEW in Paper 029.
""")

put("c399.txt", """
Concept: Earley parsing as a serialised parallel processor — the paper's recasting of the Earley algorithm [earley] from a state chart to a machine of processes. Each rule is a process: its right-hand side a series of instructions for matching the input from the current position, executed sequentially. A rule with several alternatives forks into a sub-process per alternative, each from the same start position. Processes sit in a queue ordered by input position: all processes for position n run before any for n+1. A process that matches a symbol pauses and joins the queue for n+1; one that finishes its instructions succeeds and returns to its parent; one that meets an unexpected symbol fails and returns. A rule succeeds if any alternative does; several can, if the grammar is ambiguous. The sharing clause is the machine's heart: a rule already queued for a position is not queued again but linked — a process can have more than one parent, and on its success all its parents must be restarted. Source: Paper 029.
NEW in Paper 029.
""")

put("c400.txt", """
Concept: representation neutrality — the paper's central consequence: from the point of view of ixml, any external representation of a format is equivalent as long as it has the same parse tree, so the external representation of any format is relatively unimportant; it is the data represented that matters, and in particular the resulting parse tree. The paper spends the claim on its own grammar: the ixml grammar is exhibited in two notations — its own colon-and-semicolon form and a BNF-like form with ::= and angle brackets — both describing, and using, the format described, with the same serialised parse tree either way. The one repercussion is priced in the same breath: at delivery one must declare not only the syntax of the document being parsed but the syntax of that syntax, if it is not the standard one — the paper's mediatype example carries both. Neutrality moves the declaration up one level; it does not abolish it (Q148). Source: Paper 029.
NEW in Paper 029.
""")

put("c401.txt", """
Concept: grammar normalisation — the procedure that turns an ixml grammar into the definition of its own parse trees. For each symbol in every rule: if it is an implicit terminal, delete it; if it is a refinement, replace it with the definition of that refinement enclosed in brackets, unless the refinement is already part of it — that is, unless it is recursive. Then delete all rules that are no longer used. The paper runs the procedure on its expression grammar, where every rule collapses onto the one surviving choice (^letter; ^digit; ^prod; ^div; ^sum; ^diff), and on a fragment of the ixml grammar for itself, where rule: @name, colon, definition, stop becomes rule: @name, (^alternative)+ by substitution and deletion in stages. What survives is only what the serialisation can contain: the parse-tree definition, which the paper then reads as a schema (1.2.402). Source: Paper 029.
NEW in Paper 029.
""")

put("c402.txt", """
Concept: the normalised grammar as a data schema — the paper's reading of normalisation's output. The resulting parse-tree definition is essentially a definition of the data structure for the internal representation of the document: in other words, a form of schema. Read as data-structuring, the normalised rules are type definitions: semicolons represent unions, commas represent structs, and repetitions represent lists. The grammar of a format and the schema of its data are therefore not two artifacts that must be kept in agreement; the schema is the grammar, normalised — derived by a procedure (1.2.401), not designed beside it. The paper's worked endpoint is the parse-tree description of the ixml grammar fragment itself: ixml: (^rule)+; rule: @name, (^alternative)+; alternative: a repetition of the six term kinds — a schema of grammars, written in the grammar's own output form. Source: Paper 029.
NEW in Paper 029.
""")

put("c403.txt", """
Concept: the subset corollary — the paper's compatibility test between formats. A corollary of representation neutrality (1.2.400): if a format has a normalised grammar that is a subset of another format's normalised grammar, and the two have the same root node, then the first language is compatible with the second — but not the other way round. Compatibility is one-way inclusion of parse-tree definitions: every tree the smaller grammar licenses is a tree the larger one licenses, so data written in the first can be received as data of the second, and the reverse direction is exactly what the asymmetry denies. The corollary prices formats against each other without any document changing hands: the comparison is made on the normalised grammars — the schemas of 1.2.402 — alone. The paper states the corollary without a procedure for deciding the subset relation (Q147). Source: Paper 029.
NEW in Paper 029.
""")

put("c404.txt", """
Concept: format conversion — the paper's closing construction: since external representation is no longer important, transforming one format to another, as long as their normalised grammars are compatible, is parsing with one grammar and serialising with another. The parse tree is the pivot: the first grammar reads the source text into the shared tree, the second grammar's serialisation (1.2.398) writes the same tree out in the target clothing. The paper's instance is reflexive — transforming an ixml grammar itself into a different representation of a grammar — but the construction is general: any two formats whose normalised grammars stand in the subset relation of 1.2.403, or share the parse-tree definition outright, convert into each other by this one move, with no format-specific converter written. Conversion is not a programme per pair of formats; it is the technique of 1.2.395 read in both directions at once. Source: Paper 029.
NEW in Paper 029.
""")

put("f318.txt", """
Foundation: grammar A set of rules for building strings. Each rule names a non-terminal — a symbol that stands for a structure — and gives its definition as one or more alternatives; each alternative is a sequence of terminals (literal characters or character ranges, the atoms that actually appear in a string) and non-terminals. A string belongs to the language of the grammar when the start symbol's definition can be expanded, rule by rule, until only terminals remain and they spell the string. Grammars are how a format says what its documents are: change the rules and you change which strings count as documents at all. Builds on: function, variable, input, output (1.3.2, as the book's standing ground for named things and their values). Source: Paper 029.
""")

put("f319.txt", """
Foundation: parse tree The tree of a derivation. To parse a string against a grammar is to expand the start symbol into the string by the grammar's rules; the parse tree records that expansion: the root is the start symbol, each interior node is a non-terminal expanded by one rule, its children are the symbols of the chosen alternative in order, and the leaves, read left to right, are the terminals — the string itself. One string can have several parse trees when the grammar is ambiguous, and one parse tree can be the tree of several strings when parts of the expansion leave no trace in the leaves. The tree, not the string, is where the structure lives. Builds on: grammar (1.3.318); tree (1.3.95). Source: Paper 029.
""")

put("f320.txt", """
Foundation: schema A definition of the shapes that data may take. A schema names structures: a union (a value is one of these kinds), a struct (a value is these parts, in this order, under these names), a list (a value is a repetition of one kind), and leaves of primitive kinds such as strings and numbers. Data conforms to a schema when its shape is one the schema licenses; a schema is checked against data, and data is read through it. A schema is a grammar with the clothing removed: it prices the shape of the thing, not the characters that carry it. Builds on: grammar (1.3.318); parse tree (1.3.319). Source: Paper 029.
""")

put("w321.txt", """
Defined word: refinement In the sense of Paper 029: a non-terminal whose rule exists only to give structure to other definitions — a name under which a piece of a definition is gathered so that definitions can be built from it — and which grammar normalisation therefore expands away in place, replacing each use by its definition, unless the refinement is recursive. Not the everyday sense of making finer: a refinement here is not an improvement of a definition but a joint in it, and normalisation deletes exactly the joints. Coined here as a defined word of the book: the word is the paper's, the register entry is the tracker's, fixing which non-terminals the normalisation of 1.2.401 spends. Source: Paper 029.
""")
print("done")
