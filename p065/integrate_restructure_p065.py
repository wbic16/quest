#!/usr/bin/env python3
"""Restructuring Pass #38 integration: the pass's record
inserted at the head of the restructuring log (1.1.5), newest
first, mirroring the log's standing form. Run AFTER the Paper
065 filing's own build and TLUF leg, so the restructure's
preserve leg spans exactly this step (post065.phext -> the
restructured build). The pass weighed five merges and held
all apart, weighed splits (none) and retirements (none) --
the record is the whole of the operation; no scroll is
merged, split, retired or renumbered, per the prescription
read from the path scroll's NEXT block, Pass #37's record
and charter rule 8 before the pass began."""
import sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p065/texts/"
def body(name, base=T):
    with open(base + name, encoding="utf-8") as f:
        return f.read().strip("\n").strip()
src = open(BUILDER, encoding="utf-8").read()
anchor = "- Pass #37 (2026-11-25; Paper 060"
n = src.count(anchor)
if n != 1:
    print(f"FAIL anchor: {n}"); sys.exit(1)
rec = body("pass38_record.txt")
assert rec.startswith("- Pass #38 (2026-11-25; Paper 065"), rec[:60]
assert "Next restructuring\npass due at Paper 070 or 840" in rec
src = src.replace(anchor, rec + "\n" + anchor, 1)
print("ok pass #38 record inserted at head of 1.1.5 log")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
