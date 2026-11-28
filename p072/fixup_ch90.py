#!/usr/bin/env python3
"""Chapter-90 form fixup: the first drafts of the nine
chapter scrolls were written in a '(Paper 072)' heading
form; the house form (read first-hand from Chapter 89's
files after the drafts) uses canonical short headings and
its own body forms. This script replaces each draft-1
scroll body in the builder with the house-form text,
every anchor count-asserted unique. The substance is
unchanged; two content corrections ride along: the
References scroll takes the house bibliographic form
(the draft's standoff prose is not the house form for
3.1; the concepts carry their own standings), and the
author check is written in the four-legs numbered form."""
import pathlib, sys

BUILDER = pathlib.Path("/home/hatch/workspace/research-tracker/build_research_phext.py")
NEW = pathlib.Path("/home/hatch/workspace/thirst-quest/p072/texts")
OLD = pathlib.Path("/home/hatch/workspace/thirst-quest/p072/texts_draft1")


def body(p):
    return p.read_text(encoding="utf-8").strip("\n").strip()


src = BUILDER.read_text(encoding="utf-8")
for fn in ["ch90_11.txt", "ch90_12.txt", "ch90_13.txt", "ch90_14.txt",
           "ch90_15.txt", "ch90_16.txt", "ch90_21.txt", "ch90_22.txt",
           "ch90_31.txt"]:
    old, new = body(OLD / fn), body(NEW / fn)
    n = src.count(old)
    if n != 1:
        print(f"FAIL {fn}: draft occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1)
    print(f"ok {fn}")
BUILDER.write_text(src, encoding="utf-8")
print("builder chapter 90 now in house form")
