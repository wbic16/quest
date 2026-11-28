#!/usr/bin/env python3
"""Restructuring Pass #44 integration: a standalone pass, no
taking-in. Two anchored edits to the builder, mirroring
integrate_restructure43.py (Pass #43) for the log record and
the path entry.

E1: the pass's record inserted at the head of the
restructuring log (1.1.5), newest first.
E2: the path (1.5.5) — the standing NEXT block written at
Paper 083's filing is replaced by this pass's own entry,
which closes with the new NEXT block (the E12 form: the NEXT
tail is replaced at each step, never accumulated).

The pass weighed five merges and held all apart, weighed
splits (none) and retirements (none); no scroll is merged,
split, retired or renumbered. The prescription was read
first-hand before the pass began: the path scroll's NEXT
block in the built phext, Pass #43's record at the head of
1.1.5, and charter rule 8. The next trigger follows the
passes' own cadence (+5 papers / +20 concepts from the
previous line, as #41->#42->#43): Paper 100 or 960.

Single-writer discipline (standing fix from the Paper 076
collision): the builder's sha256 is verified at the start of
this script against the entry-state hash recorded at the
pass's snapshot; any drift is a STOP, never compounded.
"""
import hashlib, sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/restructure-44/texts/"
ENTRY_BUILDER_SHA = "780c37a0e3c8120bacf778945f90240cb0fac2b55a7e1a5158394e09851c98aa"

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
anchor = "- Pass #43 (2026-11-25; standalone"
n = src.count(anchor)
if n != 1:
    print(f"FAIL E1 anchor: {n}"); sys.exit(1)
rec = body("pass44_record.txt")
assert rec.startswith("- Pass #44 (2026-11-25;"), rec[:60]
assert "restructuring pass due at Paper\n100 or 960 canonical concepts." in rec
src = src.replace(anchor, rec + "\n" + anchor, 1)
print("ok E1 pass #44 record inserted at head of 1.1.5 log")

# E2 — the path entry replacing the standing NEXT block.
a = ("NEXT: Restructuring Pass #44 stands\n"
     "due before Paper 084 — the 940-concept\n"
     "line set by Pass #43 was crossed at\n"
     "this filing (946 canonical concepts);\n"
     "the next paper is Paper 084; questions\n"
     "stand open at Q375.")
n = src.count(a)
if n != 1:
    print(f"FAIL E2 anchor: {n}"); sys.exit(1)
entry = body("path44_entry.txt")
assert entry.startswith("Restructuring Pass #44 — run as"), entry[:60]
assert entry.endswith("stand open at Q375."), entry[-60:]
src = src.replace(a, "\n\n" + entry, 1)
print("ok E2 path entry appended, NEXT block renewed")

open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
