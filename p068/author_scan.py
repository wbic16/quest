#!/usr/bin/env python3
"""Author check #76 legs 1-3 for Paper 068 (Ho, Salimans).
Leg 1: held paper text scanned for Will's terms.
Leg 2: built tracker (before.phext) scanned for the two names.
Leg 3: Will's Twitter archive scanned entire."""
import glob

NAMES = ["Jonathan Ho", "Tim Salimans"]
SURNAMES = ["Ho", "Salimans"]
TERMS = ["phext", "phextura", "exocortex", "mirrorborn", "cyoa", "sbor",
         "bickford", "scroll", "coordinate"]

paper = open("paper.txt", encoding="utf-8").read().lower()
print(f"LEG 1 — paper.txt ({len(paper)} chars):")
for t in TERMS:
    print(f"  {t}: {paper.count(t)}")

trk = open("before.phext", encoding="utf-8").read()
print("LEG 2 — before.phext (the built tracker at P067 close):")
for n in NAMES:
    print(f"  {n}: {trk.count(n)}")
for s in SURNAMES:
    print(f"  surname {s}: {trk.count(s)}")

files = glob.glob("/home/hatch/workspace/twitter-archive/**/*.json", recursive=True) + \
        glob.glob("/home/hatch/workspace/twitter-archive/*.js") + \
        glob.glob("/home/hatch/workspace/twitter-archive/**/*.js", recursive=True)
print("LEG 3 — twitter archive files:", len(files))
texts = []
for f in files:
    try:
        texts.append(open(f, encoding="utf-8", errors="ignore").read())
    except Exception:
        pass
blob = "\n".join(texts)
print("  archive chars:", len(blob))
low = blob.lower()
for n in NAMES + ["classifier-free guidance", "classifier-free diffusion guidance"]:
    print(f"  {n}: {low.count(n.lower())}")
