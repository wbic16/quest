#!/usr/bin/env python3
"""Integrate Paper 091 into build_research_phext.py: 17 anchored
edits (each asserted to occur exactly once), then the new chapter's
nine scrolls appended at the SCROLLS tail and the nine new
concepts inserted before the Foundations marker. Mirrors
integrate_p092.py. Single-writer discipline: the builder's sha256
is asserted against the integrated state (post-Paper 090) before
any edit is applied."""
import hashlib, pathlib, subprocess, sys

ROOT = pathlib.Path("/home/hatch/workspace/research-tracker")
P093 = pathlib.Path("/home/hatch/workspace/thirst-quest/p093")
P092 = pathlib.Path("/home/hatch/workspace/thirst-quest/p092")
P091 = pathlib.Path("/home/hatch/workspace/thirst-quest/p091")
BUILDER = ROOT / "build_research_phext.py"
EXPECTED_BUILDER_SHA = "2f2815adc20985dfd59f20ebb074db46c507040cacb07280502ca765256b8fd8"

actual = hashlib.sha256(BUILDER.read_bytes()).hexdigest()
assert actual == EXPECTED_BUILDER_SHA, f"BUILDER DRIFT: {actual} != {EXPECTED_BUILDER_SHA}"
print("builder sha256 verified:", actual)

src = BUILDER.read_text(encoding="utf-8")

def body(name, base):
    return (base / "texts" / name).read_text(encoding="utf-8").strip("\n").strip()

edits = []
# E1 narrative title
a = "# World-model narrative — v104 (after Paper 090, 2026-11-25)"
edits.append(("E1 narrative title", a,
              "# World-model narrative — v105 (after Paper 091, 2026-11-25)"))
# E2 narrative append
a = body("edit_narrative90.txt", P092)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative91.txt", P093)))
# E3 source index append
a = body("edit_srcindex90.txt", P092)
edits.append(("E3 source index", a, a + body("edit_srcindex91.txt", P093)))
# E4 ledger append
a = body("edit_ledger90.txt", P092)
edits.append(("E4 ledger", a, a + "\n" + body("edit_ledger91.txt", P093)))
# E5 concept count
a = "CLUSTERS (1016 canonical concepts after Paper 090)"
edits.append(("E5 concept count", a,
              "CLUSTERS (1025 canonical concepts after Paper 091)"))
# E6 cluster AR append
a = body("edit_ar90.txt", P092)
edits.append(("E6 cluster AR", a, a + body("edit_ar91.txt", P093)))
# E7 machines append
a = body("edit_machines90.txt", P092)
edits.append(("E7 machines", a, a + "\n\n" + body("edit_machines91.txt", P093)))
# E8 tally replacement
marker = "# 1.6.5 — The tally at Paper 090"
i = src.index(marker)
j = src.index('"""', i)
old_tally = src[i:j]
assert old_tally.endswith("awaiting a\nfirst drawing of the new shape.\n"), old_tally[-80:]
edits.append(("E8 tally", old_tally, body("edit_tally91.txt", P093) + "\n"))
# E9 reference-area append
a = body("edit_ref90.txt", P092)
edits.append(("E9 reference area", a, a + " " + body("edit_ref91.txt", P093)))
# E10 standoff count
a = "and so on to 108.3.1 — 107 of them"
edits.append(("E10 standoff count", a, "and so on to 109.3.1 — 108 of them"))
# E11 path entry: replace the standing NEXT block (the post-Paper 090
# form, read from the path scroll's own tail before drafting)
a = ("\n\nNEXT: the next paper is Paper 091;\nthe next restructuring pass falls\n"
     "due at Paper 115 or 1,020 canonical\nconcepts, whichever a filing reaches\n"
     "first; questions stand open at Q407.")
edits.append(("E11 path", a, "\n\n" + body("edit_path91.txt", P093)))
# E12 researchers append
a = body("edit_researchers90.txt", P092)
edits.append(("E12 researchers", a, a + "\n\n" + body("edit_researchers91.txt", P093)))
# E13 researchers count line (no new name at Paper 091: both counts
# stand; only the paper count moves)
a = ("THE COUNT: 489 named researchers and six companies — 459\n"
     "across the 90 papers and Fringe F001; 38 named for the studies")
edits.append(("E13 count line", a,
              "THE COUNT: 489 named researchers and six companies — 459\n"
              "across the 91 papers and Fringe F001; 38 named for the studies"))
# E14 author-checks count
a = "S002 and the long tail of Study S005. 98 checks stand run"
edits.append(("E14 checks count", a,
              "S002 and the long tail of Study S005. 99 checks stand run"))
# E15 author-checks list tail
a = "073, 074, 075, 076, 077, 078, 079, 080, 081, 082, 083, 084, 085, 086, 087, 088, 089 and 090, Studies"
edits.append(("E15 checks list", a,
              "073, 074, 075, 076, 077, 078, 079, 080, 081, 082, 083, 084, 085, 086, 087, 088, 089, 090 and 091, Studies"))
# E16 detection-appendix append
a = body("edit_detection90.txt", P092)
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection91.txt", P093)))
# E17 novelty-drawing prepend (the predecessor's drawing pair)
a = body("edit_drawing90.txt", P092) + "\n\n" + body("edit_drawing89.txt", P091)
edits.append(("E17 drawing", a, body("edit_drawing91.txt", P093) + "\n\n" + a))

for name, old, new in edits:
    n = src.count(old)
    assert n == 1, f"{name}: anchor occurs {n} times (need exactly 1)"
    src = src.replace(old, new, 1)
    print(f"{name}: applied")

# Concepts insert before the Foundations marker
marker = '    ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(
    f'    ("scroll", """{body(f"c{n}.txt", P093)}"""),\n'
    for n in range(1017, 1026))
src = src.replace(marker, concepts + marker, 1)
print("concepts inserted: 1.2.1017-1.2.1025")

# Chapter insert at the SCROLLS tail
anchor = body("ch108_31.txt", P092)
old_tail = anchor + '"""),\n]'
assert src.count(old_tail) == 1
chapter = anchor
for kind, name in (("chapter", "ch109_11.txt"), ("scroll", "ch109_12.txt"),
                   ("scroll", "ch109_13.txt"), ("scroll", "ch109_14.txt"),
                   ("scroll", "ch109_15.txt"), ("scroll", "ch109_16.txt"),
                   ("section", "ch109_21.txt"), ("scroll", "ch109_22.txt"),
                   ("section", "ch109_31.txt")):
    chapter += f'"""),\n    ("{kind}", """{body(name, P093)}'
chapter += '"""),\n]'
src = src.replace(old_tail, chapter, 1)
print("chapter 109 appended at the SCROLLS tail")

BUILDER.write_text(src, encoding="utf-8")
print("builder updated;", len(src), "chars")
r = subprocess.run([sys.executable, "build_research_phext.py"], cwd=ROOT,
                   capture_output=True, text=True)
print(r.stdout.strip())
print(r.stderr.strip()[-500:] if r.stderr else "")
sys.exit(r.returncode)
