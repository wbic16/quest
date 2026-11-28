#!/usr/bin/env python3
"""Fallback frontier classification for Paper 068 (named
fallback: moat-prep's refs leg returns 0 on this paper's
unnumbered author-year bibliography -- backlog #1 -- and its
frontier leg re-extracts refs from text, so it cannot consume
a refs file). Implements the SPEC/moat-prep rule set entire:
exact key, then arXiv, then surname candidates with the
title-token overlap gate (>= 0.6 of the QUEUE title's tokens,
year equal/missing/+/-1) for in-queue; overlap >= 0.25 flags
probable. Ref titles are normed from the entry text after the
'(year)' of the citation head, as the instrument does."""
import json
import re

# ---- parse the bibliography (same parse as extract_refs_fallback)
text = open("paper.txt", encoding="utf-8").read()
lines = text.split("\n")
start = next(i for i, l in enumerate(lines) if l.strip() == "References")
end = next(i for i in range(start + 1, len(lines)) if lines[i].startswith("Appendix A"))
block = lines[start + 1:end]
HEAD = re.compile(r"^(.+?)( et al\.)? \((\d{4})[a-z]?\)\s*$")
entries, cur = [], None
for l in block:
    m = HEAD.match(l.strip())
    if m:
        if cur:
            entries.append(cur)
        cur = {"head": l.strip(), "year": m.group(3), "lines": [l.strip()]}
    elif cur is not None:
        cur["lines"].append(l)
if cur:
    entries.append(cur)

def norm(s):
    out, last_space = [], True
    for c in s:
        if c.isalnum():
            out.append(c.lower()); last_space = False
        elif not last_space:
            out.append(" "); last_space = True
    return "".join(out).strip()

def first_surname(authors):
    first = authors.split(" and ")[0].split(",")[0]
    if "," in authors:
        head = authors.split(",")[0].strip()
        words = head.split()
        if len(words) == 1 and len(words[0]) > 1:
            return words[0].lower()
    surname = ""
    for w in first.split():
        w = w.strip(".,;:()")
        w2 = "".join(c for c in w if c.isalpha() or c in "-'")
        w2 = w.strip("".join(c for c in w if not c.isalpha()))
        if len(w2) > 1 and w2[0].isupper():
            surname = w2
    return surname.lower()

refs = []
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
    ap = re.sub(r"\.?\s*\d{4}\.?$", "", authors_para).strip()
    first_author = ap.split(",")[0].split(" and ")[0].strip()
    surname = first_author.split()[-1].lower().strip(".") if first_author else ""
    ax = re.search(r"(?:abs/|arXiv:?)(\d{4}\.\d{4,5})", full)
    arxiv = ax.group(1) if ax else None
    ntitle = norm(title_para)
    key = f"arxiv:{arxiv}" if arxiv else f"w:{surname}|{year}|{ntitle}"
    # ref title text: everything after '(year)' in the head, per
    # author_seg_end on the entry's full text
    seg = full.find(f"({year})")
    reftitle = norm(full[seg + len(year) + 2:]) if seg >= 0 else norm(full)
    refs.append({"seq": i, "key": key, "year": year, "arxiv": arxiv,
                 "surname": surname, "reftitle": reftitle, "head": e["head"]})

# ---- queue index
queue = [json.loads(l) for l in open("../network/queue.jsonl") if l.strip()]
by_key, by_arxiv, by_surname = {}, {}, {}
for q in queue:
    by_key.setdefault(q["key"], q)
    if q.get("arxiv_id"):
        by_arxiv.setdefault(q["arxiv_id"], q)
    if q["key"].startswith("arxiv:"):
        by_arxiv.setdefault(q["key"][6:], q)
    if q.get("authors") and q.get("title"):
        dk = (f"arxiv:{q['arxiv_id']}" if q.get("arxiv_id")
              else f"w:{first_surname(q['authors'])}|{q.get('year') or ''}|{norm(q['title'])}")
        by_key.setdefault(dk, q)
    if q.get("authors"):
        by_surname.setdefault(first_surname(q["authors"]), []).append(q)
max_rank = max(q["rank"] for q in queue)

n_in = n_prob = n_new = 0
out = []
for r in refs:
    if r["key"] in by_key:
        q = by_key[r["key"]]
        n_in += 1
        out.append(f"[{r['seq']}] in-queue rank {q['rank']} status {q['status']} — {r['key']}")
        continue
    if r["arxiv"] and r["arxiv"] in by_arxiv:
        q = by_arxiv[r["arxiv"]]
        n_in += 1
        out.append(f"[{r['seq']}] in-queue rank {q['rank']} status {q['status']} — arxiv:{r['arxiv']}")
        continue
    matched = probable = None
    ref_tokens = set(r["reftitle"].split())
    for q in by_surname.get(r["surname"], []):
        qy = str(q.get("year") or "")
        yr = r["year"]
        year_ok = (not yr or not qy or yr == qy
                   or abs(int(yr) - int(qy)) <= 1 if (yr and qy) else True)
        if q.get("title"):
            q_tokens = set(norm(q["title"]).split())
            if q_tokens:
                inter = len(ref_tokens & q_tokens)
                overlap = inter / len(q_tokens)
                if overlap >= 0.6 and year_ok:
                    matched = q
                    break
                if probable is None and overlap >= 0.25:
                    probable = q
    if matched:
        n_in += 1
        out.append(f"[{r['seq']}] in-queue rank {matched['rank']} status {matched['status']} — surname+year+title match")
    elif probable:
        n_prob += 1
        out.append(f"[{r['seq']}] probable rank {probable['rank']} status {probable['status']} — {r['key']}")
    else:
        n_new += 1
        out.append(f"[{r['seq']}] new would-be-rank {max_rank + n_new} — {r['key']}")
out.append(f"summary: {len(refs)} references: {n_in} in-queue, {n_prob} probable, {n_new} new")
open("frontier_fallback.txt", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("\n".join(out))
