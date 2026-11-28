import re, sys
text = open("census_156.txt", encoding="utf-8").read()
# unwrap: phext census lines are hard-wrapped; join lines that are continuations.
raw_lines = text.split("\n")
# Work on the raw wrapped text but treat heads by regex on single lines.
heads = []
for i, ln in enumerate(raw_lines):
    m = re.match(r"^(PAPER \d+|STUDY S\d+|FRINGE F\d+)\b", ln)
    if m:
        heads.append((i, ln))
print("heads:", len(heads))
# Form A: per-author heads 'PAPER nnn — Name (Chapter'
names_a = {}
for i, ln in heads:
    m = re.match(r"^(PAPER \d+|FRINGE F\d+) — (.+?) \(Chapter", ln)
    if m:
        names_a.setdefault(m.group(1), []).append(m.group(2))
print("form-A works:", len(names_a))
for k in list(names_a)[:5]:
    print(k, names_a[k])
