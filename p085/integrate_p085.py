#!/usr/bin/env python3
"""Integrate Paper 084 into build_research_phext.py: 17 anchored
edits (each asserted to occur exactly once), then the new chapter's
nine scrolls appended at the SCROLLS tail and the seven new concepts
inserted before the Foundations marker. Mirrors integrate_p084.py.
Single-writer discipline: the builder's sha256 is asserted against
the integrated state before any edit is applied."""
import hashlib, pathlib, subprocess, sys

ROOT = pathlib.Path("/home/hatch/workspace/research-tracker")
P085 = pathlib.Path("/home/hatch/workspace/thirst-quest/p085")
P084 = pathlib.Path("/home/hatch/workspace/thirst-quest/p084")
P083 = pathlib.Path("/home/hatch/workspace/thirst-quest/p083")
BUILDER = ROOT / "build_research_phext.py"
EXPECTED_BUILDER_SHA = "d30bf7f5ba2629b03fb74b31f3cddfee216f1aedbd4cb3f172e8df53ee356e6e"

actual = hashlib.sha256(BUILDER.read_bytes()).hexdigest()
assert actual == EXPECTED_BUILDER_SHA, f"BUILDER DRIFT: {actual} != {EXPECTED_BUILDER_SHA}"
print("builder sha256 verified:", actual)

src = BUILDER.read_text(encoding="utf-8")

def body(name, base):
    return (base / "texts" / name).read_text(encoding="utf-8").strip("\n").strip()

edits = []
# E1 narrative title
a = "# World-model narrative — v97 (after Paper 083, 2026-11-25)"
edits.append(("E1 narrative title", a,
              "# World-model narrative — v98 (after Paper 084, 2026-11-25)"))
# E2 narrative append (anchor: the predecessor's body alone —
# verified to occur exactly once, as the narrative scroll's tail)
a = body("edit_narrative83.txt", P084)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative84.txt", P085)))
# E3 source index append
a = body("edit_srcindex83.txt", P084)
edits.append(("E3 source index", a, a + body("edit_srcindex84.txt", P085)))
# E4 ledger append (entries separated by a single newline)
a = body("edit_ledger83.txt", P084)
edits.append(("E4 ledger", a, a + "\n" + body("edit_ledger84.txt", P085)))
# E5 concept count
a = "CLUSTERS (946 canonical concepts after Paper 083)"
edits.append(("E5 concept count", a,
              "CLUSTERS (953 canonical concepts after Paper 084)"))
# E6 cluster AR append (anchor: the predecessor's AR body, the
# concept map's standing tail for the cluster — the appends to
# this scroll run on from it, as the standing text shows)
a = body("edit_ar83.txt", P084)
edits.append(("E6 cluster AR", a, a + body("edit_ar84.txt", P085)))
# E7 machines append
a = body("edit_machines83.txt", P084)
edits.append(("E7 machines", a, a + "\n\n" + body("edit_machines84.txt", P085)))
# E8 tally replacement: the tally scroll is the last of its area;
# its body spans from its head to the entry's closing triple-quote
marker = "# 1.6.5 — The tally at Paper 083"
i = src.index(marker)
j = src.index('"""', i)
old_tally = src[i:j]
assert old_tally.endswith("awaiting a first drawing\nof the new shape.\n"), old_tally[-80:]
edits.append(("E8 tally", old_tally, body("edit_tally84.txt", P085) + "\n"))
# E9 reference-area append (the separator is a single space,
# carried by the appended text, as the standing text shows)
a = body("edit_ref83.txt", P084)
edits.append(("E9 reference area", a, a + " " + body("edit_ref84.txt", P085)))
# E10 standoff count
a = "and so on to 101.3.1 — 100 of them"
edits.append(("E10 standoff count", a, "and so on to 102.3.1 — 101 of them"))
# E11 path entry: replace the standing NEXT block
a = ("\n\nNEXT: the next restructuring\npass falls due at Paper 100 or\n"
     "960 canonical concepts; the next\npaper is Paper 084; questions\n"
     "stand open at Q375.")
