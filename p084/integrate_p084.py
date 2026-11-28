#!/usr/bin/env python3
"""Integrate Paper 083 into build_research_phext.py: 17 anchored
edits (each asserted to occur exactly once), then the new chapter's
nine scrolls appended at the SCROLLS tail and the eight new concepts
inserted before the Foundations marker. Mirrors integrate_p083.py.
Single-writer discipline: the builder's sha256 is asserted against
the integrated state before any edit is applied."""
import hashlib, pathlib, subprocess, sys

ROOT = pathlib.Path("/home/hatch/workspace/research-tracker")
P084 = pathlib.Path("/home/hatch/workspace/thirst-quest/p084")
P083 = pathlib.Path("/home/hatch/workspace/thirst-quest/p083")
P082 = pathlib.Path("/home/hatch/workspace/thirst-quest/p082")
BUILDER = ROOT / "build_research_phext.py"
EXPECTED_BUILDER_SHA = "bf7995c95ddc683e52ac74ace79e882464416f9f6ebf2b8ee0cc896e7c12253d"

actual = hashlib.sha256(BUILDER.read_bytes()).hexdigest()
assert actual == EXPECTED_BUILDER_SHA, f"BUILDER DRIFT: {actual} != {EXPECTED_BUILDER_SHA}"
print("builder sha256 verified:", actual)

src = BUILDER.read_text(encoding="utf-8")

def body(name, base):
    return (base / "texts" / name).read_text(encoding="utf-8").strip("\n").strip()

edits = []
# E1 narrative title
a = "# World-model narrative — v96 (after Paper 082, 2026-11-25)"
edits.append(("E1 narrative title", a,
              "# World-model narrative — v97 (after Paper 083, 2026-11-25)"))
# E2 narrative append (anchor: the predecessor's body alone —
# verified to occur exactly once, as the narrative scroll's tail)
a = body("edit_narrative82.txt", P083)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative83.txt", P084)))
# E3 source index append
a = body("edit_srcindex82.txt", P083)
edits.append(("E3 source index", a, a + body("edit_srcindex83.txt", P084)))
# E4 ledger append (entries separated by a single newline)
a = body("edit_ledger82.txt", P083)
edits.append(("E4 ledger", a, a + "\n" + body("edit_ledger83.txt", P084)))
# E5 concept count
a = "CLUSTERS (938 canonical concepts after Paper 082)"
edits.append(("E5 concept count", a,
              "CLUSTERS (946 canonical concepts after Paper 083)"))
# E6 cluster AR append (anchor: the predecessor's AR body, the
# concept map's standing tail for the cluster — the appends to
# this scroll run on from it, as the standing text shows)
a = body("edit_ar82.txt", P083)
edits.append(("E6 cluster AR", a, a + body("edit_ar83.txt", P084)))
# E7 machines append
a = body("edit_machines82.txt", P083)
edits.append(("E7 machines", a, a + "\n\n" + body("edit_machines83.txt", P084)))
# E8 tally replacement: the tally scroll is the last of its area;
# its body spans from its head to the entry's closing triple-quote
marker = "# 1.6.5 — The tally at Paper 082"
i = src.index(marker)
j = src.index('"""', i)
old_tally = src[i:j]
assert old_tally.endswith("awaiting a first\ndrawing.\n"), old_tally[-80:]
edits.append(("E8 tally", old_tally, body("edit_tally83.txt", P084) + "\n"))
# E9 reference-area append (the separator is a single space,
# carried by the appended text, as the standing text shows)
a = body("edit_ref82.txt", P083)
edits.append(("E9 reference area", a, a + " " + body("edit_ref83.txt", P084)))
# E10 standoff count
a = "and so on to 100.3.1 — 99 of them"
edits.append(("E10 standoff count", a, "and so on to 101.3.1 — 100 of them"))
# E11 path entry: replace the standing NEXT block
a = ("\n\nNEXT: the next restructuring\npass falls due at Paper 095 or\n"
     "940 canonical concepts; the\nnext paper is Paper 083;\n"
     "questions stand open at Q370.")
