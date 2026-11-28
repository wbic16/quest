#!/usr/bin/env python3
"""Paper 037: record Will's rulings of 2026-11-24 13:26 CST (EE 527)
in the synthesis scroll 55.2.1, attributed to Will."""
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
src = open(BUILDER, encoding="utf-8").read()
a = """is filed as done."""
assert src.count(a) >= 1
# anchor on the synthesis tail specifically: the last occurrence is 55.2.1's
idx = src.rfind(a)
add = """

[synthesis] Will's rulings on the
integration, given 2026-11-24 (EE 527) and
recorded here as his: (1) 'ensure stable
ids' — house-minted stable task IDs for
SciNet are a requirement of the deep
integration, ratifying the mapping
exploration's recommendation; the
dataset's tasks are addressed by their
statements and places in the taxonomy, and
the integration is to mint IDs that hold
still under its revisions. (2) 'integrate
Exocortical Epochs' — EE stamps are part
of the integration's records: what is
taken in, mapped, or changed is stamped
with the epoch it happened in, by the
house's standing clock. Both rulings bind
the integration work, not the dataset;
they stand here, attributed, and no part
of them is filed in the paper scrolls."""
src = src[:idx] + a + add + src[idx + len(a):]
open(BUILDER, "w", encoding="utf-8").write(src)
print("synthesis rulings recorded")
