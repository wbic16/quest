#!/usr/bin/env python3
"""Apply the Paper 028 filing to build_research_phext.py's SCROLLS.

Phase A (the filing proper). Phase B (registry-driven: Section 4
drawing paragraph, detection-list entry) runs after the registry
extraction, in integrate_p028_phaseb.py. Every edit is anchored on
a string asserted to occur exactly once in the builder source as
it stands before this script runs. New scroll texts live in
~/workspace/thirst-quest/p028/texts/. The builder itself is run
separately afterwards.
"""
import pathlib
import sys

B = pathlib.Path.home() / "workspace/research-tracker/build_research_phext.py"
T = pathlib.Path.home() / "workspace/thirst-quest/p028/texts"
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
# 1. Thirteen concepts (1.2.382-1.2.394) before the Section 3 door tuple.
concepts = "".join(tup("scroll", load(f"c{n}.txt")) for n in range(382, 395))
rep('    ("section", """# Foundations — the level-zero layer (charter rule 9)',
    concepts + '    ("section", """# Foundations — the level-zero layer (charter rule 9)',
    "insert concepts")

# 2. Three foundations (1.3.314-1.3.316) and one word (1.3.317) after 1.3.313.
s3 = "".join(tup("scroll", load(f"f{n}.txt")) for n in range(314, 317))
s3 += tup("scroll", load("w317.txt"))
rep('Source: Paper 027."""),\n    ("section", """# The epistemic registry',
    'Source: Paper 027."""),\n' + s3 + '    ("section", """# The epistemic registry',
    "insert foundations")

# 3. Chapter 45 tuples at the end of SCROLLS.
ch = tup("chapter", load("ch45_11.txt"))
for f in ("ch45_12", "ch45_13", "ch45_14", "ch45_15", "ch45_16"):
    ch += tup("scroll", load(f + ".txt"))
ch += tup("section", load("ch45_21.txt"))
ch += tup("scroll", load("ch45_22.txt"))
ch += tup("section", load("ch45_31.txt"))
rep('else in the book yet."""),\n]',
    'else in the book yet."""),\n' + ch + ']',
    "append chapter 45")

# ------------------------------------------------------------- in-place
# E1+E2: narrative v41 + closing paragraph; index line for the narrative.
rep("# World-model narrative — v40 (after Paper 027, 2026-11-19)",
    "# World-model narrative — v41 (after Paper 028, 2026-11-19)",
    "narrative title")
rep("posts: no seal stands for it, and no score is\nentered.",
    "posts: no seal stands for it, and no score is\nentered."
    + load("edit_narrative.txt"),
    "narrative append")
rep("World-model narrative v40: Emise's one-story synthesis of Papers 001-027",
    "World-model narrative v41: Emise's one-story synthesis of Papers 001-028",
    "narrative index line")

# E3: source index entry.
rep("  Chapter: 1.1.1/1.1.1/44.1.x (synthesis at 44.2.x)",
    "  Chapter: 1.1.1/1.1.1/44.1.x (synthesis at 44.2.x)"
    + load("edit_source_index.txt"),
    "source index append")

# E4: ledger weighing.
rep("carry no seal and no score (022, 025, 027).",
    "carry no seal and no score (022, 025, 027)."
    + load("edit_ledger.txt"),
    "ledger append")

# E5+E6: concept map — header, cluster AJ extension addendum.
rep("CLUSTERS (381 canonical concepts after Paper 027)",
    "CLUSTERS (394 canonical concepts after Paper 028)",
    "map header")
rep("foundations 1.3.309-1.3.312; defined word 1.3.313.",
    "foundations 1.3.309-1.3.312; defined word 1.3.313."
    + load("edit_cluster_aj.txt"),
    "cluster AJ extension")

# E7: machines area — Chapter 45 block before the swept marker.
rep("\nSWEPT, NO MACHINE FOUND",
    load("edit_machines45.txt") + "\n\nSWEPT, NO MACHINE FOUND",
    "machines chapter 45")

# E8: statements area — the running tally (end of 1.5.3).
rep("retraction homotopy Psi (44.1.3), and the\n"
    "compactness-contradiction loop of Step 1 (44.1.3),\n"
    "inferred.",
    "retraction homotopy Psi (44.1.3), and the\n"
    "compactness-contradiction loop of Step 1 (44.1.3),\n"
    "inferred." + load("edit_machines_tally.txt"),
    "machines tally")

# E9: reference area — Paper 028 sentence + standoff count.
rep("and the convex function\n(1.3.312).",
    "and the convex function\n(1.3.312)." + load("edit_ref28.txt"),
    "reference paper 028")
rep("and so on to 44.3.1 — 43 of them",
    "and so on to 45.3.1 — 44 of them",
    "standoff count")

# E10: the path — Paper 028 entry replaces the closing NEXT block.
rep("NEXT: the next restructuring pass falls\ndue at Paper 030 or 400 canonical concepts;\nquestions stand open at Q140.",
    load("edit_path28.txt").lstrip("\n"),
    "path append")

# E11: researchers — Nguyen + Vogiatzi entries + count lines + checks count.
rep("questions the filing opens (Q137, Q138, Q139, Q140).\n(Paper 027.)\n\nTHE COUNT:",
    "questions the filing opens (Q137, Q138, Q139, Q140).\n(Paper 027.)"
    + load("edit_researchers.txt") + "\n\nTHE COUNT:",
    "researchers entries")
rep("THE COUNT: 132 named researchers and three companies — 106\n"
    "across the 27 papers and Fringe F001",
    "THE COUNT: 134 named researchers and three companies — 108\n"
    "across the 28 papers and Fringe F001",
    "researchers count")
rep("35 checks stand run\n"
    "(Papers 006, 007, 008, 009, 010, 011, 012, 013, 014, 015, 016,\n"
    "017, 018, 019, 020, 021, 022, 023, 024, 025, 026 and 027, Studies",
    "36 checks stand run\n"
    "(Papers 006, 007, 008, 009, 010, 011, 012, 013, 014, 015, 016,\n"
    "017, 018, 019, 020, 021, 022, 023, 024, 025, 026, 027 and 028, Studies",
    "checks count")

# E12: foundations door (1.3.1) — the Added-with log.
rep("word 1.3.313: link.",
    "word 1.3.313: link.\n"
    "Added with Paper 028 (2026-11-19): foundations\n"
    "1.3.314-1.3.316 — mean curvature flow; the\n"
    "principal normal and the split of the second\n"
    "fundamental form; free boundary and the\n"
    "conormal — and the defined word 1.3.317:\n"
    "conormal.",
    "foundations door log")

B.write_text(src, encoding="utf-8")
print(f"builder rewritten: {ORIG_LEN} -> {len(src)} chars")
