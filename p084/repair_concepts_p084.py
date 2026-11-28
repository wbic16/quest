#!/usr/bin/env python3
"""Repair the Paper 083 concepts block: the integration read a
misnumbered file set — c945.txt then held the good-parameters
text (duplicating 1.2.944) and the coefficient-lifting text
(1.2.946) was absent. The files are corrected; this script
removes the duplicated 1.2.944 entry from the builder's
concepts block and inserts the 1.2.946 entry after 1.2.945,
then rebuilds. Single-writer discipline: the builder's sha256
is asserted against this pass's own post-integration state
before any edit is applied."""
import hashlib, pathlib, subprocess, sys

ROOT = pathlib.Path("/home/hatch/workspace/research-tracker")
P084 = pathlib.Path("/home/hatch/workspace/thirst-quest/p084")
BUILDER = ROOT / "build_research_phext.py"
EXPECTED_BUILDER_SHA = "26bb86b696d8becd7f559b3d50f1c2e539dcf7e994ff268f53929967f321a499"

actual = hashlib.sha256(BUILDER.read_bytes()).hexdigest()
assert actual == EXPECTED_BUILDER_SHA, f"BUILDER DRIFT: {actual} != {EXPECTED_BUILDER_SHA}"
print("builder sha256 verified (post-integration state):", actual)

src = BUILDER.read_text(encoding="utf-8")

def body(name):
    return (P084 / "texts" / name).read_text(encoding="utf-8").strip("\n").strip()

def entry(name):
    return f'    ("scroll", """{body(name)}"""),\n'

# The duplicated 1.2.944 entry occurs exactly twice in the
# concepts block (no other scroll in the book carries it).
e944 = entry("c944.txt")
assert src.count(e944) == 2, src.count(e944)
first = src.index(e944)
second = src.index(e944, first + 1)
src = src[:second] + src[second + len(e944):]
print("duplicated 1.2.944 entry removed")

# The 1.2.945 entry (pole removal — its text is unchanged)
# stands last before the Foundations marker; insert 1.2.946
# between it and the marker.
e945 = entry("c945.txt")
marker = '    ("section", """# Foundations — the level-zero layer (charter rule 9)'
assert src.count(e945) == 1
assert src.count(e945 + marker) == 1
src = src.replace(e945 + marker, e945 + entry("c946.txt") + marker, 1)
print("1.2.946 entry inserted after 1.2.945")

BUILDER.write_text(src, encoding="utf-8")
print("builder updated;", len(src), "chars")
r = subprocess.run([sys.executable, "build_research_phext.py"], cwd=ROOT,
                   capture_output=True, text=True)
print(r.stdout.strip())
print(r.stderr.strip()[-300:] if r.stderr else "")
sys.exit(r.returncode)
