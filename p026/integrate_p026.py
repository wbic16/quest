#!/usr/bin/env python3
"""Apply the Paper 026 filing to build_research_phext.py's SCROLLS.

Phase A (the filing proper). Phase B (registry-driven: Section 4
drawing paragraph, detection-list figures) runs after scoring, in
integrate_p026_phaseb.py. Every edit is anchored on a string asserted
to occur exactly once in the builder source as it stands before this
script runs. New scroll texts live in
~/workspace/thirst-quest/p026/texts/. The builder itself is run
separately afterwards.
"""
import pathlib
import sys

B = pathlib.Path.home() / "workspace/research-tracker/build_research_phext.py"
T = pathlib.Path.home() / "workspace/thirst-quest/p026/texts"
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
# 1. Ten concepts (1.2.360-1.2.369) before the Section 3 door tuple.
concepts = "".join(tup("scroll", load(f"c{n}.txt")) for n in range(360, 370))
rep('    ("section", """# Foundations — the level-zero layer (charter rule 9)',
    concepts + '    ("section", """# Foundations — the level-zero layer (charter rule 9)',
    "insert concepts")

# 2. Five foundations (1.3.304-1.3.308) after 1.3.303.
s3 = "".join(tup("scroll", load(f"f{n}.txt")) for n in range(304, 309))
rep('Source: Paper 025."""),\n    ("section", """# The epistemic registry',
    'Source: Paper 025."""),\n' + s3 + '    ("section", """# The epistemic registry',
    "insert foundations")

# 3. Chapter 43 tuples at the end of SCROLLS.
ch = tup("chapter", load("ch43_11.txt"))
for f in ("ch43_12", "ch43_13", "ch43_14", "ch43_15", "ch43_16"):
    ch += tup("scroll", load(f + ".txt"))
ch += tup("section", load("ch43_21.txt"))
ch += tup("scroll", load("ch43_22.txt"))
ch += tup("section", load("ch43_31.txt"))
rep('ground, each priced as shape at 42.1.5."""),\n]',
    'ground, each priced as shape at 42.1.5."""),\n' + ch + ']',
    "append chapter 43")

# ------------------------------------------------------------- in-place
# E1+E2: narrative v39 + closing paragraph; index line for the narrative.
rep("# World-model narrative — v38 (after Paper 025, 2026-11-17)",
    "# World-model narrative — v39 (after Paper 026, 2026-11-18)",
    "narrative title")
rep("and the narrative carries it as the paper's word.",
    "and the narrative carries it as the paper's word."
    + load("edit_narrative.txt"),
    "narrative append")
rep("World-model narrative v38: Emise's one-story synthesis of Papers 001-025",
    "World-model narrative v39: Emise's one-story synthesis of Papers 001-026",
    "narrative index line")

# E3: source index entry.
rep("  Chapter: 1.1.1/1.1.1/42.1.x (synthesis at 42.2.x)",
    "  Chapter: 1.1.1/1.1.1/42.1.x (synthesis at 42.2.x)"
    + load("edit_source_index.txt"),
    "source index append")

# E4: ledger weighing.
rep("posted by Will; no seal stands for it and no score is\nentered.",
    "posted by Will; no seal stands for it and no score is\nentered."
    + load("edit_ledger.txt"),
    "ledger append")

# E5+E6: concept map — header, cluster O online extension addendum.
rep("CLUSTERS (359 canonical concepts after Paper 025)",
    "CLUSTERS (369 canonical concepts after Paper 026)",
    "map header")
rep("foundations 1.3.282-1.3.287; defined words\n1.3.288-1.3.290.",
    "foundations 1.3.282-1.3.287; defined words\n1.3.288-1.3.290."
    + load("edit_cluster_o.txt"),
    "cluster O addendum")

# E7: machines area — Chapter 43 block after Chapter 42's.
rep("house's. Home: 42.1.3. [inferred]\n\nSWEPT, NO MACHINE FOUND",
    "house's. Home: 42.1.3. [inferred]"
    + load("edit_machines43.txt") + "\n\nSWEPT, NO MACHINE FOUND",
    "machines chapter 43")

# E8: statements area — the running tally.
rep('(42.1.3), inferred.\n"""),',
    '(42.1.3), inferred.' + load("edit_machines_tally.txt") + '\n"""),',
    "machines tally")

# E9: reference area — Paper 026 sentence + standoff count.
rep("(1.3.302).\nPaper 023 coined five:",
    "(1.3.302)." + load("edit_ref26.txt") + "\nPaper 023 coined five:",
    "reference paper 026")
rep("and so on to 42.3.1 — 41 of them",
    "and so on to 43.3.1 — 42 of them",
    "standoff count")

# E10: the path — Paper 026 entry.
rep("canonical concepts; questions stand open at Q133.",
    "canonical concepts; questions stand open at Q133."
    + load("edit_path26.txt"),
    "path append")

# E11: researchers — Liu entry + count lines.
rep("(Q130, Q131, Q132, Q133). (Paper\n025.)\n\nTHE COUNT:",
    "(Q130, Q131, Q132, Q133). (Paper\n025.)" + load("edit_liu.txt") + "\n\nTHE COUNT:",
    "liu entry")
rep("THE COUNT: 130 named researchers and three companies — 104\n"
    "across the 25 papers and Fringe F001",
    "THE COUNT: 131 named researchers and three companies — 105\n"
    "across the 26 papers and Fringe F001",
    "researchers count")
rep("33 checks stand run\n(Papers 006, 007, 008, 009, 010, 011, 012, 013, 014, 015, 016,\n"
    "017, 018, 019, 020, 021, 022, 023, 024 and 025, Studies",
    "34 checks stand run\n(Papers 006, 007, 008, 009, 010, 011, 012, 013, 014, 015, 016,\n"
    "017, 018, 019, 020, 021, 022, 023, 024, 025 and 026, Studies",
    "checks count")

# E12: foundations door (1.3.1) — the Added-with log.
rep("module — and the defined word 1.3.303: etale.",
    "module — and the defined word 1.3.303: etale.\n"
    "Added with Paper 026 (2026-11-18): foundations\n"
    "1.3.304-1.3.308 — nonconformity score; prediction\n"
    "set; insertion rank; supporting line of a convex\n"
    "curve; stopping time. No defined word coined.",
    "foundations door log")

B.write_text(src, encoding="utf-8")
print(f"builder rewritten: {ORIG_LEN} -> {len(src)} chars")
