#!/usr/bin/env python3
"""Paper 036 closing leg: fill detection-list (1.1.6) score figures."""
BUILDER = "/home/hatch/workspace/research-tracker/build_research_phext.py"
src = open(BUILDER, encoding="utf-8").read()
old = """The score figures for this
paper are entered separately in the scoring
pass, so no score line stands here yet."""
assert src.count(old) == 1, src.count(old)
new = """SCORE: computed by script in the scoring
pass from the filed record, with the null
predictors beside it (score_p036.py; the
full record stands in the quest log). The
Index miss: sealed 0.0237, filed 0.0276, an
absolute error of 0.0039 — the smallest of
the far stratum — and the sealed 80% Index
interval [0.014, 0.035] covers the filed
Index (tally: Index 4 of 9 scored, counts 5
of 9 scored; the count interval covers too,
fourteen filed against the sealed twelve, a
signed error of +2, against the sealed
seven to eighteen). The rolling mean of the
Index miss over the last ten scored papers
moves from 0.0119 to 0.0121. On this paper
the skim's Index error stands below all
three nulls (N1 0.0224, N2 0.0125, N3
0.0257 — N3 at its global-mean fallback,
this paper founding cluster AR, so no
scored same-cluster past exists); on counts
the nulls stand at N1 12.0, N2 1.47 and N3
2.95 against the skim's 2, and on the axis
the nulls' Brier scores stand at N1 0.0025,
N2 0.0014 and N3 0.0400 against the skim's
0.0225. The links stand at sixteen within
against fourteen foretold (error +2) and
none across against none foretold (error
0); three questions opened against three
foretold, exact; the revision foretold at
zero landed at zero, exact (0/0). The
coarser sensitivity filing — twelve
concepts, Index 0.0237 — misses the Index
by 0.0000, landing on the sealed point
exactly, and both its intervals cover. The
axis Brier stands at 0.0225 on the sealed
0.15, the filing no axis. THE SAMPLE
CLOSES: twelve slots taken of twelve; nine
papers scored (020, 021, 023, 024, 026,
028, 030, 035, 036; slots 3, 6 and 8,
Papers 022, 025 and 027, carry no seal and
no score). The verdict, read off the
criteria fixed in advance (protocol
section 5) by the same script: the Index
component is FALSE (skim mean error 0.0126
against the best null's 0.0121, a ratio of
1.04, above the 0.85 line); the counts
component is FALSE (skim MAE 4.56 against
N3's 3.07, a ratio of 1.48, and a signed
bias of +4.56, above the 2.0 line — every
scored paper of the sample filed over its
sealed count); the intervals component is
FALSE (the Index intervals covered on 4 of
the 9 scored papers, at the 4-of-12 line
the protocol names as false); the axis
component is UNTESTED (no axis-positive
paper arrived in the sample, 0 of 9, so by
the protocol the overall verdict could not
have been 'real' in any case). Overall,
on the protocol's own terms: FALSE — the
calibration claim, as pre-registered, does
not survive its test. The skim's per-paper
Index errors beat the nulls on the far
stratum's papers and lost the pooled race
on the near papers' count overruns; the
instrument's standing failure is the count,
not the Index: it under-prices the
machinery a full text holds, at every
distance, in one direction."""
src = src.replace(old, new, 1)
open(BUILDER, "w", encoding="utf-8").write(src)
print("detection filled")
