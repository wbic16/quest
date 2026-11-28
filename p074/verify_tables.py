#!/usr/bin/env python3
"""Paper 074 hand checks (verify_tables.py): the checks the
declarative harness does not carry -- the first table's shape
and cell standings read from the tables arm's extraction
against the held text, the abstract's margins, the prose
orderings, and the two designed negatives' full form."""
import json

T = json.load(open("paper.html.tables.json"))
text = open("paper.txt", encoding="utf-8").read()
ok = fail = 0

def check(name, cond, detail=""):
    global ok, fail
    if cond:
        ok += 1
        print(f"PASS {name} {detail}")
    else:
        fail += 1
        print(f"FAIL {name} {detail}")

t1 = T[0]["rows"]
# Table 1 shape: header 2 rows + 6 body rows; the arm dropped the
# model-name column (backlog #5) -- sizes and scores stand.
check("table1 rows", len(t1) == 8, f"({len(t1)})")
check("table1 header", t1[0][1] == "Accuracy (%)" and t1[1][1:] == ["Validation", "Test"])
rows = [r for r in t1[2:]]
check("random", rows[0] == ["", "50.0", "50.0"], f"({rows[0]})")
check("majority", rows[1][1:] == ["50.5", "50.4"], f"({rows[1]})")
check("gpt 124M", rows[2] == ["124M", "70.9", "69.2"], f"({rows[2]})")
check("bert 340M", rows[3] == ["340M", "67.1", "66.8"], f"({rows[3]})")
check("roberta 355M", rows[4] == ["355M", "79.2", "77.1"], f"({rows[4]})")
check("human row: validation only, no test cell",
      rows[5][1] == "94.9" and len(rows[5]) == 2, f"({rows[5]})")

val = {"GPT": 70.9, "BERT": 67.1, "RoBERTa": 79.2}
tst = {"GPT": 69.2, "BERT": 66.8, "RoBERTa": 77.1}
check("bert worst of three, validation", min(val, key=val.get) == "BERT")
check("bert worst of three, test", min(tst, key=tst.get) == "BERT")
check("abstract human 95 vs printed 94.9", abs(95 - 94.9) <= 0.1)
check("abstract model ~77 vs roberta test 77.1", abs(77 - 77.1) <= 0.1)
check("8pt gain at rounding grain (test)", abs((77.1 - 69.2) - 8) <= 0.15,
      f"({77.1 - 69.2})")
check("roughly 18 points short (test)", abs((94.9 - 77.1) - 18) <= 0.25,
      f"({94.9 - 77.1})")
check("DESIGNED NEGATIVE caption 'roughly 20 absolute points'",
      (94.9 - 77.1) < 19.0,
      f"(largest printable gap {94.9 - 77.1}; caption claims ~20)")
words = 7.8 + 21.3 + 21.3
check("DESIGNED NEGATIVE 3.7M lexical tokens",
      words * 16000 < 1000000 and 3700000 / (words * 16000) > 4,
      f"(50.4 words/pair x 16,000 = {words * 16000:,.0f}; claim 3,700,000; ratio {3700000 / (words * 16000):.2f})")
check("DESIGNED NEGATIVE 'twice the parameters'",
      abs(355 / 124 - 2.0) > 0.5, f"(355/124 = {355 / 124:.2f})")
check("majority above random both splits", 50.5 > 50.0 and 50.4 > 50.0)
check("pivot accuracies printed: water 75",
      "water.’ RoBERTa performs worse" in text or "75% accuracy" in text)
check("pivot accuracies printed: spoon 90 freeze 66",
      "(90%)" in text and "accuracy of 66%" in text)
check("human majority vote on development data",
      "Human evaluation was performed on development data" in text)
check("splits printed as round numbers only",
      "over 16,000 training QA pairs" in text and "~$ 2K" in text.replace(" ", " ") or "over 16,000 training QA pairs" in text)
check("six instructables categories", 
      "six categories (costume, outside, craft, home, food, and workshop)" in text)
check("qualification thresholds 80 and 90",
      "( $>$ 80%)" in text and "$\\geq$ 90%" in text)
print(f"\n{ok} PASS, {fail} FAIL")
raise SystemExit(1 if fail else 0)
