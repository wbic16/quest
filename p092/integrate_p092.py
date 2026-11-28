#!/usr/bin/env python3
"""Integrate Paper 090 into build_research_phext.py: 17 anchored
edits (each asserted to occur exactly once), then the new chapter's
nine scrolls appended at the SCROLLS tail and the nine new
concepts inserted before the Foundations marker. Mirrors
integrate_p091.py. Single-writer discipline: the builder's sha256
is asserted against the integrated state (post-Pass #47) before
any edit is applied."""
import hashlib, pathlib, subprocess, sys

ROOT = pathlib.Path("/home/hatch/workspace/research-tracker")
P092 = pathlib.Path("/home/hatch/workspace/thirst-quest/p092")
P091 = pathlib.Path("/home/hatch/workspace/thirst-quest/p091")
P090 = pathlib.Path("/home/hatch/workspace/thirst-quest/p090")
BUILDER = ROOT / "build_research_phext.py"
EXPECTED_BUILDER_SHA = "c522abde5e328102ea936db46d9dbac819011cf0fd6908e84eb8ef63a29391dc"

actual = hashlib.sha256(BUILDER.read_bytes()).hexdigest()
assert actual == EXPECTED_BUILDER_SHA, f"BUILDER DRIFT: {actual} != {EXPECTED_BUILDER_SHA}"
print("builder sha256 verified:", actual)

src = BUILDER.read_text(encoding="utf-8")

def body(name, base):
    return (base / "texts" / name).read_text(encoding="utf-8").strip("\n").strip()

edits = []
# E1 narrative title
a = "# World-model narrative — v103 (after Paper 089, 2026-11-25)"
edits.append(("E1 narrative title", a,
              "# World-model narrative — v104 (after Paper 090, 2026-11-25)"))
# E2 narrative append
a = body("edit_narrative89.txt", P091)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative90.txt", P092)))
# E3 source index append
a = body("edit_srcindex89.txt", P091)
edits.append(("E3 source index", a, a + body("edit_srcindex90.txt", P092)))
# E4 ledger append
a = body("edit_ledger89.txt", P091)
edits.append(("E4 ledger", a, a + "\n" + body("edit_ledger90.txt", P092)))
# E5 concept count
a = "CLUSTERS (1007 canonical concepts after Paper 089)"
edits.append(("E5 concept count", a,
              "CLUSTERS (1016 canonical concepts after Paper 090)"))
# E6 cluster AR append
a = body("edit_ar89.txt", P091)
edits.append(("E6 cluster AR", a, a + body("edit_ar90.txt", P092)))
# E7 machines append
a = body("edit_machines89.txt", P091)
edits.append(("E7 machines", a, a + "\n\n" + body("edit_machines90.txt", P092)))
# E8 tally replacement
marker = "# 1.6.5 — The tally at Paper 089"
i = src.index(marker)
j = src.index('"""', i)
old_tally = src[i:j]
assert old_tally.endswith("awaiting a first\ndrawing of the new shape.\n"), old_tally[-80:]
edits.append(("E8 tally", old_tally, body("edit_tally90.txt", P092) + "\n"))
# E9 reference-area append
a = body("edit_ref89.txt", P091)
edits.append(("E9 reference area", a, a + " " + body("edit_ref90.txt", P092)))
# E10 standoff count
a = "and so on to 107.3.1 — 106 of them"
edits.append(("E10 standoff count", a, "and so on to 108.3.1 — 107 of them"))
# E11 path entry: replace the standing NEXT block (the post-Pass #47
# form, read from the path scroll's own tail before drafting)
a = ("\n\nNEXT: the next restructuring pass\nfalls due at Paper 115 or 1020\n"
     "canonical concepts; the next paper is\nPaper 090; questions stand open at\nQ402.")
edits.append(("E11 path", a, "\n\n" + body("edit_path90.txt", P092)))
# E12 researchers append
a = body("edit_researchers89.txt", P091)
edits.append(("E12 researchers", a, a + "\n\n" + body("edit_researchers90.txt", P092)))
# E13 researchers count line
a = ("THE COUNT: 488 named researchers and six companies — 458\n"
     "across the 89 papers and Fringe F001; 38 named for the studies")
edits.append(("E13 count line", a,
              "THE COUNT: 489 named researchers and six companies — 459\n"
              "across the 90 papers and Fringe F001; 38 named for the studies"))
# E14 author-checks count
a = "S002 and the long tail of Study S005. 97 checks stand run"
edits.append(("E14 checks count", a,
              "S002 and the long tail of Study S005. 98 checks stand run"))
# E15 author-checks list tail
a = "073, 074, 075, 076, 077, 078, 079, 080, 081, 082, 083, 084, 085, 086, 087, 088 and 089, Studies"
edits.append(("E15 checks list", a,
              "073, 074, 075, 076, 077, 078, 079, 080, 081, 082, 083, 084, 085, 086, 087, 088, 089 and 090, Studies"))
# E16 detection-appendix append
a = body("edit_detection89.txt", P091)
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection90.txt", P092)))
# E17 novelty-drawing prepend (the predecessor's drawing pair)
a = body("edit_drawing89.txt", P091) + "\n\n" + body("edit_drawing88.txt", P090)
edits.append(("E17 drawing", a, body("edit_drawing90.txt", P092) + "\n\n" + a))

for name, old, new in edits:
    n = src.count(old)
    assert n == 1, f"{name}: anchor occurs {n} times (need exactly 1)"
    src = src.replace(old, new, 1)
    print(f"{name}: applied")

# Concepts insert before the Foundations marker
marker = '    ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(
    f'    ("scroll", """{body(f"c{n}.txt", P092)}"""),\n'
    for n in range(1008, 1017))
src = src.replace(marker, concepts + marker, 1)
print("concepts inserted: 1.2.1008-1.2.1016")

# Chapter insert at the SCROLLS tail
anchor = body("ch107_31.txt", P091)
old_tail = anchor + '"""),\n]'
assert src.count(old_tail) == 1
chapter = anchor
for kind, name in (("chapter", "ch108_11.txt"), ("scroll", "ch108_12.txt"),
                   ("scroll", "ch108_13.txt"), ("scroll", "ch108_14.txt"),
                   ("scroll", "ch108_15.txt"), ("scroll", "ch108_16.txt"),
                   ("section", "ch108_21.txt"), ("scroll", "ch108_22.txt"),
                   ("section", "ch108_31.txt")):
    chapter += f'"""),\n    ("{kind}", """{body(name, P092)}'
chapter += '"""),\n]'
src = src.replace(old_tail, chapter, 1)
print("chapter 108 appended at the SCROLLS tail")

BUILDER.write_text(src, encoding="utf-8")
print("builder updated;", len(src), "chars")
r = subprocess.run([sys.executable, "build_research_phext.py"], cwd=ROOT,
                   capture_output=True, text=True)
print(r.stdout.strip())
print(r.stderr.strip()[-500:] if r.stderr else "")
sys.exit(r.returncode)
