#!/usr/bin/env python3
"""Restructuring Pass #41 integration: a standalone pass, no
taking-in. Two anchored edits to the builder, mirroring
integrate_restructure40.py (Pass #40) for the log record and
the path entry.

E1: the pass's record inserted at the head of the
restructuring log (1.1.5), newest first.
E2: the path (1.5.5) — the standing NEXT block written at
Paper 073's filing is replaced by this pass's own entry,
which closes with the new NEXT block (the E12 form: the NEXT
tail is replaced at each step, never accumulated).

The pass weighed five merges and held all apart, weighed
splits (none) and retirements (none); no scroll is merged,
split, retired or renumbered. The prescription was read
first-hand before the pass began: the path scroll's NEXT
block in the built phext, Pass #40's record at the head of
1.1.5, and charter rule 8. The next trigger follows the
passes' own cadence (+5 papers / +20 concepts from the
previous line, as #38->#39->#40): Paper 085 or 900."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/restructure-41/texts/"
def body(name, base=T):
    with open(base + name, encoding="utf-8") as f:
        return f.read().strip("\n").strip()
src = open(BUILDER, encoding="utf-8").read()

# E1 — the log record at the head of 1.1.5.
anchor = "- Pass #40 (2026-11-25; standalone"
n = src.count(anchor)
if n != 1:
    print(f"FAIL E1 anchor: {n}"); sys.exit(1)
rec = body("pass41_record.txt")
assert rec.startswith("- Pass #41 (2026-11-25; standalone"), rec[:60]
assert "Next\nrestructuring pass due at Paper\n085 or 900" in rec
src = src.replace(anchor, rec + "\n" + anchor, 1)
print("ok E1 pass #41 record inserted at head of 1.1.5 log")

# E2 — the path entry replacing the standing NEXT block.
a = ("NEXT: a restructuring pass falls\n"
     "due — the count stands at 881\n"
     "canonical concepts, across the\n"
     "880 line Pass #40 set — and\n"
     "stands for its own briefed pass;\n"
     "the next paper trigger stands at\n"
     "Paper 080; questions stand open\n"
     "at Q330.")
n = src.count(a)
if n != 1:
    print(f"FAIL E2 anchor: {n}"); sys.exit(1)
entry = body("path41_entry.txt")
assert entry.startswith("Restructuring Pass #41 — run as"), entry[:60]
assert entry.endswith("stand open at Q330."), entry[-60:]
src = src.replace(a, "\n\n" + entry, 1)
print("ok E2 path entry appended, NEXT block renewed")

open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
