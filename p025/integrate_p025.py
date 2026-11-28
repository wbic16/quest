#!/usr/bin/env python3
"""Apply the Paper 025 filing to build_research_phext.py's SCROLLS.

Every edit is anchored on a string asserted to occur exactly once in the
builder source (as it stands before this script runs). New scroll texts
live in ~/workspace/thirst-quest/p025/texts/. The builder itself is run
separately afterwards.
"""
import pathlib
import sys

B = pathlib.Path.home() / "workspace/research-tracker/build_research_phext.py"
T = pathlib.Path.home() / "workspace/thirst-quest/p025/texts"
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
# 1. Sixteen concepts (1.2.344-1.2.359) before the Section 3 door tuple.
concepts = "".join(tup("scroll", load(f"c{n}.txt")) for n in range(344, 360))
rep('    ("section", """# Foundations — the level-zero layer (charter rule 9)',
    concepts + '    ("section", """# Foundations — the level-zero layer (charter rule 9)',
    "insert concepts")

# 2. Twelve foundations + one defined word (1.3.291-1.3.303) after 1.3.290.
s3 = "".join(tup("scroll", load(f"f{n}.txt")) for n in range(291, 303))
s3 += tup("scroll", load("w303.txt"))
rep('Source: Paper 024."""),\n    ("section", """# The epistemic registry',
    'Source: Paper 024."""),\n' + s3 + '    ("section", """# The epistemic registry',
    "insert foundations")

# 3. Chapter 42 tuples at the end of SCROLLS.
ch = tup("chapter", load("ch42_11.txt"))
for f in ("ch42_12", "ch42_13", "ch42_14", "ch42_15", "ch42_16"):
    ch += tup("scroll", load(f + ".txt"))
ch += tup("section", load("ch42_21.txt"))
ch += tup("scroll", load("ch42_22.txt"))
ch += tup("section", load("ch42_31.txt"))
rep('read here as ground.\n"""),\n]', 'read here as ground.\n"""),\n' + ch + ']',
    "append chapter 42")

# ------------------------------------------------------------- in-place
# E1+E2: narrative v38 + closing paragraph.
rep("# World-model narrative — v37 (after Paper 024, 2026-11-17)",
    "# World-model narrative — v38 (after Paper 025, 2026-11-17)",
    "narrative title")
rep("and its score stands in its chapter, computed by\nscript.",
    "and its score stands in its chapter, computed by\nscript."
    + load("edit_narrative.txt"),
    "narrative append")

# E3: source index entry.
rep("  Chapter: 1.1.1/1.1.1/41.1.x (synthesis at 41.2.x)",
    "  Chapter: 1.1.1/1.1.1/41.1.x (synthesis at 41.2.x)"
    + load("edit_source_index.txt"),
    "source index append")

# E4: ledger weighing.
rep("of which this is the fifth slot and the\nfourth scored.",
    "of which this is the fifth slot and the\nfourth scored."
    + load("edit_ledger.txt"),
    "ledger append")

# E5+E6+E7: concept map — header, Pass #18 record, cluster AI addendum.
rep("CLUSTERS (343 canonical concepts after Paper 024)",
    "CLUSTERS (359 canonical concepts after Paper 025)",
    "map header")
rep("canonical concepts, or on overlap revealed by a\ndelta.\n\nAH. THE EVOLVED QUANTIZER",
    "canonical concepts, or on overlap revealed by a\ndelta.\n"
    + load("edit_pass18.txt") + "\n\nAH. THE EVOLVED QUANTIZER",
    "pass 18 record")
rep("foundations 1.3.282-1.3.287; defined words\n1.3.288-1.3.290.",
    "foundations 1.3.282-1.3.287; defined words\n1.3.288-1.3.290."
    + load("edit_cluster_ai.txt"),
    "cluster AI addendum")

# E8: detection list paragraph.
rep("Four scored\npapers is a line, not a verdict; the criteria\n"
    "stand fixed in advance and are judged on the\ntwelve.",
    "Four scored\npapers is a line, not a verdict; the criteria\n"
    "stand fixed in advance and are judged on the\ntwelve."
    + load("edit_detection.txt"),
    "detection append")

# E9: Section 4 prose — the new drawing's counts.
rep("and the rule of thumb, as their source states them.",
    "and the rule of thumb, as their source states them."
    + load("edit_drawing.txt"),
    "drawing append")

# E10: machines area — Chapter 42 block after Chapter 41's.
rep("Home: 41.1.3; concept 1.2.342. [stated — section 6]\n\nSWEPT, NO MACHINE FOUND",
    "Home: 41.1.3; concept 1.2.342. [stated — section 6]\n"
    + load("edit_machines42.txt") + "\n\nSWEPT, NO MACHINE FOUND",
    "machines chapter 42")

# E11: statements area — the running tally.
rep('the deflation solver (41.1.3).\n"""),',
    'the deflation solver (41.1.3).' + load("edit_machines_tally.txt") + '\n"""),',
    "machines tally")

# E12: reference area — Paper 025 sentence + standoff count.
rep("the repair is recorded at Pass #17, 1.1.5.)",
    "the repair is recorded at Pass #17, 1.1.5.)"
    + load("edit_ref25.txt"),
    "reference paper 025")
rep("and so on to 41.3.1 — 40 of them",
    "and so on to 42.3.1 — 41 of them",
    "standoff count")

# E13: the path — Paper 025 entry.
rep("questions stand open at Q129.",
    "questions stand open at Q129." + load("edit_path25.txt"),
    "path append")

# E14: researchers — Zehavi entry + count lines.
rep("(Q127, Q128, Q129).\n(Paper 024.)\n\nTHE COUNT:",
    "(Q127, Q128, Q129).\n(Paper 024.)" + load("edit_zehavi.txt") + "\n\nTHE COUNT:",
    "zehavi entry")
rep("THE COUNT: 129 named researchers and three companies — 103\n"
    "across the 24 papers and Fringe F001",
    "THE COUNT: 130 named researchers and three companies — 104\n"
    "across the 25 papers and Fringe F001",
    "researchers count")
rep("32 checks stand run\n(Papers 006, 007, 008, 009, 010, 011, 012, 013, 014, 015, 016,\n"
    "017, 018, 019, 020, 021, 022, 023 and 024, Studies",
    "33 checks stand run\n(Papers 006, 007, 008, 009, 010, 011, 012, 013, 014, 015, 016,\n"
    "017, 018, 019, 020, 021, 022, 023, 024 and 025, Studies",
    "checks count")

# E15: foundations door (1.3.1) — the Added-with log.
rep("the defined words 1.3.288-1.3.290: decoy, heavy\ncell, deflation.",
    "the defined words 1.3.288-1.3.290: decoy, heavy\ncell, deflation.\n"
    "Added with Paper 025 (2026-11-17): foundations\n"
    "1.3.291-1.3.302 — algebraic curve; rational point;\n"
    "the Galois group; Galois cohomology; p-adic\n"
    "numbers; abelian variety; the Jacobian; the\n"
    "pro-unipotent fundamental group; the Selmer group;\n"
    "the Iwasawa algebra; de Rham cohomology; the Tate\n"
    "module — and the defined word 1.3.303: etale.",
    "foundations door log")

B.write_text(src, encoding="utf-8")
print(f"builder rewritten: {ORIG_LEN} -> {len(src)} chars")
