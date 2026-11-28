#!/usr/bin/env python3
"""Integrate Paper 081 into build_research_phext.py: 17 anchored
edits (each asserted to occur exactly once), then the new chapter's
nine scrolls appended at the SCROLLS tail and the four new concepts
inserted before the Foundations marker. Mirrors integrate_p080.py.
Single-writer discipline: the builder's sha256 is asserted against
the integrated state before any edit is applied."""
import hashlib, pathlib, subprocess, sys

ROOT = pathlib.Path("/home/hatch/workspace/research-tracker")
P082 = pathlib.Path("/home/hatch/workspace/thirst-quest/p082")
P080 = pathlib.Path("/home/hatch/workspace/thirst-quest/p080")
P079 = pathlib.Path("/home/hatch/workspace/thirst-quest/p079")
BUILDER = ROOT / "build_research_phext.py"
EXPECTED_BUILDER_SHA = "f61e7da14515a59e9cbaf5bfb12833c11f401510914229a9897aee6be89c0cf7"

actual = hashlib.sha256(BUILDER.read_bytes()).hexdigest()
assert actual == EXPECTED_BUILDER_SHA, f"BUILDER DRIFT: {actual} != {EXPECTED_BUILDER_SHA}"
print("builder sha256 verified:", actual)

src = BUILDER.read_text(encoding="utf-8")

def body(name, base):
    return (base / "texts" / name).read_text(encoding="utf-8").strip("\n").strip()

edits = []
# E1 narrative title
a = "# World-model narrative — v94 (after Paper 080, 2026-11-25)"
edits.append(("E1 narrative title", a,
              "# World-model narrative — v95 (after Paper 081, 2026-11-25)"))
# E2 narrative append (anchor: the predecessor's body alone —
# verified to occur exactly once, as the narrative scroll's tail)
a = body("edit_narrative80.txt", P080)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative81.txt", P082)))
# E3 source index append
a = body("edit_srcindex80.txt", P080)
edits.append(("E3 source index", a, a + body("edit_srcindex81.txt", P082)))
# E4 ledger append (entries separated by a single newline)
a = body("edit_ledger80.txt", P080)
edits.append(("E4 ledger", a, a + "\n" + body("edit_ledger81.txt", P082)))
# E5 concept count
a = "CLUSTERS (926 canonical concepts after Paper 080)"
edits.append(("E5 concept count", a,
              "CLUSTERS (930 canonical concepts after Paper 081)"))
# E6 cluster AS append
a = ("Standoff map for cluster AS\n(1.2.509-1.2.522): foundations\n"
     "1.3.361-1.3.363, defined word 1.3.364.")
a = a + body("edit_as80.txt", P080)
edits.append(("E6 cluster AS", a, a + body("edit_as81.txt", P082)))
# E7 machines append
a = body("edit_machines80.txt", P080)
edits.append(("E7 machines", a, a + "\n\n" + body("edit_machines81.txt", P082)))
# E8 tally replacement: the tally scroll is the last of its area;
# its body spans from its head to the entry's closing triple-quote
# (verified first-hand at this pass: no 1.6.6 head stands anywhere
# in the builder or the built phext).
marker = "# 1.6.5 — The tally at Paper 080"
i = src.index(marker)
j = src.index('"""', i)
old_tally = src[i:j]
assert old_tally.endswith("awaiting a first drawing.\n"), old_tally[-80:]
edits.append(("E8 tally", old_tally, body("edit_tally81.txt", P082) + "\n"))
# E9 reference-area append (the separator is a single space,
# carried by the appended text, as the standing text shows)
a = body("edit_ref80.txt", P080)
edits.append(("E9 reference area", a, a + " " + body("edit_ref81.txt", P082)))
# E10 standoff count
a = "and so on to 98.3.1 — 97 of them"
edits.append(("E10 standoff count", a, "and so on to 99.3.1 — 98 of them"))
# E11 path entry: replace the standing NEXT block
a = ("\n\nNEXT: the next restructuring\npass falls due at Paper 095 or\n"
     "940 canonical concepts; the\nnext paper is Paper 081;\n"
     "questions stand open at Q361.")
