import re
lines = open("census_156.txt", encoding="utf-8").read().split("\n")
# Join wrapped lines into logical lines: a line that starts with a head or
# is blank ends a logical line; phext wraps at ~44 chars mid-sentence.
# Simpler: work on the whole text with newlines -> space, then split entries
# by head patterns.
text = " ".join(l.strip() for l in lines)
text = re.sub(r"\s+", " ", text)
# Find all work heads in order.
head_re = re.compile(r"(PAPER \d+|STUDY S\d+|FRINGE F\d+)(\s*\(Chapter|\s+—\s+|\s+\(Chapter)")
marks = [(m.start(), m.group(1), m.group(2)) for m in head_re.finditer(text)]
print("work heads found:", len(marks))
names = set()
per_work = {}
for idx, (pos, work, sep) in enumerate(marks):
    end = marks[idx+1][0] if idx+1 < len(marks) else len(text)
    seg = text[pos:end]
    got = []
    mA = re.match(re.escape(work) + r"\s+—\s+(.+?)\s*\(Chapter", seg)
    if mA:
        raw = mA.group(1)
        for part in re.split(r"\s+and\s+", raw):
            got.append(part.strip().rstrip(","))
    else:
        # block form: 'Name — ' items at segment start positions
        body = seg[len(work):]
        for m in re.finditer(r"(?:^|;\s*|\.\s+)([A-ZÀ-Þ][\w.'’\-]+(?:\s+[A-ZÀ-Þ][\w.'’\-]+){0,3})\s+—\s+", body):
            got.append(m.group(1).strip())
    per_work.setdefault(work, []).extend(got)
    if work.startswith("PAPER") or work.startswith("FRINGE"):
        names.update(got)
print("distinct names under PAPER/FRINGE heads:", len(names))
print("works with no names parsed:", [w for w, g in per_work.items() if not g][:20])
