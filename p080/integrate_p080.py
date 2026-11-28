#!/usr/bin/env python3
"""Paper 080 integration: six new concepts (1.2.921-1.2.926), one
held concept revised in place (1.2.519 — the founding construction
of the RL feasibility index now stated first, the SciNet port as
its descendant form), no new foundation, Chapter 98 (nine scrolls),
and the standing anchored edits. Mirrors integrate_p079.py line
for line in structure. No restructuring falls due (Pass #43 set
the next trigger at Paper 095 or 940 concepts; concepts stand at
920)."""
import hashlib, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RT = Path.home() / "workspace/research-tracker"
B = RT / "build_research_phext.py"
T = HERE / "texts"
T79 = Path.home() / "workspace/thirst-quest/p079/texts"
EXPECTED_BUILDER_SHA = "55049b51503e553b115ba54914958da7446007e1e69f8cea47a1a590ff25e43e"
EXPECTED_BEFORE_SHA = "095ac89ef02f953430383c9c21888088c1c9965a3a67e5d02a940774c0b61b78"

def body(fn, base=T):
    return (base / fn).read_text(encoding="utf-8").strip("\n").strip()

assert hashlib.sha256((HERE / "before.phext").read_bytes()).hexdigest() == EXPECTED_BEFORE_SHA, "before.phext hash drift"
src = B.read_text(encoding="utf-8")
got = hashlib.sha256(src.encode()).hexdigest()
assert got == EXPECTED_BUILDER_SHA, f"builder drift: {got}"
(HERE / "builder-backup.py").write_text(src, encoding="utf-8")

edits = []
# E1 narrative title
edits.append(("E1 narrative title",
  "# World-model narrative — v93 (after Paper 079, 2026-11-25)",
  "# World-model narrative — v94 (after Paper 080, 2026-11-25)"))
# E2 narrative append
a = body("edit_narrative79.txt", T79)
edits.append(("E2 narrative append", a, a + "\n\n" + body("edit_narrative80.txt")))
# E3 source index append
a = body("edit_srcindex79.txt", T79)
edits.append(("E3 source index", a, a + body("edit_srcindex80.txt")))
# E4 ledger append
a = body("edit_ledger79.txt", T79)
edits.append(("E4 ledger", a, a + "\n" + body("edit_ledger80.txt")))
# E5 concept-map count line
edits.append(("E5 concept count",
  "CLUSTERS (920 canonical concepts after Paper 079)",
  "CLUSTERS (926 canonical concepts after Paper 080)"))
# E6 cluster AS extension
a = ("Standoff map for cluster AS\n(1.2.509-1.2.522): foundations\n"
     "1.3.361-1.3.363, defined word 1.3.364.")
edits.append(("E6 cluster AS", a, a + body("edit_as80.txt")))
# E7 machines append
a = body("edit_machines79.txt", T79)
edits.append(("E7 machines", a, a + "\n\n" + body("edit_machines80.txt")))
# E9 reference append
a = body("edit_ref79.txt", T79)
edits.append(("E9 references", a, a + body("edit_ref80.txt")))
# E10 standoff count
edits.append(("E10 standoff count",
  "and so on to 97.3.1 — 96 of them",
  "and so on to 98.3.1 — 97 of them"))
# E11 path: replace Pass #43's standing NEXT tail with the Paper 080 entry
a = ("NEXT: the next restructuring\npass falls due at Paper 095 or\n"
     "940 canonical concepts; the\nnext paper is Paper 080;\n"
     "questions stand open at Q356.")
edits.append(("E11 path", a, "\n\n" + body("edit_path80.txt")))
# E12 researchers append
a = body("edit_researchers79.txt", T79)
edits.append(("E12 researchers", a, a + "\n\n" + body("edit_researchers80.txt")))
# E13 researchers count line
edits.append(("E13 count line",
  "THE COUNT: 471 named researchers and six companies — 441\nacross the 79 papers and Fringe F001; 38 named for the studies",
  "THE COUNT: 473 named researchers and six companies — 443\nacross the 80 papers and Fringe F001; 38 named for the studies"))
# E14 checks count
edits.append(("E14 checks count",
  "S002 and the long tail of Study S005. 87 checks stand run",
  "S002 and the long tail of Study S005. 88 checks stand run"))
# E15 checks list tail
edits.append(("E15 checks list",
  "073, 074, 075, 076, 077, 078 and 079, Studies",
  "073, 074, 075, 076, 077, 078, 079 and 080, Studies"))
# E16 detection append (p052..p079 concatenation, blank-line joined,
# each body read from its own paper's texts dir — the P079 form)
det = "\n\n".join(
    (Path.home() / f"workspace/thirst-quest/p{n:03d}/texts/edit_detection{n}.txt")
    .read_text(encoding="utf-8").strip("\n").strip() for n in range(52, 80))
edits.append(("E16 detection", det, det + "\n\n" + body("edit_detection80.txt")))
# E17 drawing prepend
a = body("edit_drawing79.txt", T79)
edits.append(("E17 drawing", a, body("edit_drawing80.txt") + "\n\n" + a))
for name, old, new in edits:
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: anchor occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {name}")
# E8 tally replacement (locate by marker, replace to closing quotes)
marker = "# 1.6.5 — The tally at Paper 079"
assert src.count(marker) == 1
i = src.index(marker); j = src.index('"""', i)
src = src[:i] + body("edit_tally80.txt") + "\n" + src[j:]
print("ok E8 tally")
# Revision of held concept 1.2.519: body located by its head in the
# builder source, never hand-copied (the P068 mechanism).
head = "Concept: the RL feasibility index — one"
marker = '"""' + head
assert src.count(marker) == 1, src.count(marker)
i = src.index(marker) + 3
j = src.index('"""', i)
old_body = src[i:j].strip("\n").strip()
assert old_body.startswith(head), old_body[:60]
src = src[:i] + body("edit_519.txt") + "\n" + src[j:]
print("ok revision 1.2.519")
# Concepts insert before the Foundations section marker
marker = ' ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(marker) == 1
concepts = "".join(f'    ("scroll", """{body(f"c{n}.txt")}"""),\n' for n in range(921, 927))
src = src.replace(marker, concepts + "   " + marker, 1); print("ok concepts insert")
# Chapter 98 insert at the SCROLLS list tail (the true P079 form:
# each scroll's kind — chapter/section/scroll — drives its
# delimiter advance; the tail anchor closes the previous list)
tail_txt = body("ch97_31.txt", T79)
tail = tail_txt + '"""),\n]'
assert src.count(tail) == 1, src.count(tail)
parts = []
for kind, fn in [("chapter", "ch98_11.txt"), ("scroll", "ch98_12.txt"),
                 ("scroll", "ch98_13.txt"), ("scroll", "ch98_14.txt"),
                 ("scroll", "ch98_15.txt"), ("scroll", "ch98_16.txt"),
                 ("section", "ch98_21.txt"), ("scroll", "ch98_22.txt"),
                 ("section", "ch98_31.txt")]:
    parts.append(f'    ("{kind}", """{body(fn)}"""),\n')
src = src.replace(tail, tail_txt + '"""),\n' + "".join(parts) + ']', 1)
print("ok chapter insert")
B.write_text(src, encoding="utf-8")
print("integrated builder sha256:", hashlib.sha256(src.encode()).hexdigest())