edits.append(("E11 path", a, "\n\n" + body("edit_path81.txt", P082)))
# E12 researchers append
a = body("edit_researchers80.txt", P080)
edits.append(("E12 researchers", a, a + "\n\n" + body("edit_researchers81.txt", P082)))
# E13 researchers count line
a = ("THE COUNT: 473 named researchers and six companies — 443\n"
     "across the 80 papers and Fringe F001; 38 named for the studies")
edits.append(("E13 count line", a,
              "THE COUNT: 474 named researchers and six companies — 444\n"
              "across the 81 papers and Fringe F001; 38 named for the studies"))
# E14 author-checks count
a = "S002 and the long tail of Study S005. 88 checks stand run"
edits.append(("E14 checks count", a,
              "S002 and the long tail of Study S005. 89 checks stand run"))
# E15 author-checks list tail
a = "073, 074, 075, 076, 077, 078, 079 and 080, Studies"
edits.append(("E15 checks list", a,
              "073, 074, 075, 076, 077, 078, 079, 080 and 081, Studies"))
# E16 detection-appendix append (anchor: the predecessor's body
# alone — unique, and verified as the appendix scroll's tail;
# the appendix's entries join with a paragraph break, as the
# standing text shows between the Paper 079 and 080 entries)
a = body("edit_detection80.txt", P080)
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection81.txt", P082)))
# E17 novelty-drawing prepend (the drawing body occurs twice —
# in 1.5.6 and in the tally; the 1.5.6 occurrence is the one
# followed by the predecessor's drawing, and that pair is unique)
a = body("edit_drawing80.txt", P080) + "\n\n" + body("edit_drawing79.txt", P079)
edits.append(("E17 drawing", a, body("edit_drawing81.txt", P082) + "\n\n" + a))

for name, old, new in edits:
    n = src.count(old)
    assert n == 1, f"{name}: anchor occurs {n} times (need exactly 1)"
    src = src.replace(old, new, 1)
    print(f"{name}: applied")

# Concepts insert before the Foundations marker
marker = '    ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(
    f'    ("scroll", """{body(f"c{n}.txt", P082)}"""),\n'
    for n in (927, 928, 929, 930))
src = src.replace(marker, concepts + marker, 1)
print("concepts inserted: 1.2.927-1.2.930")

# Chapter insert at the SCROLLS tail: the anchor consumes the
# list terminator — the predecessor's body is the last entry,
# followed by its closing quotes and the list's closing bracket
# (verified first-hand at this pass; a splice that leaves the
# terminator standing doubles it and breaks the file).
anchor = body("ch98_31.txt", P080)
old_tail = anchor + '"""),\n]'
assert src.count(old_tail) == 1
chapter = anchor
for kind, name in (("chapter", "ch99_11.txt"), ("scroll", "ch99_12.txt"),
                   ("scroll", "ch99_13.txt"), ("scroll", "ch99_14.txt"),
                   ("scroll", "ch99_15.txt"), ("scroll", "ch99_16.txt"),
                   ("section", "ch99_21.txt"), ("scroll", "ch99_22.txt"),
                   ("section", "ch99_31.txt")):
    chapter += f'"""),\n    ("{kind}", """{body(name, P082)}'
chapter += '"""),\n]'
src = src.replace(old_tail, chapter, 1)
print("chapter 99 appended at the SCROLLS tail")

BUILDER.write_text(src, encoding="utf-8")
print("builder updated;", len(src), "chars")
r = subprocess.run([sys.executable, "build_research_phext.py"], cwd=ROOT,
                   capture_output=True, text=True)
print(r.stdout.strip())
print(r.stderr.strip()[-500:] if r.stderr else "")
sys.exit(r.returncode)
