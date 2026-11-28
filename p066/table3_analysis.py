#!/usr/bin/env python3
"""Hand recomputation over the hand-extracted Table 3 (paper.html.tables.json,
table idx 2): relative pass@k drops base -> +extra per column, the printed
percentages of section 3, and the mis-ranking pairs. Named hand work:
the harness's tables arms read the pre-processor's own extraction, whose
cells came back empty on this LaTeXML dialect. Rows are rowspan-compressed:
a base row is [name, size, 'base', v1*, v1, v10, v100, ...]; its +extra row
is ['+extra', v1*, v1, v10, v100, ...]; later sizes of one family are
[size, 'base', v1*, ...]."""
import json, re

tabs = json.load(open("paper.html.tables.json"))
rows = tabs[2]["rows"][1:]

def num(s):
    try:
        return float(s)
    except Exception:
        return None

pairs = []
cur = None
for r in rows:
    if not any(c.strip() for c in r):
        continue
    if r[0].strip() == "+extra":
        vals = [num(c) for c in r[1:5]]
        cur["extra"] = vals
        continue
    # find 'base' marker
    bi = None
    for j, c in enumerate(r):
        if c.strip() == "base":
            bi = j
            break
    if bi is None:
        print("NO-BASE ROW:", r); continue
    vals = [num(c) for c in r[bi + 1: bi + 5]]
    name = r[0].strip()
    if bi == 2:
        cur = {"name": name, "size": r[1].strip()}
        pairs.append(cur)
    else:  # size-only row of the current family
        cur = {"name": cur["name"], "size": name}
        pairs.append(cur)
    cur["base"] = vals

print("model-size configs paired:", len(pairs))
bad = [p for p in pairs if "extra" not in p]
print("unpaired:", bad)

cols = ["pass@1*", "pass@1", "pass@10", "pass@100"]
for ci, cn in enumerate(cols):
    drops = []
    for p in pairs:
        b, e = p["base"][ci], p["extra"][ci]
        if b and e:
            drops.append(((b - e) / b * 100, p["name"], p["size"], b, e))
    drops.sort(reverse=True)
    print(f"{cn}: max relative drop {drops[0][0]:.2f}% ({drops[0][1]} {drops[0][2]}: {drops[0][3]} -> {drops[0][4]}); "
          f"2nd {drops[1][0]:.2f}% ({drops[1][1]} {drops[1][2]}); 3rd {drops[2][0]:.2f}% ({drops[2][1]} {drops[2][2]})")

print("\nprinted percentages in section 3 text (relative drop of pass@1*):")
for nm, sz, printed in [("CodeGen [46]", "16B", 18.5), ("CodeLlama [54]", "34B", 17.6),
                        ("StarCoder [13]", "15B", 14.1), ("ChatGPT [48]", "N/A", 12.6), ("GPT-4 [49]", "N/A", 13.1)]:
    p = next(x for x in pairs if x["name"] == nm and x["size"] == sz)
    b, e = p["base"][0], p["extra"][0]
    print(f"  {nm} {sz}: base {b} -> extra {e}; recomputed {(b-e)/b*100:.2f}% vs printed {printed}%")

print("\nmis-ranking pairs (pass@1*):")
def get(nm, sz):
    return next(x for x in pairs if x["name"] == nm and x["size"] == sz)
cg = get("ChatGPT [48]", "N/A")
for nm in ["WizardCoder-CodeLlama [38]", "Phind-CodeLlama [52]"]:
    pa = get(nm, "34B")
    print(f"  {nm}: base {pa['base'][0]} vs ChatGPT {cg['base'][0]}; +extra {pa['extra'][0]} vs {cg['extra'][0]}")
sc, ic = get("SantaCoder [2]", "1.1B"), get("InCoder [18]", "6.7B")
print(f"  SantaCoder-1.1B vs InCoder-6.7B: base {sc['base'][0]} vs {ic['base'][0]}; +extra {sc['extra'][0]} vs {ic['extra'][0]}")
v7, i13 = get("Vicuna [12]", "7B"), get("InCoder [18]", "1.3B")
print(f"  Vicuna-7B vs InCoder-1.3B: base {v7['base'][0]} vs {i13['base'][0]}; +extra {v7['extra'][0]} vs {i13['extra'][0]}")
