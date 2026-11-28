#!/usr/bin/env python3
"""Paper 078 form fix-up: the two section scrolls (96.2.1,
96.3.1) were integrated without the headed form the house
gives section scrolls ('# 96.2.1 — Synthesis: ...' /
'# 96.3.1 — References', the [synthesis] marker opening the
body, not standing as the scroll's first line). The
classifier reads a scroll's basis from its heading: with
'[synthesis]' as the first line, 96.2.1 classified
Unknown/synthesis where the house's form (Paper 077's
95.2.1) classifies Unknown/attributed -- a one-entry basis
shift against the pre-registration, caught at Phase A
extraction. The redrafted bodies (same statuses, same
counts, house form) are swapped into the builder here.
Each old body (the .v1.txt files, exactly as integrated)
is asserted to occur exactly once in the builder, and
replaced. The builder's sha256 is asserted at the head
against the post-integration state."""
import hashlib, sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
EXPECTED = "e90ab8b337c4e288bd1244a17d4a79fedaa6f855827d7e882a1553c86755fad5"
raw = open(BUILDER, "rb").read()
actual = hashlib.sha256(raw).hexdigest()
if actual != EXPECTED:
    print(f"STOP: builder sha256 {actual} != post-integration {EXPECTED}")
    sys.exit(1)
print("builder sha256 verified:", actual)
src = raw.decode("utf-8")
T = "/home/hatch/workspace/thirst-quest/p078/texts/"
def body(name):
    with open(T + name, encoding="utf-8") as f:
        return f.read().strip("\n").strip()
PAIRS = [("ch96_21.v1.txt", "ch96_21.txt"),
         ("ch96_31.v1.txt", "ch96_31.txt")]
for old_name, new_name in PAIRS:
    old, new = body(old_name), body(new_name)
    n = src.count(old)
    if n != 1:
        print(f"FAIL {old_name}: old body occurs {n} times"); sys.exit(1)
    src = src.replace(old, new, 1); print(f"ok {new_name}")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated")
