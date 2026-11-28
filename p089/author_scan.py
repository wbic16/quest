#!/usr/bin/env python3
"""Author check #95 legs 1-3 for Paper 087. Leg 1: held text scanned
for Will's terms. Leg 2: built tracker (before.phext) scanned for the
authors' names. Leg 3: Will's Twitter archive scanned."""
import glob

NAMES = ["Avraham Aizenbud", "Dmitry Gourevitch", "Aizenbud", "Gourevitch",
         "Schwartz functions on Nash manifolds"]
TERMS = ["phext", "phextura", "exocortex", "mirrorborn", "cyoa", "sbor",
         "bickford", "scroll", "coordinate"]
paper = open("paper.txt", encoding="utf-8").read().lower()
print(f"LEG 1 - paper.txt ({len(paper)} chars):")
for t in TERMS:
    print(f"  {t}: {paper.count(t)}")
trk = open("before.phext", encoding="utf-8").read()
print("LEG 2 - before.phext (the built tracker at Paper 086 close):")
for n in NAMES:
    print(f"  {n}: {trk.count(n)}")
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
for n in ["Aizenbud", "Gourevitch", "Nash manifold", "Schwartz functions on Nash"]:
    print(f"  {n}: {blob.count(n)}")
