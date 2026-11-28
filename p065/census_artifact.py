#!/usr/bin/env python3
"""Paper 065 artifact census -- named hand work over the held deposit.
The pre-processor's census covers text files; a software deposit's
census (tree shape, task library, code surface) is computed here and
its numbers are what p065.check declares. Every count is printed
with the command-shape that produced it, so the record can be
re-run entire."""
import json, os, re, subprocess, sys

ROOT = "/home/hatch/workspace/thirst-quest/p065/artifact/EleutherAI-lm-evaluation-harness-c9bbec6"
OUT = "/home/hatch/workspace/thirst-quest/p065"

def sh(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True).stdout.strip()

print("== tree ==")
total = int(sh(f"find {ROOT} -type f | wc -l"))
print("total files:", total)
exts = {}
for line in sh(f"find {ROOT} -type f | sed 's/.*\\.//' | sort | uniq -c | sort -rn").splitlines():
    n, e = line.split()
    exts[e] = int(n)
for e in ("yaml", "json", "py", "md", "pkl", "yml"):
    print(f"ext .{e}:", exts.get(e, 0))

print("== task library ==")
task_yamls = sorted(sh(f"find {ROOT}/lm_eval/tasks -name '*.yaml'").splitlines())
print("task YAML files:", len(task_yamls))
import yaml
names, groups, bad = set(), set(), 0
for p in task_yamls:
    try:
        docs = list(yaml.safe_load_all(open(p, encoding="utf-8", errors="replace")))
    except Exception:
        bad += 1
        continue
    for d in docs:
        if not isinstance(d, dict):
            continue
        for key, acc in (("task", names), ("group", groups)):
            v = d.get(key)
            if isinstance(v, str):
                acc.add(v)
            elif isinstance(v, list):
                for x in v:
                    if isinstance(x, str):
                        acc.add(x)
print("task YAML files unparseable by a plain YAML reader (Jinja templates):", bad)
print("distinct task names:", len(names))
print("distinct group names:", len(groups))
dirs = sorted(d for d in os.listdir(f"{ROOT}/lm_eval/tasks")
              if os.path.isdir(f"{ROOT}/lm_eval/tasks/{d}"))
print("task directories:", len(dirs))
for probe in ("gsm8k", "aime", "humaneval", "mbpp", "olympiad"):
    hits = [p for p in task_yamls if probe in os.path.basename(p).lower()
            or probe in p.lower().split("/tasks/")[1].split("/")[0]]
    print(f"task files matching {probe!r}:", len(hits))

print("== code surface ==")
models = sorted(f for f in os.listdir(f"{ROOT}/lm_eval/models") if f.endswith(".py") and f != "__init__.py")
print("model backend modules:", len(models), models)
tests = sorted(f for f in os.listdir(f"{ROOT}/tests") if f.endswith(".py"))
print("test modules:", len(tests))
model_py = open(f"{ROOT}/lm_eval/api/model.py", encoding="utf-8").read()
print("model.py 'def loglikelihood' occurrences:", model_py.count("def loglikelihood"))
print("model.py 'def generate_until' occurrences:", model_py.count("def generate_until"))
task_py = open(f"{ROOT}/lm_eval/api/task.py", encoding="utf-8").read()
print("task.py 'OUTPUT_TYPE' occurrences:", task_py.count("OUTPUT_TYPE"))
print("task.py 'np.argmax(results / completion_len)' occurrences:",
      task_py.count("np.argmax(results / completion_len)"))
janitor = open(f"{ROOT}/lm_eval/decontamination/janitor.py", encoding="utf-8").read()
print("janitor.py 'ngram_n: int = 13' occurrences:", janitor.count("ngram_n: int = 13"))

print("== citation forms ==")
readme = open(f"{ROOT}/README.md", encoding="utf-8").read()
block = readme[readme.find("## Cite as"):]
author_line = [l for l in block.splitlines() if l.strip().startswith("author")][0]
readme_authors = [a.strip() for a in author_line.split("=", 1)[1].strip().strip("{}").split(" and ")]
print("README cite-block authors:", len(readme_authors))
bib = open(f"{ROOT}/CITATION.bib", encoding="utf-8").read()
bib_authors = bib.count(" and\n") + 1
print("CITATION.bib authors:", bib_authors)
zen = json.load(open(f"{OUT}/zenodo_v040.json"))
print("Zenodo record creators:", len(zen["metadata"]["creators"]))
print("Zenodo version:", zen["metadata"]["version"], "| date:", zen["metadata"]["publication_date"])
print("Zenodo file:", zen["files"][0]["key"], zen["files"][0]["size"], zen["files"][0]["checksum"])

# jsonl indexes for the check harness
def write_jsonl(fname, rows):
    with open(f"{OUT}/{fname}", "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")
write_jsonl("tasks_index.jsonl", [{"path": os.path.relpath(p, ROOT)} for p in task_yamls])
write_jsonl("task_names.jsonl", [{"task": n} for n in sorted(names)])
write_jsonl("task_groups.jsonl", [{"group": g} for g in sorted(groups)])
write_jsonl("task_dirs.jsonl", [{"dir": d} for d in dirs])
write_jsonl("backends.jsonl", [{"module": m} for m in models])
all_files = sh(f"find {ROOT} -type f").splitlines()
write_jsonl("all_files.jsonl", [{"path": os.path.relpath(p, ROOT)} for p in all_files])
print("jsonl indexes written")
