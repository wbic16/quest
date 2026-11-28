#!/usr/bin/env python3
"""Integrate Paper 086 into build_research_phext.py: 17 anchored
edits (each asserted to occur exactly once), then the new chapter's
nine scrolls appended at the SCROLLS tail and the twelve new
concepts inserted before the Foundations marker. Mirrors
integrate_p086.py. Single-writer discipline: the builder's sha256
is asserted against the integrated state (post-Pass #45) before
any edit is applied."""
import hashlib, pathlib, subprocess, sys

ROOT = pathlib.Path("/home/hatch/workspace/research-tracker")
P088 = pathlib.Path("/home/hatch/workspace/thirst-quest/p088")
P086 = pathlib.Path("/home/hatch/workspace/thirst-quest/p086")
P085 = pathlib.Path("/home/hatch/workspace/thirst-quest/p085")
BUILDER = ROOT / "build_research_phext.py"
EXPECTED_BUILDER_SHA = "b1aac8990a6dc6bb3386779060bd21b8e49194bc6aa11179c3818d650af6f112"

actual = hashlib.sha256(BUILDER.read_bytes()).hexdigest()
assert actual == EXPECTED_BUILDER_SHA, f"BUILDER DRIFT: {actual} != {EXPECTED_BUILDER_SHA}"
print("builder sha256 verified:", actual)

src = BUILDER.read_text(encoding="utf-8")

def body(name, base):
    return (base / "texts" / name).read_text(encoding="utf-8").strip("\n").strip()

edits = []
# E1 narrative title
a = "# World-model narrative — v99 (after Paper 085, 2026-11-25)"
edits.append(("E1 narrative title", a,
              "# World-model narrative — v100 (after Paper 086, 2026-11-25)"))
# E2 narrative append (anchor: the predecessor's body alone —
# verified to occur exactly once, as the narrative scroll's tail)
a = body("edit_narrative85.txt", P086)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative86.txt", P088)))
# E3 source index append
a = body("edit_srcindex85.txt", P086)
edits.append(("E3 source index", a, a + body("edit_srcindex86.txt", P088)))
# E4 ledger append (entries separated by a single newline)
a = body("edit_ledger85.txt", P086)
edits.append(("E4 ledger", a, a + "\n" + body("edit_ledger86.txt", P088)))
# E5 concept count
a = "CLUSTERS (961 canonical concepts after Paper 085)"
edits.append(("E5 concept count", a,
              "CLUSTERS (973 canonical concepts after Paper 086)"))
# E6 cluster AR append (anchor: the predecessor's AR body, the
# concept map's standing tail for the cluster — the appends to
# this scroll run on from it, as the standing text shows)
a = body("edit_ar85.txt", P086)
edits.append(("E6 cluster AR", a, a + body("edit_ar86.txt", P088)))
# E7 machines append
a = body("edit_machines85.txt", P086)
edits.append(("E7 machines", a, a + "\n\n" + body("edit_machines86.txt", P088)))
# E8 tally replacement: the tally scroll is the last of its area;
# its body spans from its head to the entry's closing triple-quote
marker = "# 1.6.5 — The tally at Paper 085"
i = src.index(marker)
j = src.index('"""', i)
old_tally = src[i:j]
assert old_tally.endswith("awaiting a first drawing of the new\nshape.\n"), old_tally[-80:]
edits.append(("E8 tally", old_tally, body("edit_tally86.txt", P088) + "\n"))
# E9 reference-area append (the separator is a single space,
# carried by the appended text, as the standing text shows)
a = body("edit_ref85.txt", P086)
edits.append(("E9 reference area", a, a + " " + body("edit_ref86.txt", P088)))
# E10 standoff count
a = "and so on to 103.3.1 — 102 of them"
edits.append(("E10 standoff count", a, "and so on to 104.3.1 — 103 of them"))
# E11 path entry: replace the standing NEXT block (Pass #45's form,
# read from the live phext's bytes before drafting)
a = ("\n\nNEXT: the next restructuring pass\nfalls due at Paper 105 or 980\n"
     "canonical concepts; the next paper is\nPaper 086; questions stand open at\nQ383.")
