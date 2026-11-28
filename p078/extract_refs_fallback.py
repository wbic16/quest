#!/usr/bin/env python3
"""Refs fallback for Paper 078 (backlog #1): the held text's
bibliography is unnumbered author-year form, on which the
pre-processor's refs leg returns 0. This fallback parses the
References block of paper.txt by its heading lines ('Surname
(year)' / 'Surname et al. (year)' / 'Surname and Surname
(year)', the year carrying a letter suffix where the work
prints one -- 2018a, 2018b), then classifies each entry
against queue.jsonl on (first-author surname, year),
printing every candidate for hand verification."""
import json, re

text = open("paper.txt", encoding="utf-8").read().replace("\xa0", " ")
start = text.index("\nReferences\n")
end = text.index("\nAppendix A Appendix A: Question Sources")
block = text[start:end]
lines = [l.strip() for l in block.split("\n")]
heads = []
for i, l in enumerate(lines):
    m = re.match(r"^([A-Z][A-Za-z'’.-]+)( et al\.| and [A-Z][A-Za-z'’.-]+)? \((\d{4})([a-z]?)\)$", l)
    if m:
        heads.append((i, m.group(1), int(m.group(3)), m.group(4)))
print(f"{len(heads)} reference headings")
refs = []
for j, (i, surname, year, suffix) in enumerate(heads):
    nxt = heads[j + 1][0] if j + 1 < len(heads) else len(lines)
    body = " ".join(x for x in lines[i + 1:nxt] if x)
    refs.append((surname, year, suffix, body))
    print(f"[{j+1}] {surname} ({year}{suffix}) — {body[:110]}")

queue = [json.loads(l) for l in open("../network/queue.jsonl", encoding="utf-8")]
print("\n=== classification candidates (surname+year in queue) ===")
for surname, year, suffix, body in refs:
    cands = [q for q in queue
             if q.get("authors") and q["authors"].split(",")[0].strip().split()[-1].lower() == surname.lower()
             and q["year"] == year]
    tag = "; ".join(f"rank {q['rank']} [{q['status']}] {q['title'][:70]}" for q in cands) or "NO QUEUE CANDIDATE"
    print(f"{surname} ({year}{suffix}): {tag}")
