#!/usr/bin/env python3
"""Named hand work: win census over the Figure 2 benchmark grids
(tables.json idx 8 and 9). Cells are 'base / cfg' pairs; count
cfg>base (win), cfg<base (loss), equal (tie) per benchmark column."""
import json, re
tables = json.load(open('paper.html.tables.json'))
for idx in (8, 9):
    rows = tables[idx]['rows']
    header = rows[0]
    print(f"--- table {idx}: benchmarks {header[1:]}")
    tot = [0, 0, 0]
    for j, bench in enumerate(header[1:], start=1):
        w = l = t = 0
        for r in rows[1:]:
            m = re.match(r'\s*([\d.]+)\s*/\s*([\d.]+)\s*$', r[j])
            assert m, (idx, r[0], r[j])
            a, b = float(m.group(1)), float(m.group(2))
            if b > a: w += 1
            elif b < a: l += 1
            else: t += 1
        print(f"  {bench}: win {w} loss {l} tie {t}")
        tot[0] += w; tot[1] += l; tot[2] += t
    print(f"  TOTAL: win {tot[0]} loss {tot[1]} tie {tot[2]} of {tot[0]+tot[1]+tot[2]}")
