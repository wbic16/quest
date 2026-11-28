#!/usr/bin/env python3
"""Fallback refs extraction for Paper 072 (named fallback;
moat-prep's refs leg returns 0 on unnumbered author-year
bibliographies -- backlog #1). Written fresh for THIS
paper's dialect: a reference block whose entries are
headed by an 'Author et al. (Year)' line (parenthesized
year, letter suffix allowed); each entry's paragraphs
are [authors] / [title] / [venue]. Emits the SPEC refs
shape (references: N; [i] key=... year=... arxiv=...;
first line). Key: arxiv:<id> where an arXiv ID stands in
the entry, else w:<first-author-surname>|<year>|<norm
title>."""
import re

text = open("paper.txt", encoding="utf-8").read()
lines = text.split("\n")
start = None
for i, l in enumerate(lines):
    if l.strip() == "References":
        start = i
        break
end = None
for i in range(start + 1, len(lines)):
    if lines[i].startswith("Appendix A"):
        end = i
        break
block = lines[start + 1:end]

HEAD = re.compile(r"^(.+?) \((\d{4})[a-z]?\)\s*$")
entries = []
cur = None
for l in block:
    m = HEAD.match(l.strip())
    if m:
        if cur:
            entries.append(cur)
        cur = {"head": l.strip(), "year": m.group(2), "lines": [l.strip()]}
    elif cur is not None:
        cur["lines"].append(l)
if cur:
    entries.append(cur)

def norm(s):
    s = s.lower()
    s = re.sub(r"[^a-z0-9 ]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()

out = [f"references: {len(entries)}"]
for i, e in enumerate(entries, 1):
    year = e["year"]
    full = " ".join(x.strip() for x in e["lines"] if x.strip())
    paras, p = [], []
    for x in e["lines"][1:]:
        if x.strip():
            p.append(x.strip())
        elif p:
            paras.append(" ".join(p)); p = []
    if p:
        paras.append(" ".join(p))
    authors_para = paras[0] if paras else ""
    title_para = paras[1] if len(paras) > 1 else ""
    first_author = authors_para.split(",")[0].split(" and ")[0].strip()
    surname = first_author.split()[-1].lower().strip(".") if first_author else ""
    ax = re.search(r"(?:abs/|arXiv:?)(\d{4}\.\d{4,5})", full)
    arxiv = ax.group(1) if ax else None
    ntitle = norm(title_para)
    key = f"arxiv:{arxiv}" if arxiv else f"w:{surname}|{year}|{ntitle}"
    out.append(f"[{i}] key={key} year={year} arxiv={arxiv if arxiv else '-'}")
    out.append(f"    {full[:160]}")
open("refs_fallback.txt", "w", encoding="utf-8").write("\n".join(out) + "\n")
print(f"{len(entries)} entries")
for i, e in enumerate(entries, 1):
    print(i, e["head"])
