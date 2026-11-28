#!/usr/bin/env python3
"""Integrate Paper 088 into build_research_phext.py: 17 anchored
edits (each asserted to occur exactly once), then the new chapter's
nine scrolls appended at the SCROLLS tail and the twelve new
concepts inserted before the Foundations marker. Mirrors
integrate_p089.py. Single-writer discipline: the builder's sha256
is asserted against the integrated state (post-Pass #46) before
any edit is applied."""
import hashlib, pathlib, subprocess, sys

ROOT = pathlib.Path("/home/hatch/workspace/research-tracker")
P090 = pathlib.Path("/home/hatch/workspace/thirst-quest/p090")
P089 = pathlib.Path("/home/hatch/workspace/thirst-quest/p089")
P088 = pathlib.Path("/home/hatch/workspace/thirst-quest/p088")
BUILDER = ROOT / "build_research_phext.py"
EXPECTED_BUILDER_SHA = "2fd40193594d46bcbde0529d86997c9d16923555aa366442c69a617800fdd9fa"

actual = hashlib.sha256(BUILDER.read_bytes()).hexdigest()
assert actual == EXPECTED_BUILDER_SHA, f"BUILDER DRIFT: {actual} != {EXPECTED_BUILDER_SHA}"
print("builder sha256 verified:", actual)

src = BUILDER.read_text(encoding="utf-8")

def body(name, base):
    return (base / "texts" / name).read_text(encoding="utf-8").strip("\n").strip()

edits = []
# E1 narrative title
a = "# World-model narrative — v101 (after Paper 087, 2026-11-25)"
edits.append(("E1 narrative title", a,
              "# World-model narrative — v102 (after Paper 088, 2026-11-25)"))
# E2 narrative append
a = body("edit_narrative87.txt", P089)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative88.txt", P090)))
# E3 source index append
a = body("edit_srcindex87.txt", P089)
edits.append(("E3 source index", a, a + body("edit_srcindex88.txt", P090)))
# E4 ledger append
a = body("edit_ledger87.txt", P089)
edits.append(("E4 ledger", a, a + "\n" + body("edit_ledger88.txt", P090)))
# E5 concept count
a = "CLUSTERS (984 canonical concepts after Paper 087)"
edits.append(("E5 concept count", a,
              "CLUSTERS (996 canonical concepts after Paper 088)"))
# E6 cluster AR append
a = body("edit_ar87.txt", P089)
edits.append(("E6 cluster AR", a, a + body("edit_ar88.txt", P090)))
# E7 machines append
a = body("edit_machines87.txt", P089)
edits.append(("E7 machines", a, a + "\n\n" + body("edit_machines88.txt", P090)))
# E8 tally replacement
marker = "# 1.6.5 — The tally at Paper 087"
i = src.index(marker)
j = src.index('"""', i)
old_tally = src[i:j]
assert old_tally.endswith("awaiting a first\ndrawing of the new shape.\n"), old_tally[-80:]
edits.append(("E8 tally", old_tally, body("edit_tally88.txt", P090) + "\n"))
# E9 reference-area append
a = body("edit_ref87.txt", P089)
edits.append(("E9 reference area", a, a + " " + body("edit_ref88.txt", P090)))
# E10 standoff count
a = "and so on to 105.3.1 — 104 of them"
edits.append(("E10 standoff count", a, "and so on to 106.3.1 — 105 of them"))
# E11 path entry: replace the standing NEXT block (the post-Pass
# #46 form, read from the builder's own bytes before drafting)
a = ("\n\nNEXT: the next restructuring pass\nfalls due at Paper 110 or 1000\n"
     "canonical concepts; the next paper is\nPaper 088; questions stand open at\nQ393.")
edits.append(("E11 path", a, "\n\n" + body("edit_path88.txt", P090)))
# E12 researchers append
a = body("edit_researchers87.txt", P089)
edits.append(("E12 researchers", a, a + "\n\n" + body("edit_researchers88.txt", P090)))
# E13 researchers count line
a = ("THE COUNT: 484 named researchers and six companies — 456\n"
     "across the 87 papers and Fringe F001; 38 named for the studies")
edits.append(("E13 count line", a,
              "THE COUNT: 485 named researchers and six companies — 457\n"
              "across the 88 papers and Fringe F001; 38 named for the studies"))
# E14 author-checks count
a = "S002 and the long tail of Study S005. 95 checks stand run"
edits.append(("E14 checks count", a,
              "S002 and the long tail of Study S005. 96 checks stand run"))
# E15 author-checks list tail
a = "073, 074, 075, 076, 077, 078, 079, 080, 081, 082, 083, 084, 085, 086 and 087, Studies"
edits.append(("E15 checks list", a,
              "073, 074, 075, 076, 077, 078, 079, 080, 081, 082, 083, 084, 085, 086, 087 and 088, Studies"))
# E16 detection-appendix append
a = body("edit_detection87.txt", P089)
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection88.txt", P090)))
# E17 novelty-drawing prepend (the predecessor's drawing pair)
a = body("edit_drawing87.txt", P089) + "\n\n" + body("edit_drawing86.txt", P088)
edits.append(("E17 drawing", a, body("edit_drawing88.txt", P090) + "\n\n" + a))

for name, old, new in edits:
    n = src.count(old)
    assert n == 1, f"{name}: anchor occurs {n} times (need exactly 1)"
    src = src.replace(old, new, 1)
    print(f"{name}: applied")

# Concepts insert before the Foundations marker
marker = '    ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(
    f'    ("scroll", """{body(f"c{n}.txt", P090)}"""),\n'
    for n in range(985, 997))
src = src.replace(marker, concepts + marker, 1)
print("concepts inserted: 1.2.985-1.2.996")

# Chapter insert at the SCROLLS tail
anchor = body("ch105_31.txt", P089)
old_tail = anchor + '"""),\n]'
assert src.count(old_tail) == 1
chapter = anchor
for kind, name in (("chapter", "ch106_11.txt"), ("scroll", "ch106_12.txt"),
                   ("scroll", "ch106_13.txt"), ("scroll", "ch106_14.txt"),
                   ("scroll", "ch106_15.txt"), ("scroll", "ch106_16.txt"),
                   ("section", "ch106_21.txt"), ("scroll", "ch106_22.txt"),
                   ("section", "ch106_31.txt")):
    chapter += f'"""),\n    ("{kind}", """{body(name, P090)}'
chapter += '"""),\n]'
src = src.replace(old_tail, chapter, 1)
print("chapter 106 appended at the SCROLLS tail")

BUILDER.write_text(src, encoding="utf-8")
print("builder updated;", len(src), "chars")
r = subprocess.run([sys.executable, "build_research_phext.py"], cwd=ROOT,
                   capture_output=True, text=True)
print(r.stdout.strip())
print(r.stderr.strip()[-500:] if r.stderr else "")
sys.exit(r.returncode)
