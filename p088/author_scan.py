#!/usr/bin/env python3
"""Author check #94 legs 1-3 for Paper 086. Leg 1: held text scanned
for Will's terms. Leg 2: built tracker (before.phext) scanned for the
author's names. Leg 3: Will's Twitter archive scanned."""
import glob

NAMES = ["Noriyuki Abe", "Abe", "Generalized Jacquet modules of parabolically induced"]
TERMS = ["phext", "phextura", "exocortex", "mirrorborn", "cyoa", "sbor",
         "bickford", "scroll", "coordinate"]
paper = open("paper.txt", encoding="utf-8").read().lower()
print(f"LEG 1 - paper.txt ({len(paper)} chars):")
for t in TERMS:
    print(f"  {t}: {paper.count(t)}")
trk = open("before.phext", encoding="utf-8").read()
print("LEG 2 - before.phext (the built tracker at Paper 085 close):")
for n in NAMES + ["Jacquet modules", "abenori"]:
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
for n in ["Noriyuki Abe", "Jacquet module", "abenori", "Publ. Res. Inst. Math. Sci."]:
    print(f"  {n}: {blob.count(n)}")
