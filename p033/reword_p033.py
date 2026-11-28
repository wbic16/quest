#!/usr/bin/env python3
"""Singular reword pass over the Paper 033 text sources: possessives of
common nouns restructured, prose words outside the atlas replaced.
Every replacement asserted to occur at least once across the sources;
a final sweep asserts none of the target words remain."""
import glob, pathlib

FILES = [pathlib.Path(p) for p in sorted(glob.glob(
    str(pathlib.Path.home() / "workspace/thirst-quest/p033/make_texts_p033*.py")))]

REPL = [
    # possessives -> of-phrases
    ("the draft's trace formula", "the trace formula of the draft"),
    ("the draft's last chapter", "the last chapter of the draft"),
    ("The draft's move is to prove", "The move of the draft is to prove"),
    ("The device is the draft's replacement for the manufacture of multiplicity",
     "The device is what the draft puts in place of the manufacture of multiplicity"),
    ("the draft's own overview breaks", "the overview of the draft itself breaks"),
    ("of the draft's section 1.4.3", "of section 1.4.3 of the draft"),
    ("over the draft's holomorphic family", "over the holomorphic family of the draft"),
    ("for the draft's own family", "for the family of the draft itself"),
    ("In the draft's restatement of its trace formula", "In the restatement of its trace formula in the draft"),
    ("the draft's expectation", "the expectation of the draft"),
    ("in the draft's telling", "in the telling of the draft"),
    ("the draft's fourteenth chapter exhibits", "the fourteenth chapter of the draft exhibits"),
    ("the draft's own route", "the route of the draft itself"),
    ("The draft's acknowledgments give", "The acknowledgments of the draft give"),
    ("in the draft's own framing", "in the framing of the draft itself"),
    ("the draft's whole design", "the whole design of the draft"),
    ("the draft's file follows", "the file of the draft follows"),
    ("on the draft's own acknowledgments", "on the acknowledgments of the draft itself"),
    ("on the draft's title page", "on the title page of the draft"),
    ("the draft's construction", "the construction of the draft"),
    ("The draft's thirteenth chapter", "The thirteenth chapter of the draft"),
    ("over the draft's approximating family", "over the approximating family of the draft"),
    ("in the draft's favour", "in favour of the draft"),
    ("this draft's ground", "the ground of this draft"),
    ("the draft's claim can be checked", "the claim of the draft can be checked"),
    ("The draft's completeness claim stands refuted", "The completeness claim of the draft stands refuted"),
    ("the draft's programme (1.2.467)", "the programme of the draft (1.2.467)"),
    ("the draft's readers cannot run", "the readers of the draft cannot run"),
    ("the draft's readiness", "the readiness of the draft"),
    ("The draft's own plan gives it", "Its own plan gives it"),
    ("the draft's discussion of divisorial strata", "the discussion of divisorial strata in the draft"),
    ("the draft's eleventh chapter", "the eleventh chapter of the draft"),
    ("The draft's durable residue", "The durable residue of the draft"),
    ("the draft's completeness claim (1.2.465)", "the completeness claim of the draft (1.2.465)"),
    ("The draft's completeness claim and that bound are filed", "The completeness claim of the draft and that bound are filed"),
    ("the overview's route to the zeros' location", "the route of the overview to the zeros' location"),
    ("the overview's Montel step needs", "the Montel step of the overview needs"),
    ("of the overview's deduction", "of the deduction of the overview"),
    ("the overview's deduction route falls", "the deduction route of the overview falls"),
    ("its overview's load-bearing bound", "the load-bearing bound of its overview"),
    ("whose overview's key bound is refuted", "whose overview carries a key bound that stands refuted"),
    ("A trace formula's spectral side", "The spectral side of a trace formula"),
    ("the trace formula's geometric side", "the geometric side of the trace formula"),
    ("the trace formula's spectral side", "the spectral side of the trace formula"),
    ("The trace formula's own fate", "The fate of the trace formula itself"),
    ("the argument's shape", "the shape of the argument"),
    ("The restatement's hypotheses add", "The hypotheses of the restatement add"),
    ("an independent implementation of the comparator's statement matching confirms",
     "an independent implementation whose statement matching confirms"),
    ("the introduction's section 1.6", "section 1.6 of the introduction"),
    ("the shell structure's argument", "the argument of the shell structure"),
    ("the unit ball's factor for the unit circle's", "the factor of the unit ball for that of the unit circle"),
    # prose words
    ("which locates nothing", "which decides nothing"),
    ("gathers the rule's local behaviour", "takes in the rule's local behaviour"),
    ("the gap is disclosed by the document's own notes", "the gap is shown by the document's own notes"),
    ("by degenerating the global operator to its S-local form", "by a step-by-step degeneration of the global operator to its S-local form"),
    ("sit inside the ideles diagonally", "sit inside the ideles along the diagonal"),
    ("multiplicatively — the value on a product", "by multiplication — the value on a product"),
    ("Chapter 13 restates the trace formula", "Chapter 13 states the trace formula again"),
    ("Its section 13.3 restates the trace formula", "Its section 13.3 states the trace formula again"),
    ("compute the S-local trace; reassemble", "compute the S-local trace; put the whole back together"),
    ("the S-local trace computation; reassembly", "the S-local trace computation; the whole put back together"),
    ("one internal absence the house verifies", "one internal absence the house has verified"),
    ("2 authorial Finish! notes", "2 Finish! notes of the author's"),
    ("is EXTENDED, not refounded", "is EXTENDED, not founded again"),
    ("named its own reopening condition", "named the condition under which it would open again"),
    ("chaining theta lifts to counterfeit a derivative", "chaining theta lifts so as to manufacture a derivative"),
    ("can testify about the ones it cannot see", "can bear witness about the ones it cannot see"),
    ("two established witnesses concur", "two established witnesses agree"),
    ("a true identity whose zero-locating use was misjudged", "a true identity whose use to place the zeros did not hold"),
    ("between two unpalatable options, silence setting the other claim's narrative if nothing was said",
     "between two options, neither of them good, silence setting the other claim's narrative if nothing was said"),
    ("no unattributed use", "no use without naming"),
    ("no state of the machine inspects completeness", "no state of the machine checks completeness"),
    ("against the artifact's narrower one", "against the claim of the artifact, which is less wide"),
    ("and the unreached terminals ACCEPTED and ABANDONED", "and the terminals ACCEPTED and ABANDONED, not yet reached"),
]

texts = {f: f.read_text(encoding="utf-8") for f in FILES}
missing = []
for old, new in REPL:
    hit = False
    for f in texts:
        if old in texts[f]:
            texts[f] = texts[f].replace(old, new)
            hit = True
    if not hit:
        missing.append(old)
if missing:
    raise SystemExit(f"REPLACEMENTS NOT FOUND: {missing}")

TARGETS = ["draft's", "overview's", "formula's", "argument's", "ball's",
           "circle's", "restatement's", "introduction's", "comparator's",
           "structure's", "inspects", "restates", "locates", "gathers",
           "reassembly", "reassemble", "verifies", "disclosed", "narrower",
           "degenerating", "unreached", "unpalatable", "authorial",
           "refounded", "reopening", "unattributed", "counterfeit",
           "testify", "concur", "misjudged", "locating", "diagonally",
           "multiplicatively"]
leftover = []
for f, s in texts.items():
    for w in TARGETS:
        if w in s:
            leftover.append((f.name, w))
if leftover:
    raise SystemExit(f"LEFTOVER TARGETS (nothing written): {leftover}")

for f, s in texts.items():
    f.write_text(s, encoding="utf-8")
print("reword pass applied to", [f.name for f in FILES])
