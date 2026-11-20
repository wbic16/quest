#!/usr/bin/env python3
"""Apply the Paper 030 filing to build_research_phext.py's SCROLLS.

Phase A (the filing proper). Phase B (registry-driven: the Section 4
drawing paragraph in 1.4.1 and the detection-list entry in 1.1.6)
runs after the registry extraction, in integrate_p030_phaseb.py.
Every edit is anchored on a string asserted to occur exactly once in
the builder source as it stands before this script runs. New scroll
texts live in ~/workspace/thirst-quest/p030/texts/. The builder
itself is run separately afterwards. Mirrors integrate_p029.py.
"""
import pathlib
import sys

B = pathlib.Path.home() / "workspace/research-tracker/build_research_phext.py"
T = pathlib.Path.home() / "workspace/thirst-quest/p030/texts"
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
# 1. Fourteen concepts (1.2.405-1.2.418) before the Section 3 door tuple.
concepts = "".join(tup("scroll", load(f"c{n}.txt")) for n in range(405, 419))
rep('    ("section", """# Foundations — the level-zero layer (charter rule 9)',
    concepts + '    ("section", """# Foundations — the level-zero layer (charter rule 9)',
    "insert concepts")

# 2. Four foundations (1.3.322-1.3.325) and one word (1.3.326) after 1.3.321.
s3 = "".join(tup("scroll", load(f"f{n}.txt")) for n in range(322, 326))
s3 += tup("scroll", load("w326.txt"))
rep('Source: Paper 029."""),\n    ("section", """# The epistemic registry',
    'Source: Paper 029."""),\n' + s3 + '    ("section", """# The epistemic registry',
    "insert foundations")

# 3. Chapter 47 tuples at the end of SCROLLS.
ch = tup("chapter", load("ch47_11.txt"))
for f in ("ch47_12", "ch47_13", "ch47_14", "ch47_15", "ch47_16"):
    ch += tup("scroll", load(f + ".txt"))
ch += tup("section", load("ch47_21.txt"))
ch += tup("scroll", load("ch47_22.txt"))
ch += tup("section", load("ch47_31.txt"))
rep('book yet."""),\n]',
    'book yet."""),\n' + ch + ']',
    "append chapter 47")

# ------------------------------------------------------------- in-place
# E1+E2: narrative v43 + closing paragraph.
rep("# World-model narrative — v42 (after Paper 029, 2026-11-19)",
    "# World-model narrative — v43 (after Paper 030, 2026-11-20)",
    "narrative title")
rep("Restructure Pass #20 runs inside the\ntaking-in.",
    "Restructure Pass #20 runs inside the\ntaking-in."
    + load("edit_narrative.txt"),
    "narrative append")

# E3: source index entry.
rep("Chapter:\n1.1.1/1.1.1/46.1.x (synthesis at 46.2.x)",
    "Chapter:\n1.1.1/1.1.1/46.1.x (synthesis at 46.2.x)"
    + load("edit_source_index.txt"),
    "source index append")

# E4: ledger weighing.
rep("(after Paper 029, ~62%, 55-70): 🟩🟩🟩🟩🟩🟩🟨⬜⬜⬜.\n"
    "The bar is ledger bookkeeping, not\ncalibration evidence.",
    "(after Paper 029, ~62%, 55-70): 🟩🟩🟩🟩🟩🟩🟨⬜⬜⬜.\n"
    "The bar is ledger bookkeeping, not\ncalibration evidence."
    + load("edit_ledger.txt"),
    "ledger append")

# E5+E6: concept map — header, cluster AL founding addendum.
rep("CLUSTERS (404 canonical concepts after Paper 029)",
    "CLUSTERS (418 canonical concepts after Paper 030)",
    "map header")
rep("Standoff map for\ncluster AK (1.2.395-1.2.404): foundations\n1.3.318-1.3.320; defined word 1.3.321.",
    "Standoff map for\ncluster AK (1.2.395-1.2.404): foundations\n1.3.318-1.3.320; defined word 1.3.321."
    + load("edit_cluster_al.txt"),
    "cluster AL founding")

# E7: machines area — Chapter 47 block before the swept marker.
rep("\nSWEPT, NO MACHINE FOUND",
    load("edit_machines47.txt") + "\n\nSWEPT, NO MACHINE FOUND",
    "machines chapter 47")

# E8: statements area — the machines tally (end of 1.5.3).
rep("(46.1.3), and the normalisation machine\n(46.1.3).",
    "(46.1.3), and the normalisation machine\n(46.1.3)." + load("edit_machines_tally.txt"),
    "machines tally")

# E9: reference area — Paper 030 sentence + standoff count.
rep("are three: grammar (1.3.318), parse tree\n(1.3.319), and schema (1.3.320).",
    "are three: grammar (1.3.318), parse tree\n(1.3.319), and schema (1.3.320)." + load("edit_ref30.txt"),
    "reference paper 030")
rep("and so on to 46.3.1 — 45 of them",
    "and so on to 47.3.1 — 46 of them",
    "standoff count")

# E10: the path — Paper 030 entry replaces the closing NEXT block.
rep("NEXT: the next restructuring pass\nfalls due at Paper 035 or 420 canonical\nconcepts; questions stand open at Q148.",
    load("edit_path30.txt").lstrip("\n"),
    "path append")

# E11: researchers — Chen and Li entries + count lines + checks count.
rep("Q148). (Paper\n029.)\n\nTHE COUNT:",
    "Q148). (Paper\n029.)"
    + load("edit_researchers.txt") + "\n\nTHE COUNT:",
    "researchers entries")
rep("THE COUNT: 135 named researchers and three companies — 109\n"
    "across the 29 papers and Fringe F001",
    "THE COUNT: 137 named researchers and three companies — 111\n"
    "across the 30 papers and Fringe F001",
    "researchers count")
rep("37 checks stand run\n"
    "(Papers 006, 007, 008, 009, 010, 011, 012, 013, 014, 015, 016,\n"
    "017, 018, 019, 020, 021, 022, 023, 024, 025, 026, 027, 028 and 029, Studies",
    "38 checks stand run\n"
    "(Papers 006, 007, 008, 009, 010, 011, 012, 013, 014, 015, 016,\n"
    "017, 018, 019, 020, 021, 022, 023, 024, 025, 026, 027, 028, 029 and 030, Studies",
    "checks count")

# E12: foundations door (1.3.1) — the Added-with log.
rep("and the defined word 1.3.321: refinement.",
    "and the defined word 1.3.321: refinement.\n"
    "Added with Paper 030 (2026-11-20): foundations\n"
    "1.3.322-1.3.325 — spectrum of an operator;\n"
    "transfer matrix; hyperbolic matrix in\n"
    "SL(2,R); Bernoulli disorder — and the defined\n"
    "word 1.3.326: gap.",
    "foundations door log")

B.write_text(src, encoding="utf-8")
print(f"builder rewritten: {ORIG_LEN} -> {len(src)} chars")
