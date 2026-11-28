#!/usr/bin/env python3
"""Paper 037 phase B (revised): prepend the 037 drawing at 1.4.1 AND
restore the Paper 036 drawing paragraph (written in the P036 pass,
p036/texts/edit_drawing36.txt, but absent from every committed
research.phext — verified across git history this pass; registry
counts were unaffected). Also records Will's EE 528 ruling in the
synthesis scroll 55.2.1."""
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
T = "/home/hatch/workspace/thirst-quest/p037/texts/"
T36 = "/home/hatch/workspace/thirst-quest/p036/texts/"
def body(name, base=T):
    with open(base + name, encoding="utf-8") as f:
        return f.read().strip("\n").strip()
src = open(BUILDER, encoding="utf-8").read()
a = """The counts at the drawing of Paper 035
(2026-11-23):"""
assert src.count(a) == 1, src.count(a)
new = body("edit_drawing37.txt") + "\n\n" + body("edit_drawing36.txt", T36) + "\n\n" + a
src = src.replace(a, new, 1)
print("drawings prepended (037 + restored 036)")
a2 = "of them is filed in the paper scrolls."
assert src.count(a2) == 1, src.count(a2)
add = """

[synthesis] A further ruling of Will's,
given 2026-11-24 (EE 528) and recorded
here as his: phext-lattice will move to
v2, with the SciNet deep integration as
its forcing function — the gap audit
counts 9 blocks to the v2 gate; libphext's
own line stays 1.0-grade, with 4 blocks.
The dataset's integration is thus the load
that the lattice's next major version is
built to carry; the ruling binds the
house's tooling programme, and stands
here, attributed, as the 6DUML framing
and the fork do."""
src = src.replace(a2, a2 + add, 1)
print("EE 528 ruling recorded")
open(BUILDER, "w", encoding="utf-8").write(src)
print("phase B2 applied")