edits.append(("E11 path", a, "\n\n" + body("edit_path83.txt", P084)))
# E12 researchers append
a = body("edit_researchers82.txt", P083)
edits.append(("E12 researchers", a, a + "\n\n" + body("edit_researchers83.txt", P084)))
# E13 researchers count line
a = ("THE COUNT: 477 named researchers and six companies — 448\n"
     "across the 82 papers and Fringe F001; 38 named for the studies")
edits.append(("E13 count line", a,
              "THE COUNT: 477 named researchers and six companies — 449\n"
              "across the 83 papers and Fringe F001; 38 named for the studies"))
# E14 author-checks count
a = "S002 and the long tail of Study S005. 90 checks stand run"
edits.append(("E14 checks count", a,
              "S002 and the long tail of Study S005. 91 checks stand run"))
# E15 author-checks list tail
a = "073, 074, 075, 076, 077, 078, 079, 080, 081 and 082, Studies"
edits.append(("E15 checks list", a,
              "073, 074, 075, 076, 077, 078, 079, 080, 081, 082 and 083, Studies"))
# E16 detection-appendix append (anchor: the predecessor's body
# alone — unique, and verified as the appendix scroll's tail;
# the appendix's entries join with a paragraph break, as the
# standing text shows between the Paper 081 and 082 entries)
a = body("edit_detection82.txt", P083)
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection83.txt", P084)))
# E17 novelty-drawing prepend (the predecessor's drawing pair —
# this pass's drawing prepends before it, the drawing scroll
# running newest-first, as the standing text shows)
a = body("edit_drawing82.txt", P083) + "\n\n" + body("edit_drawing81.txt", P082)
edits.append(("E17 drawing", a, body("edit_drawing83.txt", P084) + "\n\n" + a))

for name, old, new in edits:
    n = src.count(old)
    assert n == 1, f"{name}: anchor occurs {n} times (need exactly 1)"
    src = src.replace(old, new, 1)
    print(f"{name}: applied")

# Concepts insert before the Foundations marker
marker = '    ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(
    f'    ("scroll", """{body(f"c{n}.txt", P084)}"""),\n'
    for n in (939, 940, 941, 942, 943, 944, 945, 946))
src = src.replace(marker, concepts + marker, 1)
print("concepts inserted: 1.2.939-1.2.946")

# Chapter insert at the SCROLLS tail: the anchor consumes the
# list terminator — the predecessor's body is the last entry,
# followed by its closing quotes and the list's closing bracket
# (verified first-hand at this pass; a splice that leaves the
# terminator standing doubles it and breaks the file).
anchor = body("ch100_31.txt", P083)
old_tail = anchor + '"""),\n]'
assert src.count(old_tail) == 1
chapter = anchor
for kind, name in (("chapter", "ch101_11.txt"), ("scroll", "ch101_12.txt"),
                   ("scroll", "ch101_13.txt"), ("scroll", "ch101_14.txt"),
                   ("scroll", "ch101_15.txt"), ("scroll", "ch101_16.txt"),
                   ("section", "ch101_21.txt"), ("scroll", "ch101_22.txt"),
                   ("section", "ch101_31.txt")):
    chapter += f'"""),\n    ("{kind}", """{body(name, P084)}'
chapter += '"""),\n]'
src = src.replace(old_tail, chapter, 1)
print("chapter 101 appended at the SCROLLS tail")

BUILDER.write_text(src, encoding="utf-8")
print("builder updated;", len(src), "chars")
r = subprocess.run([sys.executable, "build_research_phext.py"], cwd=ROOT,
                   capture_output=True, text=True)
print(r.stdout.strip())
print(r.stderr.strip()[-500:] if r.stderr else "")
sys.exit(r.returncode)
