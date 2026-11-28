#!/usr/bin/env python3
"""Fallback refs extraction for Paper 074 (named fallback;
moat-prep's refs leg returns 0 on unnumbered author-year
bibliographies -- backlog #1). Written fresh for THIS
paper's dialect: a LaTeXML bibliography whose entries are
headed by a literal '[\\citeauthoryear<Authors><Year>]'
line; each entry's paragraphs are [authors] / [year] /
[title] / [venue]. Emits the SPEC refs shape (references:
N; [i] key=... year=... arxiv=...; first line). Key:
arxiv:<id> where an arXiv ID stands in the entry, else
w:<first-author-surname>|<year>|<norm title>."""
import re

text = open("paper.txt", encoding="utf-8").read()
lines = text.split("\n")
start = next(i for i, l in enumerate(lines) if l.strip() == "References")
end = next(i for i in range(start + 1, len(lines))
           if lines[i].startswith("Experimental support"))
block = lines[start + 1:end]

HEAD = re.compile(r"\[\\citeauthoryear(.*?)\]", re.S)
blocktext = "\n".join(block)
heads = list(HEAD.finditer(blocktext))
entries = []
for j, m in enumerate(heads):
    seg_end = heads[j + 1].start() if j + 1 < len(heads) else len(blocktext)
    seg = blocktext[m.end():seg_end]
    ym = re.search(r"(\d{4})[a-z]?\s*$", m.group(1).strip())
    entries.append({"head": m.group(0).replace("\n", " "),
                    "year": ym.group(1),
                    "lines": seg.split("\n")})

def norm(s):
    s = s.lower()
    s = re.sub(r"[^a-z0-9 ]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()

def paras_of(e):
    paras, p = [], []
    for x in e["lines"][1:]:
        if x.strip():
            p.append(x.strip())
        elif p:
            paras.append(" ".join(p)); p = []
    if p:
        paras.append(" ".join(p))
    return paras

out = [f"references: {len(entries)}"]
for i, e in enumerate(entries, 1):
    year = e["year"]
    full = " ".join(x.strip() for x in e["lines"] if x.strip())
    paras = paras_of(e)
    authors_para = paras[0] if paras else ""
    rest = paras[1:]
    if rest and re.fullmatch(r"\d{4}[a-z]?\.", rest[0]):
        rest = rest[1:]
    title_para = rest[0] if rest else ""
    surname = authors_para.split(",")[0].strip().split()[-1].lower() \
        if authors_para else ""
    ax = re.search(r"(?:abs/|arXiv:?)(\d{4}\.\d{4,5})", full)
    arxiv = ax.group(1) if ax else None
    ntitle = norm(title_para)
    key = f"arxiv:{arxiv}" if arxiv else f"w:{surname}|{year}|{ntitle}"
    out.append(f"[{i}] key={key} year={year} arxiv={arxiv if arxiv else '-'}")
    out.append(f"    {full[:160]}")
open("refs_fallback.txt", "w", encoding="utf-8").write("\n".join(out) + "\n")
print(f"{len(entries)} entries")
for i, e in enumerate(entries, 1):
    print(i, e["head"], "->", paras_of(e)[0][:40] if paras_of(e) else "")
