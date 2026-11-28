#!/usr/bin/env python3
"""Paper 077 form fix-up: the first drafts of the six concept
scrolls and eight chapter scrolls were integrated before the
predecessor files' current forms were re-read in full; the
redrafted bodies (same statuses, same counts, house form) are
swapped into the builder here. Each old body is recovered from
the Phase A phext itself, asserted to occur exactly once in
the builder, and replaced. The builder's sha256 is asserted
at the head against the post-integration state."""
import hashlib, re, sys
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
EXPECTED = "56dc2b42d448b5edbbdff5c50048b27dcedd0131434d303b153cb2038185dd8f"
raw = open(BUILDER, "rb").read()
actual = hashlib.sha256(raw).hexdigest()
if actual != EXPECTED:
    print(f"STOP: builder sha256 {actual} != post-integration {EXPECTED}")
    sys.exit(1)
print("builder sha256 verified:", actual)
src = raw.decode("utf-8")
phext = open("/home/hatch/workspace/thirst-quest/p077/phaseA.phext", encoding="utf-8").read()
T = "/home/hatch/workspace/thirst-quest/p077/texts/"
def body(name):
    with open(T + name, encoding="utf-8") as f:
        return f.read().strip("\n").strip()
def old_body(heading):
    i = phext.index(heading)
    m = re.search(r"[\x11-\x1f]", phext[i:])
    end = i + m.start() if m else len(phext)
    return phext[i:end].strip("\n").strip()
PAIRS = [
    ("# 1.2.902 — The Goldilocks zone", "c902.txt"),
    ("# 1.2.903 — The co-evolving benchmark", "c903.txt"),
    ("# 1.2.904 — The zero-shot category split", "c904.txt"),
    ("# 1.2.905 — The context-free control", "c905.txt"),
    ("# 1.2.906 — Adversarial transfer", "c906.txt"),
    ("# 1.2.907 — The generated negative", "c907.txt"),
    ("# Chapter 95 — HellaSwag: Can a Machine Really Finish Your Sentence?", "ch95_11.txt"),
    ("# 95.1.2 — The work's claims in detail", "ch95_12.txt"),
    ("# 95.1.3 — House check", "ch95_13.txt"),
    ("# 95.1.4 — Caveats", "ch95_14.txt"),
    ("# 95.1.6 — Author check #85: Zellers, Holtzman, Bisk, Farhadi, Choi", "ch95_16.txt"),
    ("# 95.2.1 — Concepts filed", "ch95_21.txt"),
    ("# 95.2.2 — Cluster weighing: AY extended; J weighed, not joined", "ch95_22.txt"),
    ("# 95.3.1 — Frontier: the works this work cites", "ch95_31.txt"),
]
for heading, fn in PAIRS:
    old = old_body(heading)
    n = src.count(old)
    if n != 1:
        print(f"FAIL {fn}: old body occurs {n} times in builder"); sys.exit(1)
    src = src.replace(old, body(fn), 1)
    print(f"ok {fn}")
open(BUILDER, "w", encoding="utf-8").write(src)
print("builder updated (form fix-up)")