edits.append(("E11 path", a, "\n\n" + body("edit_path86.txt", P088)))
# E12 researchers append
a = body("edit_researchers85.txt", P086)
edits.append(("E12 researchers", a, a + "\n\n" + body("edit_researchers86.txt", P088)))
# E13 researchers count line
a = ("THE COUNT: 481 named researchers and six companies — 453\n"
     "across the 85 papers and Fringe F001; 38 named for the studies")
edits.append(("E13 count line", a,
              "THE COUNT: 482 named researchers and six companies — 454\n"
              "across the 86 papers and Fringe F001; 38 named for the studies"))
# E14 author-checks count
a = "S002 and the long tail of Study S005. 93 checks stand run"
edits.append(("E14 checks count", a,
              "S002 and the long tail of Study S005. 94 checks stand run"))
# E15 author-checks list tail
a = "073, 074, 075, 076, 077, 078, 079, 080, 081, 082, 083, 084 and 085, Studies"
edits.append(("E15 checks list", a,
              "073, 074, 075, 076, 077, 078, 079, 080, 081, 082, 083, 084, 085 and 086, Studies"))
# E16 detection-appendix append (anchor: the predecessor's body
# alone — unique, and verified as the appendix scroll's tail;
# the appendix's entries join with a paragraph break, as the
# standing text shows between the Paper 084 and 085 entries)
a = body("edit_detection85.txt", P086)
edits.append(("E16 detection", a, a + "\n\n" + body("edit_detection86.txt", P088)))
# E17 novelty-drawing prepend (the predecessor's drawing pair —
# this pass's drawing prepends before it, the drawing scroll
# running newest-first, as the standing text shows)
a = body("edit_drawing85.txt", P086) + "\n\n" + body("edit_drawing84.txt", P085)
edits.append(("E17 drawing", a, body("edit_drawing86.txt", P088) + "\n\n" + a))

for name, old, new in edits:
    n = src.count(old)
    assert n == 1, f"{name}: anchor occurs {n} times (need exactly 1)"
    src = src.replace(old, new, 1)
    print(f"{name}: applied")

# Concepts insert before the Foundations marker
marker = '    ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(
    f'    ("scroll", """{body(f"c{n}.txt", P088)}"""),\n'
    for n in (962, 963, 964, 965, 966, 967, 968, 969, 970, 971, 972, 973))
src = src.replace(marker, concepts + marker, 1)
print("concepts inserted: 1.2.962-1.2.973")

# Chapter insert at the SCROLLS tail: the anchor consumes the
# list terminator — the predecessor's body is the last entry,
# followed by its closing quotes and the list's closing bracket
# (verified first-hand at this pass; a splice that leaves the
# terminator standing doubles it and breaks the file).
anchor = body("ch103_31.txt", P086)
old_tail = anchor + '"""),\n]'
assert src.count(old_tail) == 1
chapter = anchor
for kind, name in (("chapter", "ch104_11.txt"), ("scroll", "ch104_12.txt"),
                   ("scroll", "ch104_13.txt"), ("scroll", "ch104_14.txt"),
                   ("scroll", "ch104_15.txt"), ("scroll", "ch104_16.txt"),
                   ("section", "ch104_21.txt"), ("scroll", "ch104_22.txt"),
                   ("section", "ch104_31.txt")):
    chapter += f'"""),\n    ("{kind}", """{body(name, P088)}'
chapter += '"""),\n]'
src = src.replace(old_tail, chapter, 1)
print("chapter 104 appended at the SCROLLS tail")

BUILDER.write_text(src, encoding="utf-8")
print("builder updated;", len(src), "chars")
r = subprocess.run([sys.executable, "build_research_phext.py"], cwd=ROOT,
                   capture_output=True, text=True)
print(r.stdout.strip())
print(r.stderr.strip()[-500:] if r.stderr else "")
sys.exit(r.returncode)
