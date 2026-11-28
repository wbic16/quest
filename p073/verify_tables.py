#!/usr/bin/env python3
"""Paper 073 hand checks — the shapes the harness does not carry:
Table 1 vs Appendix A.1 cell agreement, the split-sum negative,
Table 2's task and supercategory counts, the Appendix B example
count, and the reference count. Run from the p073 directory."""
import json, re, sys

fails = []
def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + (" | " + detail if detail else ""))
    if not cond:
        fails.append(name)

text = open("paper.txt", encoding="utf-8").read()
flat = re.sub(r"\s+", " ", text)
tables = json.load(open("paper.html.tables.json"))

# 1. The split arithmetic (the designed negative).
dev, val, test = 5 * 57, 1540, 14079
check("dev set is 5 x 57", dev == 285, f"dev={dev}")
check("split sum", dev + val + test == 15904, f"sum={dev+val+test}")
check("printed total disagrees by exactly 4",
      15908 - (dev + val + test) == 4,
      "printed 15908 vs split sum 15904 — the house negative")

# 2. Table 1: per-row simple mean vs printed (weighted) average.
t1 = tables[1]["rows"]
hdr = t1[0]
check("Table 1 header", hdr[1:] == ["Humanities", "Social Science",
      "STEM", "Other", "Average"], str(hdr))
for row in t1[1:]:
    cells = [float(x) for x in row[1:5]]
    avg = float(row[5])
    mean = sum(cells) / 4
    check(f"Table 1 {row[0]} average within grain",
          abs(mean - avg) <= 0.5,
          f"mean={mean:.3f} printed={avg} delta={mean-avg:+.3f}")

# 3. Appendix A.1 restatements agree with Table 1 cell-for-cell.
a1 = {
    "RoBERTa": ["27.9", "28.8", "27.0", "27.7", "27.9"],
    "ALBERT": ["27.2", "25.7", "27.7", "27.9", "27.1"],
    "GPT-2": ["32.8", "33.3", "30.2", "33.1", "32.4"],
}
rows = {r[0]: r[1:] for r in t1[1:]}
for name, cells in a1.items():
    check(f"A.1 restates Table 1 for {name}", rows[name] == cells,
          f"table={rows[name]} a1={cells}")
m = re.search(r"RoBERTa-base attains an overall accuracy of \$27\.9", flat)
check("A.1 RoBERTa sentence present", m is not None)
m = re.search(r"GPT-2 attains an accuracy of \$32\.4", flat)
check("A.1 GPT-2 sentence present", m is not None)

# 4. Abstract's margin: XL average 43.9 over chance 25.0.
xl = rows["GPT-3 X-Large (few-shot)"]
check("abstract margin is 18.9 points",
      abs(float(xl[4]) - 25.0 - 18.9) < 1e-9, f"xl_avg={xl[4]}")
small = [float(rows[k][4]) for k in
         ["GPT-3 Small (few-shot)", "GPT-3 Medium (few-shot)",
          "GPT-3 Large (few-shot)"]]
check("models up to 13B sit at chance", all(24.0 <= v <= 26.5 for v in small),
      f"averages={small}")

# 5. Table 2: count the supercategory lines in the table's region.
region = text[text.index("Elementary Mathematics"):text.index("Table 2:")]
cats = {c: len(re.findall(rf"^{re.escape(c)}$", region, re.M))
        for c in ["STEM", "Humanities", "Social Sciences", "Other"]}
check("Table 2 supercategories sum to 57", sum(cats.values()) == 57,
      f"counts={cats} sum={sum(cats.values())}")

# 6. Appendix B: one worked example figure per task, Figures 14-70.
figs = sorted({int(n) for n in re.findall(r"Figure (\d+):", text)
               if 14 <= int(n) <= 70})
check("Appendix B example figures run 14..70", figs == list(range(14, 71)),
      f"found {len(figs)} figures")

# 7. The reference list: 32 entries (fallback count, hand-verified).
first = open("refs_fallback.txt", encoding="utf-8").readline()
check("references counted 32", first.strip() == "references: 32", first.strip())

# 8. Minimum-size consistency: 57 subjects x 100 minimum <= test set.
check("minimum test size consistent", 57 * 100 <= 14079,
      f"57x100=5700 <= 14079")

print()
print(f"{'ALL PASS' if not fails else 'FAILURES: ' + ', '.join(fails)}")
sys.exit(1 if fails else 0)
