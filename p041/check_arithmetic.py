#!/usr/bin/env python3
"""Paper 041 house arithmetic: recompute the companion paper's
printed sums (arXiv:2611.23282v1) from its printed cells."""
fails = 0
def chk(name, got, want):
    global fails
    ok = got == want
    if not ok: fails += 1
    print(f"{name}: computed {got} vs printed {want} -> {'OK' if ok else 'DIFF %+d' % (got-want)}")

# Open-loop per-system confirmed bugs (paper section 4.1)
chk("open-loop total", 63+72+16+12+2+2, 167)
# Closed-loop Table 1 bug counts
chk("table1 bugs", 30+17+14+11+8, 80)
# Closed-loop Table 1 dollars: rows (setup, triage, writeup, total)
rows = [(11,50,25,87),(13,42,12,67),(11,24,11,45),(20,41,12,74),(12,37,9,57)]
for i,(s,t,w,tot) in enumerate(rows):
    chk(f"table1 row{i+1} sum", s+t+w, tot)
chk("table1 setup col", sum(r[0] for r in rows), 67)
chk("table1 triage col", sum(r[1] for r in rows), 195)
chk("table1 writeup col", sum(r[2] for r in rows), 68)
chk("table1 total col", sum(r[3] for r in rows), 330)
chk("table1 total row", 67+195+68, 330)
# Appendix A decomposition of the 349
chk("appendix decomposition", 167+80+72+30, 349)
# Blog growth check: paper 349 found; blog 535 (attributed, not recomputed)
# PostgreSQL doubling law: depth20 RSS 1.65 GB, 2x per level -> depth 26
print(f"postgres depth-26 projection: {1.65 * 2**6:.1f} GB (blog says ~100 GB)")
# Repo lean4 index count (counted from the index page by hand tally)
statuses = ["reported by others"] + ["fixed"]*0
rows_lean = ["reported by others","fixed","open","fixed","open","fixed","fixed","fixed",
 "fixed","fixed","open","open","open","fixed","open","fixed","open","open","open",
 "fixed","open","fixed","fixed","open","fixed"]
from collections import Counter
print("lean4 index rows:", len(rows_lean), Counter(rows_lean))
print("FAILS:", fails)
