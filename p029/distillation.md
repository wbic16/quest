# Paper 029 — distillation (working notes, not the filing)

Steven Pemberton (CWI, Amsterdam), "Data Just Wants to Be
Format-Neutral", Proc. XML Prague 2016, Prague, pp. 109-120,
ISBN 978-80-906259-0-7. Posted by Will in the MOAT chat
2026-11-19 13:56 CST as the bare page URL:
homepages.cwi.nl/~steven/Talks/2016/02-12-prague/data.html —
the paper's full text (proceedings PDF at archive.xmlprague.cz;
the posted HTML is the primary source). Read in full from the
posted page 2026-11-19 (1,076 lines rendered).

PROTOCOL POSITION. Non-sample Will-posted ingestion. The
sample stands at 9 of 12; Will-posted stratum complete (4 of 4,
closed by Paper 027), cron stratum complete (5 of 5, Paper
028). No blind seal, no protocol score. NI computed from the
filed delta into the ledger, as every paper's is. The charter's
ledger weighing still carries an axis flag for every paper, so
the axis judgment is written at filing (46.1.5) on the axis
rule's three grounds, following the Paper 027 form.

## The paper's claims, by basis

CONSTRUCTION (worked in the text):
- ixml: parse any parsable format with a grammar (1-level van
  Wijngaarden grammar, a BNF variant), serialise the parse tree
  as XML; ^ marks the nonterminals/terminals retained in the
  serialisation. Worked end-to-end on an expression grammar
  (a×(3+b)) and a CSS snippet, both serialisations shown.
- Serialisation by tree walking: with the parse tree,
  serialise(t) = depth-first walk, copy terminals to output
  (pseudocode given). Without it, re-create the tree by
  "parsing" the XML with the original grammar (marked terminal
  and marked nonterminal must be present; unmarked terminal
  assumed present; unmarked nonterminal treated as any
  nonterminal). That parse can itself be ambiguous.
- Earley parsing recast: rules as processes, alternatives as
  forks, queue ordered by input position, a process that
  matches a symbol pauses to the queue for n+1, success/failure
  returns to parent; a rule already queued for a position is
  linked, not duplicated — a process can have several parents,
  and success restarts all of them. Ambiguity example worked
  (i÷i÷i, two trees).
- Grammar normalisation: for each symbol in every rule —
  (1) implicit terminal: delete; (2) refinement: replace by its
  definition in brackets, unless recursive; then delete unused
  rules. Worked on the expression grammar and on a fragment of
  the ixml grammar for itself, to a final parse-tree
  description.

ARGUMENT (from the constructions):
- Round-tripping is semantically identical but not
  necessarily character-identical: elided material that is
  unrecorded cannot be recovered (the bracket example: (b+1)
  vs {b+1} give the identical serialisation; two pairs of
  brackets uninferable). Repair: effective information about
  elided characters has to appear in the serialisation (split
  rules: pexpr/bexpr).
- Representation neutrality: any external representation of a
  format is equivalent as long as it has the same parse tree;
  the external form is relatively unimportant. Consequence
  priced by the paper itself: the syntax of the syntax must
  also be declared (the mediatype example), and the paper
  exhibits ixml's grammar in two notations that both describe
  and use the format.
- The normalised grammar IS a data schema: the parse-tree
  definition is a definition of the data structure of the
  internal representation; semicolons are unions, commas
  structs, repetitions lists — type definitions.
- Subset corollary: normalised grammar of one format a subset
  of another's, same root node => the first language is
  compatible with the second, one way only.
- Data conversion: parse with one grammar, serialise with
  another, given compatible normalised grammars.

ASSERTION (framing, stated not argued):
- "All numbers are abstractions" — representations of a number
  (CXXVII, 127, 7F, 1111111) are one concept; likewise data
  formats. The motivating frame, not a result.
- The conclusion's reach: with "a relatively small addition"
  the XML pipeline opens to all structured documents, "making
  XML truly ubiquitous" — a programme claim.

## Filing shape

10 new concepts (1.2.395-1.2.404), cluster AK FOUNDED (the
tracker holds no formal-languages / format ground; nearest
neighbours F/G/I/X/E are shape, not machinery):
  395 Invisible XML (ixml)
  396 Marking — the ^ retention discipline
  397 Round-tripping and its limit
  398 Serialisation by tree walking; parsing a parse tree
  399 Earley parsing as a serialised parallel processor
  400 Representation neutrality
  401 Grammar normalisation
  402 The normalised grammar as a data schema
  403 The subset corollary
  404 Format conversion
3 foundations (1.3.318 grammar; 1.3.319 parse tree;
1.3.320 schema) + 1 defined word (1.3.321 refinement, in
Pemberton's sense).
NI = 10/404 = 0.0248. Count after: 404 — the 400-concept
trigger FIRES: Restructure Pass #20 runs inside this
taking-in. Next triggers after: Paper 035 or 420 concepts.
Machines: 4, all stated — M1 Earley process machine, M2
tree-walk serialiser, M3 parse-tree parser, M4 normalisation
machine; all homed 46.1.3 except M4 (46.1.3 too — all four in
the second formal core, as at Paper 028). Total 151 -> 155
(131 stated, 24 inferred).
Questions Q145-Q148 (lossless-round-trip criterion;
parse-tree-parse ambiguity; subset-test decidability;
syntax-of-syntax grounding).
Links as filed: 12 internal, 0 cross (neighbours priced as
shape at the founding).
Axis: NO — (a) recorded against (new field, no slot); (b)
decides: the paper's moves are of kinds the model holds
(specification, derivation, translation between
representations, identity relative to the instrument),
carried by objects it did not; no held claim is an input and
none is re-priced; (c) bridges are analogies of shape.
Cluster founding is not an axis (P011 precedent; E/N/AA/AI/AJ
line). Reopening condition stated.
Author check #37: no evidence found (three legs run
2026-11-19; see 46.1.6). Novelty by author: Pemberton
Unknown +14 (10 concepts + 4 questions), opening balance
drawn (0,0,0,0). Researchers 134 -> 135.
Registry: 1061 + 26 first entries (10 concepts, 3
foundations, 1 word, 9 chapter scrolls... count: concepts 10
+ foundations 3 + word 1 + chapter 46.1.1-46.1.6 (6) +
46.2.1 synthesis + 46.2.2 questions + 46.3.1 standoff = 23)
= 1084 entries expected. [Chapter scrolls: 6 + 2 + 1 = 9;
total new scrolls 10+3+1+9 = 23; 1061+23 = 1084.]
