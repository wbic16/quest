#!/usr/bin/env python3
"""Paper 035 closing leg A: fill detection-list (1.1.6) score figures."""
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
src = open(BUILDER, encoding="utf-8").read()
old = """The score figures for this
paper are entered separately in the scoring
pass, so no score line stands here yet."""
assert src.count(old) == 1, src.count(old)
new = """SCORE: computed by script in the scoring
pass from the filed record, with the null
predictors beside it (score_p035.py; the
full record stands in the quest log). The
Index miss: sealed 0.0204, filed 0.0283, an
absolute error of 0.0079, and the sealed 80%
Index interval [0.012, 0.030] covers the
filed Index (tally: Index 3 of 8, counts 4
of 8; the count interval covers too,
fourteen filed against the sealed ten, a
signed error of +4, against the sealed six
to fifteen). The rolling mean of the Index
miss over the last ten scored papers moves
from 0.0137 to 0.0119. On this paper the
skim's Index error stands below all three
nulls (N1 0.0217, N2 0.0132, N3 0.0262 — N3
at its global-mean fallback, this paper
founding cluster AQ, so no scored
same-cluster past exists); on counts the
nulls stand at N1 11.26, N2 1.65 and N3
3.11 against the skim's 4, and on the axis
the nulls' Brier scores stand at N1 0.0025,
N2 0.0017 and N3 0.0443 against the skim's
0.0225. The links stand at eighteen within
against thirteen foretold (error +5) and
none across against none foretold (error
0); four questions opened against three
foretold; the revision foretold at zero
landed at zero, exact (0/0). The coarser
sensitivity filing — twelve concepts, Index
0.0244 — misses the Index by 0.0040, and
both its intervals cover. The axis Brier
stands at 0.0225 on the sealed 0.15, the
filing no axis. The running tally of the
sample, against the criteria fixed in
advance: eleven slots taken of twelve;
eight papers scored (020, 021, 023, 024,
026, 028, 030, 035; slots 3, 6 and 8,
Papers 022, 025 and 027, carry no seal and
no score); the Index interval covered on
three of the eight, the count interval on
four of the eight; no axis-positive paper
has yet arrived in the sample
(axis-positive papers 0) and the axis part
stands untested, as the protocol provides
(section 5.4). Eleven papers of twelve is
a line, not a verdict; the criteria stand
fixed in advance and are judged on the
twelve. A NOTE ON THE BASELINE, in brief:
the seal's baseline prose carried stale
tracker figures (state machines and the
registry, drawn from an older drawing);
the ground truth was re-drawn from the
builder at filing, and the ledger's
standing value is about 75% (68-82) since
Paper 033's FALSE-gate move, not the
seal's about 62% — the full note stands
in the AFTER record in the quest log."""
src = src.replace(old, new, 1)
open(BUILDER, "w", encoding="utf-8").write(src)
print("detection score filled")
