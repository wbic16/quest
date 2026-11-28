#!/usr/bin/env python3
"""Pass #54 recount attempt on 1.5.6: union of (a) byline names parsed
from PAPER/FRINGE head segments, (b) names carrying NOVELTY SCORE lines.
Reports the union count and the works whose heads yield no names, so the
residual uncertainty is named, not hidden."""
import re

text = open("census_156.txt", encoding="utf-8").read()
# strip the census header line
text = text.split("\n", 1)[1]
flat = re.sub(r"\s+", " ", text)

# (b) NOVELTY SCORE names: 'Name: True <n>, False' occurrences
score_names = set()
for m in re.finditer(r"([A-ZÀ-Þ][\w.'’\-]+(?:\s+(?:[A-ZÀ-Þ][\w.'’\-]+|\([A-Z]\))){0,3}):\s*True\s+\d+,\s*False", flat):
    score_names.add(m.group(1).strip())
print("names with NOVELTY SCORE lines:", len(score_names))

# (a) work heads and bylines
head_re = re.compile(r"(PAPER \d+|STUDY S\d+|FRINGE F\d+)\b")
marks = [(m.start(), m.group(1)) for m in head_re.finditer(flat)]
byline_names = set()
per_work = {}
no_names = []
for idx, (pos, work) in enumerate(marks):
    end = marks[idx + 1][0] if idx + 1 < len(marks) else len(flat)
    seg = flat[pos:end]
    got = []
    mA = re.match(re.escape(work) + r"\s+—\s+(.+?)\s*\((?:Chapter|two|one|three|four|five|six|seven|eight|nine|ten|eleven|the)", seg)
    if mA:
        raw = mA.group(1)
        raw = re.sub(r"\s*\(.*?\)\s*$", "", raw)
        for part in re.split(r",\s+|\s+and\s+", raw):
            p = part.strip().strip(",")
            if p and len(p.split()) <= 5 and not p.startswith("the "):
                got.append(p)
    per_work.setdefault(work, []).extend(got)
    if work.startswith(("PAPER", "FRINGE")):
        if not got:
            no_names.append(work)
        byline_names.update(got)
print("byline names under PAPER/FRINGE heads:", len(byline_names))
print("PAPER/FRINGE works with no byline parsed:", no_names)
union = byline_names | score_names
print("union (papers/fringe bylines + all score names):", len(union))
only_scores = score_names - byline_names
print("score names not in bylines:", len(only_scores))
for n in sorted(only_scores):
    print("  score-only:", n)
