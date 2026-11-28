#!/usr/bin/env python3
"""Hand census of the two held HumanEvalPlus dataset states.
Counts per task: base_input, plus_input, total; contract presence.
Written for Paper 066's house check; the declarations read its output."""
import gzip, json, statistics, sys

for ver in ["v0.1.6", "v0.1.9"]:
    path = f"HumanEvalPlus-{ver}.jsonl.gz"
    rows = [json.loads(l) for l in gzip.open(path, "rt", encoding="utf-8")]
    keys = sorted(rows[0].keys())
    base = [len(r["base_input"]) for r in rows]
    plus = [len(r["plus_input"]) for r in rows]
    tot = [b + p for b, p in zip(base, plus)]
    contracts = sum(1 for r in rows if r.get("contract") and str(r["contract"]).strip())
    print(f"== {ver}: tasks={len(rows)} keys={keys}")
    for name, xs in [("base", base), ("plus", plus), ("total", tot)]:
        print(f"   {name}: avg={statistics.mean(xs):.4f} median={statistics.median(xs)} "
              f"min={min(xs)} max={max(xs)} sum={sum(xs)}")
    print(f"   contracts non-empty: {contracts}")
    print(f"   task_ids first/last: {rows[0]['task_id']} .. {rows[-1]['task_id']}")

# Per-task row indexes the checkfile's jsonl declarations read.
def emit(ver, rows, fname):
    with open(fname, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps({
                "task_id": r["task_id"],
                "base": len(r["base_input"]),
                "plus": len(r["plus_input"]),
                "total": len(r["base_input"]) + len(r["plus_input"]),
                # string form: the house harness's jsonl-intfield reads a
                # field whose STRING content is a bare integer (probe of
                # Paper 066's pass; JSON numbers count 0 -- recorded in
                # the pass's distillation as an instrument divergence).
                "contract": "1" if "$_CONTRACT_$" in (r.get("contract") or "") else "0",
            }) + "\n")

for ver, fname in [("v0.1.6", "task_rows_v016.jsonl"), ("v0.1.9", "task_rows_v019.jsonl")]:
    rows = [json.loads(l) for l in gzip.open(f"HumanEvalPlus-{ver}.jsonl.gz", "rt", encoding="utf-8")]
    emit(ver, rows, fname)
rows = [json.loads(l) for l in gzip.open("HumanEvalPlus-Mini-v0.1.9.jsonl.gz", "rt", encoding="utf-8")]
emit("mini", rows, "task_rows_mini.jsonl")
print("row indexes written")
