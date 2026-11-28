#!/usr/bin/env python3
"""Author check #79 legs 1-3 for Paper 071 (Austin et al.,
'Program Synthesis with Large Language Models',
arXiv:2108.07732v1). Leg 1: held paper text scanned for
Will's terms. Leg 2: built tracker (before.phext) scanned
for all 11 names. Leg 3: Will's Twitter archive scanned."""
import glob, json

NAMES = json.load(open("authors.json"))
TERMS = ["phext", "phextura", "exocortex", "mirrorborn", "cyoa", "sbor",
         "bickford", "scroll", "coordinate"]

paper = open("paper.txt", encoding="utf-8").read().lower()
print(f"LEG 1 - paper.txt ({len(paper)} chars):")
for t in TERMS:
    print(f"  {t}: {paper.count(t)}")

trk = open("before.phext", encoding="utf-8").read()
print("LEG 2 - before.phext (the built tracker at P070 + Pass #40 close):")
for n in NAMES:
    c = trk.count(n)
    if c:
        print(f"  {n}: {c}")
print("  (names with zero standings not printed)")

files = glob.glob("/home/hatch/workspace/twitter-archive/**/*.json", recursive=True) + \
        glob.glob("/home/hatch/workspace/twitter-archive/*.js") + \
        glob.glob("/home/hatch/workspace/twitter-archive/**/*.js", recursive=True)
print("LEG 3 - twitter archive files:", len(files))
texts = []
for f in files:
    try:
        texts.append(open(f, encoding="utf-8", errors="ignore").read())
    except OSError:
        pass
blob = "\n".join(texts)
print(f"  archive chars: {len(blob)}")
for n in NAMES + ["mbpp", "mostly basic", "program synthesis", "mathqa"]:
    c = blob.count(n) + blob.count(n.lower())
    if c:
        print(f"  {n}: {c}")
print("  (zero-count names/phrases not printed)")
