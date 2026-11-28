#!/usr/bin/env python3
"""Paper 065 author check #73, legs 1-3 (held artifact, built tracker,
Twitter archive). Leg 4 is the open web, run separately."""
import glob, json, os, re

AUTHORS = ["Leo Gao", "Jonathan Tow", "Baber Abbasi", "Stella Biderman",
           "Sid Black", "Anthony DiPofi", "Charles Foster", "Laurence Golding",
           "Jeffrey Hsu", "Alain Le Noac'h", "Haonan Li", "Kyle McDonell",
           "Niklas Muennighoff", "Chris Ociepa", "Jason Phang", "Laria Reynolds",
           "Hailey Schoelkopf", "Aviya Skowron", "Lintang Sutawika", "Eric Tang",
           "Anish Thite", "Ben Wang", "Kevin Wang", "Andy Zou"]
TERMS = ["phext", "phextura", "Exocortex", "Mirrorborn", "CYOA", "SBOR",
         "Bickford", "coordinate", "scroll"]

ROOT = "/home/hatch/workspace/thirst-quest/p065/artifact/EleutherAI-lm-evaluation-harness-c9bbec6"
print("== leg 1: held artifact ==")
counts = {t: 0 for t in TERMS}
scroll_files = {}
for dp, _, fns in os.walk(ROOT):
    for fn in fns:
        p = os.path.join(dp, fn)
        try:
            text = open(p, encoding="utf-8", errors="strict").read()
        except Exception:
            continue
        for t in TERMS:
            c = text.count(t)
            if c:
                counts[t] += c
                if t == "scroll":
                    scroll_files[os.path.relpath(p, ROOT)] = c
for t in TERMS:
    print(f"  {t!r}: {counts[t]}")
print("  'scroll' by file (top):", dict(sorted(scroll_files.items(), key=lambda kv: -kv[1])[:6]))

print("== leg 2: built tracker (before.phext, whitespace-flattened) ==")
flat = re.sub(r"\s+", " ", open("/home/hatch/workspace/thirst-quest/p065/before.phext",
                                 encoding="utf-8").read())
for a in AUTHORS:
    print(f"  {a}: {flat.count(a)}")
for s in ("Biderman", "Gao", "Muennighoff", "Sutawika", "Schoelkopf", "Phang", "Zou"):
    print(f"  surname {s}: {flat.count(s)}")

print("== leg 3: Twitter archive ==")
texts = []
base = "/home/hatch/workspace/twitter-archive"
for pat in ("**/*.json", "**/*.jsonl", "**/*.txt", "**/*.csv"):
    for p in glob.glob(os.path.join(base, pat), recursive=True):
        try:
            texts.append(open(p, encoding="utf-8", errors="replace").read())
        except Exception:
            pass
blob = "\n".join(texts)
print("  archive files read:", len(texts), "chars:", len(blob))
for a in AUTHORS:
    c = blob.count(a)
    if c:
        print(f"  {a}: {c}")
print("  title 'A framework for few-shot language model evaluation':",
      blob.count("A framework for few-shot language model evaluation"))
print("  'lm-evaluation-harness':", blob.count("lm-evaluation-harness"),
      "| 'lm_eval':", blob.count("lm_eval"), "| 'EleutherAI':", blob.count("EleutherAI"))