edits.append(("E11 path", a, "\n\n" + body("edit_path84.txt", P085)))
# E12 researchers append
a = body("edit_researchers83.txt", P084)
edits.append(("E12 researchers", a, a + "\n\n" + body("edit_researchers84.txt", P085)))
# E13 researchers count line
a = ("THE COUNT: 477 named researchers and six companies — 449\n"
     "across the 83 papers and Fringe F001; 38 named for the studies")
edits.append(("E13 count line", a,
              "THE COUNT: 479 named researchers and six companies — 451\n"
              "across the 84 papers and Fringe F001; 38 named for the studies"))
# E14 author-checks count
a = "S002 and the long tail of Study S005. 91 checks stand run"
edits.append(("E14 checks count", a,
              "S002 and the long tail of Study S005. 92 checks stand run"))
# E15 author-checks list tail
a = "073, 074, 075, 076, 077, 078, 079, 080, 081, 082 and 083, Studies"
edits.append(("E15 checks list", a,
              "073, 074, 075, 076, 077, 078, 079, 080, 081, 082, 083 and 084, Studies"))
# E16 detection-appendix append (anchor: the predecessor's body
# alone — unique, and verified as the appendix scroll's tail;
# the appendix's entries join with a paragraph break, as the
# standing text shows between the Paper 082 and 083 entries)
a = body("edit_detection83.txt", P084)
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection84.txt", P085)))
# E17 novelty-drawing prepend (the predecessor's drawing pair —
# this pass's drawing prepends before it, the drawing scroll
# running newest-first, as the standing text shows)
a = body("edit_drawing83.txt", P084) + "\n\n" + body("edit_drawing82.txt", P083)
edits.append(("E17 drawing", a, body("edit_drawing84.txt", P085) + "\n\n" + a))

for name, old, new in edits:
    n = src.count(old)
    assert n == 1, f"{name}: anchor occurs {n} times (need exactly 1)"
    src = src.replace(old, new, 1)
    print(f"{name}: applied")

# Concepts insert before the Foundations marker
marker = '    ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(
    f'    ("scroll", """{body(f"c{n}.txt", P085)}"""),\n'
    for n in (947, 948, 949, 950, 951, 952, 953))
src = src.replace(marker, concepts + marker, 1)
print("concepts inserted: 1.2.947-1.2.953")

# Chapter insert at the SCROLLS tail: the anchor consumes the
# list terminator — the predecessor's body is the last entry,
# followed by its closing quotes and the list's closing bracket
# (verified first-hand at this pass; a splice that leaves the
# terminator standing doubles it and breaks the file).
anchor = body("ch101_31.txt", P084)
old_tail = anchor + '"""),\n]'
assert src.count(old_tail) == 1
chapter = anchor
for kind, name in (("chapter", "ch102_11.txt"), ("scroll", "ch102_12.txt"),
                   ("scroll", "ch102_13.txt"), ("scroll", "ch102_14.txt"),
                   ("scroll", "ch102_15.txt"), ("scroll", "ch102_16.txt"),
                   ("section", "ch102_21.txt"), ("scroll", "ch102_22.txt"),
                   ("section", "ch102_31.txt")):
    chapter += f'"""),\n    ("{kind}", """{body(name, P085)}'
chapter += '"""),\n]'
src = src.replace(old_tail, chapter, 1)
print("chapter 102 appended at the SCROLLS tail")

BUILDER.write_text(src, encoding="utf-8")
print("builder updated;", len(src), "chars")
r = subprocess.run([sys.executable, "build_research_phext.py"], cwd=ROOT,
                   capture_output=True, text=True)
print(r.stdout.strip())
print(r.stderr.strip()[-500:] if r.stderr else "")
sys.exit(r.returncode)
