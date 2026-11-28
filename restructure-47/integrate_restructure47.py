#!/usr/bin/env python3
"""Restructuring Pass #47 integration: a standalone pass, no
taking-in. Two anchored edits to the builder, mirroring
integrate_restructure46.py (Pass #46) for the log record and
the path entry.

E1: the pass's record inserted at the head of the
restructuring log (1.1.5), newest first.
E2: the path (1.5.5) — the standing NEXT block written at
Paper 089's filing is replaced by this pass's own entry,
which closes with the new NEXT block (the E12 form: the NEXT
tail is replaced at each step, never accumulated).

The pass weighed five merges and held all apart, weighed
splits (none) and retirements (none); no scroll is merged,
split, retired or renumbered. The prescription was read
first-hand before the pass began: the path scroll's NEXT
block in the built phext, Pass #46's record at the head of
1.1.5, and charter rule 8. The next trigger follows the
passes' own cadence (+5 papers / +20 concepts from the
previous line, as #44->#45->#46): Paper 115 or 1020.

Single-writer discipline (standing fix from the Paper 076
collision): the builder's sha256 is verified at the start of
this script against the entry-state hash recorded at the
pass's snapshot; any drift is a STOP, never compounded.
Assertions on this pass's texts were taken from the texts'
own written bytes, not from the predecessor's wrap.
"""
import hashlib, sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/restructure-47/texts/"
ENTRY_BUILDER_SHA = "3df11f56150ac02f94224d08c37a485193eceef8dc65558e315034ac4e43a8fa"

raw = open(BUILDER, "rb").read()
digest = hashlib.sha256(raw).hexdigest()
if digest != ENTRY_BUILDER_SHA:
    print(f"STOP builder drift: sha256 {digest} != entry {ENTRY_BUILDER_SHA}")
    sys.exit(1)
print("ok builder identity verified at integrate time")
src = raw.decode("utf-8")

def body(name, base=T):
    with open(base + name, encoding="utf-8") as f:
        return f.read().strip("\n").strip()

# E1 — the log record at the head of 1.1.5.
anchor = "- Pass #46 (2026-11-25; standalone\npass — no taking-in;"
n = src.count(anchor)
if n != 1:
    print(f"FAIL E1 anchor: {n}"); sys.exit(1)
rec = body("pass47_record.txt")
assert rec.startswith("- Pass #47 (2026-11-25; standalone"), rec[:60]
assert "Next\nrestructuring pass due at Paper 115\nor 1020 canonical concepts." in rec
src = src.replace(anchor, rec + "\n" + anchor, 1)
print("ok E1 pass #47 record inserted at head of 1.1.5 log")

# E2 — the path entry replacing the standing NEXT block.
a = ("NEXT: Restructuring Pass #47 stands\n"
     "due before Paper 090 — the\n"
     "1,000-concept line is crossed by\n"
     "this filing (the Paper 110 line\n"
     "stands beyond it); the next paper\n"
     "is Paper 090; questions stand open\n"
     "at Q402.")
n = src.count(a)
if n != 1:
    print(f"FAIL E2 anchor: {n}"); sys.exit(1)
entry = body("path47_entry.txt")
assert entry.startswith("Restructuring Pass #47 — run as"), entry[:60]
assert entry.endswith("stand open at\nQ402."), entry[-60:]
src = src.replace(a, "\n\n" + entry, 1)
print("ok E2 path entry appended, NEXT block renewed")

open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
