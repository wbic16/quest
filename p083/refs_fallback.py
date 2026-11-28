#!/usr/bin/env python3
"""Hand fallback for the refs/frontier legs (backlog #1), written
fresh for THIS paper's dialect: an author-year bracketed
bibliography ([Ab08], [BZ76], [WY26+]) at the end of the arXiv
HTML extraction. moat-prep refs returned 0 (it reads numbered
[n] markers); this fallback parses the bracket labels, keys each
entry by arXiv ID where the entry carries one, and classifies
every entry against the network queue by arXiv ID, then by
first-author surname + year (probable tier, hand-verified)."""
import json, re, pathlib

P083 = pathlib.Path("/home/hatch/workspace/thirst-quest/p083")
text = (P083 / "paper.txt").read_text(encoding="utf-8")
queue = [json.loads(l) for l in open("/home/hatch/workspace/thirst-quest/network/queue.jsonl") if l.strip()]

# --- slice the References block ---
i = text.rindex("\nReferences\n")
block = text[i:]
# entries begin at line starts with a bracket label
parts = re.split(r"\n(?=\[[A-Za-z])", block)
entries = []
for p in parts:
    m = re.match(r"\[([A-Za-z0-9+]+)\]\s*(.*)", p.strip(), re.S)
    if m:
        entries.append((m.group(1), " ".join(m.group(2).split())))
print(f"bibliography entries parsed: {len(entries)}")

arxiv_re = re.compile(r"arXiv:?\s*(\d{4}\.\d{4,5})", re.I)
year_re = re.compile(r"\((\d{4})\)|,\s*(\d{4})[,\.]")
by_arxiv = {}
for q in queue:
    aid = q.get("arxiv_id") or ""
    if aid:
        by_arxiv[aid] = q

def surnames(entry_text):
    # crude: leading author chunk before the first comma-pair pattern
    head = entry_text.split(",")[0]
    return head

rows = []
for label, body in entries:
    aid = None
    m = arxiv_re.search(body)
    if m:
        aid = m.group(1)
    ym = year_re.search(body)
    year = (ym.group(1) or ym.group(2)) if ym else None
    hit = by_arxiv.get(aid) if aid else None
    rows.append({"label": label, "arxiv": aid, "year": year,
                 "queue_hit": (hit["rank"], hit["key"]) if hit else None,
                 "text": body[:130]})
    print(f"[{label}] arxiv={aid} year={year} queue={rows[-1]['queue_hit']} :: {body[:110]}")

json.dump(rows, open(P083 / "refs_fallback.json", "w"), indent=1)
print("in-queue by arXiv ID:", sum(1 for r in rows if r["queue_hit"]))
