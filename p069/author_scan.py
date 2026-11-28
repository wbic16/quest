#!/usr/bin/env python3
"""Author check #77 legs 1-3 for Paper 069 (Chen, Zhang, Hinton).
Leg 1: held paper text scanned for Will's terms.
Leg 2: built tracker (before.phext) scanned for the three names.
Leg 3: Will's Twitter archive scanned entire."""
import glob

NAMES = ["Ting Chen", "Ruixiang Zhang", "Geoffrey Hinton"]
SURNAMES = ["Chen", "Zhang", "Hinton"]
TERMS = ["phext", "phextura", "exocortex", "mirrorborn", "cyoa", "sbor",
         "bickford", "scroll", "coordinate"]

paper = open("paper.txt", encoding="utf-8").read().lower()
print(f"LEG 1 — paper.txt ({len(paper)} chars):")
for t in TERMS:
    print(f"  {t}: {paper.count(t)}")

trk = open("before.phext", encoding="utf-8").read()
print("LEG 2 — before.phext (the built tracker at P068 close):")
for n in NAMES:
    print(f"  {n}: {trk.count(n)}")
for s in SURNAMES:
    print(f"  surname {s}: {trk.count(s)}")
import re
for m in re.finditer(r".{60}Hinton.{60}", trk):
    print("  HINTON CTX:", m.group(0).replace("\n", " "))

files = glob.glob("/home/hatch/workspace/twitter-archive/**/*.json", recursive=True) + \
        glob.glob("/home/hatch/workspace/twitter-archive/*.js") + \
        glob.glob("/home/hatch/workspace/twitter-archive/**/*.js", recursive=True)
print("LEG 3 — twitter archive files:", len(files))
texts = []
for f in files:
    try:
        texts.append(open(f, encoding="utf-8", errors="ignore").read())
    except OSError:
        pass
blob = "\n".join(texts)
print(f"  archive chars: {len(blob)}")
for n in NAMES + ["analog bits", "bit diffusion", "self-conditioning"]:
    print(f"  {n}: {blob.count(n)}")
for m in re.finditer(r".{50}Hinton.{50}", blob):
    print("  HINTON CTX:", m.group(0).replace("\n", " "))
