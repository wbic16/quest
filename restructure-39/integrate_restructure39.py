#!/usr/bin/env python3
"""Restructuring Pass #39 integration: a standalone pass, no
taking-in. Two anchored edits to the builder, mirroring
integrate_restructure_p065.py (Pass #38) for the log record and
integrate_p067.py's E12 for the path.

E1: the pass's record inserted at the head of the
restructuring log (1.1.5), newest first.
E2: the path (1.5.5) — the standing NEXT block written at
Paper 067's filing is replaced by this pass's own entry,
which closes with the new NEXT block (the E12 form: the NEXT
tail is replaced at each step, never accumulated).

The pass weighed five merges and held all apart, weighed
splits (none) and retirements (none); no scroll is merged,
split, retired or renumbered. The prescription was read
first-hand before the pass began: the path scroll's NEXT
block in the built phext, Pass #38's record at the head of
1.1.5, and charter rule 8."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/restructure-39/texts/"
def body(name, base=T):
    with open(base + name, encoding="utf-8") as f:
        return f.read().strip("\n").strip()
src = open(BUILDER, encoding="utf-8").read()

# E1 — the log record at the head of 1.1.5.
anchor = "- Pass #38 (2026-11-25; Paper 065"
n = src.count(anchor)
if n != 1:
    print(f"FAIL E1 anchor: {n}"); sys.exit(1)
rec = body("pass39_record.txt")
assert rec.startswith("- Pass #39 (2026-11-25; standalone"), rec[:60]
assert "Next\nrestructuring pass due at Paper\n075 or 860" in rec
src = src.replace(anchor, rec + "\n" + anchor, 1)
print("ok E1 pass #39 record inserted at head of 1.1.5 log")

# E2 — the path entry replacing the standing NEXT block.
a = ("NEXT: the\n"
     "restructuring pass falls due —\n"
     "843 canonical concepts cross the\n"
     "840 line set by Pass #38, and the\n"
     "restructure runs as its own pass;\n"
     "the next paper trigger stands at\n"
     "Paper 070; questions stand open\n"
     "at Q306.")
n = src.count(a)
if n != 1:
    print(f"FAIL E2 anchor: {n}"); sys.exit(1)
entry = body("path39_entry.txt")
assert entry.startswith("Restructuring Pass #39 — run as"), entry[:60]
assert entry.endswith("stand open at Q306."), entry[-60:]
src = src.replace(a, "\n\n" + entry, 1)
print("ok E2 path entry appended, NEXT block renewed")

open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
