#!/usr/bin/env python3
"""Apply the Paper 027 filing to build_research_phext.py's SCROLLS.

Phase A (the filing proper). Phase B (registry-driven: Section 4
drawing paragraph, detection-list entry) runs after the registry
extraction, in integrate_p027_phaseb.py. Every edit is anchored on
a string asserted to occur exactly once in the builder source as
it stands before this script runs. New scroll texts live in
~/workspace/thirst-quest/p027/texts/. The builder itself is run
separately afterwards.
"""
import pathlib
import sys

B = pathlib.Path.home() / "workspace/research-tracker/build_research_phext.py"
T = pathlib.Path.home() / "workspace/thirst-quest/p027/texts"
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
# 1. Twelve concepts (1.2.370-1.2.381) before the Section 3 door tuple.
concepts = "".join(tup("scroll", load(f"c{n}.txt")) for n in range(370, 382))
rep('    ("section", """# Foundations — the level-zero layer (charter rule 9)',
    concepts + '    ("section", """# Foundations — the level-zero layer (charter rule 9)',
    "insert concepts")

# 2. Four foundations (1.3.309-1.3.312) and one word (1.3.313) after 1.3.308.
s3 = "".join(tup("scroll", load(f"f{n}.txt")) for n in range(309, 313))
s3 += tup("scroll", load("w313.txt"))
rep('Source: Paper 026."""),\n    ("section", """# The epistemic registry',
    'Source: Paper 026."""),\n' + s3 + '    ("section", """# The epistemic registry',
    "insert foundations")

# 3. Chapter 44 tuples at the end of SCROLLS.
ch = tup("chapter", load("ch44_11.txt"))
for f in ("ch44_12", "ch44_13", "ch44_14", "ch44_15", "ch44_16"):
    ch += tup("scroll", load(f + ".txt"))
ch += tup("section", load("ch44_21.txt"))
ch += tup("scroll", load("ch44_22.txt"))
ch += tup("section", load("ch44_31.txt"))
rep('read there as ground."""),\n]',
    'read there as ground."""),\n' + ch + ']',
    "append chapter 44")

# ------------------------------------------------------------- in-place
# E1+E2: narrative v40 + closing paragraph; index line for the narrative.
rep("# World-model narrative — v39 (after Paper 026, 2026-11-18)",
    "# World-model narrative — v40 (after Paper 027, 2026-11-19)",
    "narrative title")
rep("script, standing in its chapter.",
    "script, standing in its chapter."
    + load("edit_narrative.txt"),
    "narrative append")
rep("World-model narrative v39: Emise's one-story synthesis of Papers 001-026",
    "World-model narrative v40: Emise's one-story synthesis of Papers 001-027",
    "narrative index line")

# E3: source index entry.
rep("  Chapter: 1.1.1/1.1.1/43.1.x (synthesis at 43.2.x)",
    "  Chapter: 1.1.1/1.1.1/43.1.x (synthesis at 43.2.x)"
    + load("edit_source_index.txt"),
    "source index append")

# E4: ledger weighing.
rep("seventh slot and the\nfifth scored.",
    "seventh slot and the\nfifth scored."
    + load("edit_ledger.txt"),
    "ledger append")

# E5+E6+E7: concept map — header, Pass #19 log entry, cluster AJ addendum.
rep("CLUSTERS (369 canonical concepts after Paper 026)",
    "CLUSTERS (381 canonical concepts after Paper 027)",
    "map header")
rep("Next pass due at Paper 030 or 380 canonical concepts,\nor on overlap revealed by a delta.",
    "Next pass due at Paper 030 or 380 canonical concepts,\nor on overlap revealed by a delta.\n"
    + load("edit_pass19.txt"),
    "pass 19 log")
rep("foundations 1.3.291-1.3.302; defined word 1.3.303.",
    "foundations 1.3.291-1.3.302; defined word 1.3.303."
    + load("edit_cluster_aj.txt"),
    "cluster AJ addendum")

# E8: machines area — Chapter 44 block after Chapter 43's.
rep("proposal's indicator. Home: 43.1.3. [stated]\n\nSWEPT, NO MACHINE FOUND",
    "proposal's indicator. Home: 43.1.3. [stated]"
    + load("edit_machines44.txt") + "\n\nSWEPT, NO MACHINE FOUND",
    "machines chapter 44")

# E9: statements area — the running tally.
rep("and the quota\nguard (43.1.3).\n\"\"\"),",
    "and the quota\nguard (43.1.3)." + load("edit_machines_tally.txt") + '\n"""),',
    "machines tally")

# E10: reference area — Paper 027 sentence + standoff count.
rep("(1.3.308).\nPaper 023 coined five:",
    "(1.3.308)." + load("edit_ref27.txt") + "\nPaper 023 coined five:",
    "reference paper 027")
rep("and so on to 43.3.1 — 42 of them",
    "and so on to 44.3.1 — 43 of them",
    "standoff count")

# E11: the path — Paper 027 entry.
rep("canonical concepts; questions stand open at Q136.",
    "canonical concepts; questions stand open at Q136."
    + load("edit_path27.txt"),
    "path append")

# E12: researchers — Doan entry + count lines + checks count.
rep("questions the filing opens (Q134, Q135, Q136).\n(Paper 026.)\n\nTHE COUNT:",
    "questions the filing opens (Q134, Q135, Q136).\n(Paper 026.)" + load("edit_doan.txt") + "\n\nTHE COUNT:",
    "doan entry")
rep("THE COUNT: 131 named researchers and three companies — 105\n"
    "across the 26 papers and Fringe F001",
    "THE COUNT: 132 named researchers and three companies — 106\n"
    "across the 27 papers and Fringe F001",
    "researchers count")
rep("34 checks stand run\n(Papers 006, 007, 008, 009, 010, 011, 012, 013, 014, 015, 016,\n"
    "017, 018, 019, 020, 021, 022, 023, 024, 025 and 026, Studies",
    "35 checks stand run\n(Papers 006, 007, 008, 009, 010, 011, 012, 013, 014, 015, 016,\n"
    "017, 018, 019, 020, 021, 022, 023, 024, 025, 026 and 027, Studies",
    "checks count")

# E13: foundations door (1.3.1) — the Added-with log.
rep("curve; stopping time. No defined word coined.",
    "curve; stopping time. No defined word coined.\n"
    "Added with Paper 027 (2026-11-19): foundations\n"
    "1.3.309-1.3.312 — mean curvature and the second\n"
    "fundamental form; smooth submanifold; retraction\n"
    "and homotopy; convex function — and the defined\n"
    "word 1.3.313: link.",
    "foundations door log")

B.write_text(src, encoding="utf-8")
print(f"builder rewritten: {ORIG_LEN} -> {len(src)} chars")
