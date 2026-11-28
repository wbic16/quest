#!/usr/bin/env python3
"""Apply the Paper 029 filing to build_research_phext.py's SCROLLS.

Phase A (the filing proper). Phase B (registry-driven: the Section 4
drawing paragraph in 1.4.1) runs after the registry extraction, in
integrate_p029_phaseb.py. Every edit is anchored on a string asserted
to occur exactly once in the builder source as it stands before this
script runs. New scroll texts live in
~/workspace/thirst-quest/p029/texts/. The builder itself is run
separately afterwards.
"""
import pathlib
import sys

B = pathlib.Path.home() / "workspace/research-tracker/build_research_phext.py"
T = pathlib.Path.home() / "workspace/thirst-quest/p029/texts"
src = B.read_text(encoding="utf-8")
ORIG_LEN = len(src)


def load(name):
    return (T / name).read_text(encoding="utf-8").rstrip("\n")


def tup(advance, text):
    return f'    ("{advance}", """{text}"""),\n'


def rep(old, new, label):
    global src
    n = src.count(old)
    if n != 1:
        print(f"FAIL {label}: anchor occurs {n} times")
        sys.exit(1)
    src = src.replace(old, new, 1)
    print(f"ok {label}")


# ---------------------------------------------------------------- inserts
# 1. Ten concepts (1.2.395-1.2.404) before the Section 3 door tuple.
concepts = "".join(tup("scroll", load(f"c{n}.txt")) for n in range(395, 405))
rep('    ("section", """# Foundations — the level-zero layer (charter rule 9)',
    concepts + '    ("section", """# Foundations — the level-zero layer (charter rule 9)',
    "insert concepts")

# 2. Three foundations (1.3.318-1.3.320) and one word (1.3.321) after 1.3.317.
s3 = "".join(tup("scroll", load(f"f{n}.txt")) for n in range(318, 321))
s3 += tup("scroll", load("w321.txt"))
rep('Source: Paper 028."""),\n    ("section", """# The epistemic registry',
    'Source: Paper 028."""),\n' + s3 + '    ("section", """# The epistemic registry',
    "insert foundations")

# 3. Chapter 46 tuples at the end of SCROLLS.
ch = tup("chapter", load("ch46_11.txt"))
for f in ("ch46_12", "ch46_13", "ch46_14", "ch46_15", "ch46_16"):
    ch += tup("scroll", load(f + ".txt"))
ch += tup("section", load("ch46_21.txt"))
ch += tup("scroll", load("ch46_22.txt"))
ch += tup("section", load("ch46_31.txt"))
rep('else in the book yet."""),\n]',
    'else in the book yet."""),\n' + ch + ']',
    "append chapter 46")

# ------------------------------------------------------------- in-place
# E1+E2: narrative v42 + closing paragraph; index line for the narrative.
rep("# World-model narrative — v41 (after Paper 028, 2026-11-19)",
    "# World-model narrative — v42 (after Paper 029, 2026-11-19)",
    "narrative title")
rep("a seal stands\nfor it, and its score is computed by script in\nthe same pass.",
    "a seal stands\nfor it, and its score is computed by script in\nthe same pass."
    + load("edit_narrative.txt"),
    "narrative append")
# (No builder-side narrative index line: the §4 lists are regenerated
# from the registry, whose claim for 1.1.2 is set in the extractor.)

# E3: source index entry.
rep("Chapter: 1.1.1/1.1.1/45.1.x (synthesis at\n45.2.x)",
    "Chapter: 1.1.1/1.1.1/45.1.x (synthesis at\n45.2.x)"
    + load("edit_source_index.txt"),
    "source index append")

# E4: ledger weighing.
rep("the\nscore for this paper follows by script in the\nsame pass.",
    "the\nscore for this paper follows by script in the\nsame pass."
    + load("edit_ledger.txt"),
    "ledger append")

# E5+E6: concept map — header, cluster AK founding addendum, Pass #20 log.
rep("CLUSTERS (394 canonical concepts after Paper 028)",
    "CLUSTERS (404 canonical concepts after Paper 029)",
    "map header")
rep("Next pass due at Paper 030 or 400 canonical\nconcepts, or on overlap revealed by a delta.",
    "Next pass due at Paper 030 or 400 canonical\nconcepts, or on overlap revealed by a delta."
    + load("edit_pass20.txt"),
    "pass 20 log")
rep("Standoff\nmap for the extension (1.2.382- 1.2.394):\nfoundations 1.3.314-1.3.316; defined word\n1.3.317.",
    "Standoff\nmap for the extension (1.2.382- 1.2.394):\nfoundations 1.3.314-1.3.316; defined word\n1.3.317."
    + load("edit_cluster_ak.txt"),
    "cluster AK founding")

# E7: machines area — Chapter 46 block before the swept marker.
rep("\nSWEPT, NO MACHINE FOUND",
    load("edit_machines46.txt") + "\n\nSWEPT, NO MACHINE FOUND",
    "machines chapter 46")

# E8: statements area — the machines tally (end of 1.5.3).
rep("the corrected-derivative machine (45.1.3),\ninferred.",
    "the corrected-derivative machine (45.1.3),\ninferred." + load("edit_machines_tally.txt"),
    "machines tally")

# E9: reference area — Paper 029 sentence + standoff count.
rep("(1.3.315), and free boundary and the conormal\n(1.3.316).",
    "(1.3.315), and free boundary and the conormal\n(1.3.316)." + load("edit_ref29.txt"),
    "reference paper 029")
rep("and so on to 45.3.1 — 44 of them",
    "and so on to 46.3.1 — 45 of them",
    "standoff count")

# E10: the path — Paper 029 entry replaces the closing NEXT block.
rep("NEXT:\nthe next restructuring pass falls due at Paper\n030 or 400 canonical concepts; questions stand\nopen at Q144.",
    load("edit_path29.txt").lstrip("\n"),
    "path append")

# E11: researchers — Pemberton entry + count lines + checks count.
rep("Q143, Q144). (Paper 028.)\n\nTHE COUNT:",
    "Q143, Q144). (Paper 028.)"
    + load("edit_researchers.txt") + "\n\nTHE COUNT:",
    "researchers entries")
rep("THE COUNT: 134 named researchers and three companies — 108\n"
    "across the 28 papers and Fringe F001",
    "THE COUNT: 135 named researchers and three companies — 109\n"
    "across the 29 papers and Fringe F001",
    "researchers count")
rep("36 checks stand run\n"
    "(Papers 006, 007, 008, 009, 010, 011, 012, 013, 014, 015, 016,\n"
    "017, 018, 019, 020, 021, 022, 023, 024, 025, 026, 027 and 028, Studies",
    "37 checks stand run\n"
    "(Papers 006, 007, 008, 009, 010, 011, 012, 013, 014, 015, 016,\n"
    "017, 018, 019, 020, 021, 022, 023, 024, 025, 026, 027, 028 and 029, Studies",
    "checks count")

# E12: foundations door (1.3.1) — the Added-with log.
rep("conormal — and the defined word 1.3.317:\nconormal.",
    "conormal — and the defined word 1.3.317:\nconormal.\n"
    "Added with Paper 029 (2026-11-19): foundations\n"
    "1.3.318-1.3.320 — grammar; parse tree; schema —\n"
    "and the defined word 1.3.321: refinement.",
    "foundations door log")

B.write_text(src, encoding="utf-8")
print(f"builder rewritten: {ORIG_LEN} -> {len(src)} chars")
