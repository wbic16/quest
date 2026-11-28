#!/usr/bin/env python3
"""Write the Paper 029 drawing paragraph text (1.4.1), wrapped."""
import pathlib, textwrap

T = pathlib.Path.home() / "workspace/thirst-quest/p029/texts"

body = """
The counts at the drawing of Paper 029 (2026-11-19, Restructure Pass #20 run with the taking-in): the phext stands at 1084 scrolls and the living registry exact at 1084 — True 458 (380 by definition, 78 by receipt), Unknown 619 (541 by the say-so of a source, 46 reasoned links, 30 open questions, 2 weighed estimates), False 0, Fiction 7. The additions of the drawing: ten concepts, three foundations, one defined word, and the nine scrolls of a chapter — twenty-three first entries. No held scroll was carried in a new form, and no standing moved: the ten concepts stand Unknown by attribution, as their source states them — Invisible XML, marking, round-tripping and its limit, serialisation by tree walking and parsing a parse tree, Earley parsing as a serialised parallel processor, representation neutrality, grammar normalisation, the normalised grammar as a data schema, the subset corollary, and format conversion. The chapter's own scrolls stand as their kinds stand: the record, the two formal cores, the results map, the delta and the author check attributed — the paper read entire in HTML form, the checks as run; the house reading synthesis; the open questions open; the standoff references stipulation. Nothing the model carries has yet been found against, and it still holds no worked example of its own making.
"""

out = []
for para in body.strip().split("\n\n"):
    out.append(textwrap.fill(" ".join(para.split("\n")), width=45,
                             break_long_words=False,
                             break_on_hyphens=False))
(T / "edit_drawing29.txt").write_text("\n\n".join(out) + "\n", encoding="utf-8")
print("wrote edit_drawing29.txt")
