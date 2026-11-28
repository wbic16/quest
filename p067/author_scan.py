#!/usr/bin/env python3
"""Author check #75 legs 1-3 for Paper 067 (Li, Holtzman, Fried,
Liang, Eisner, Hashimoto, Zettlemoyer, Lewis).
Leg 1: held paper text scanned for Will's terms.
Leg 2: built tracker (before.phext) scanned for the eight names.
Leg 3: Will's Twitter archive scanned entire."""
import glob

NAMES = ["Xiang Lisa Li", "Lisa Li", "Ari Holtzman", "Daniel Fried",
         "Percy Liang", "Jason Eisner", "Tatsunori Hashimoto",
         "Luke Zettlemoyer", "Mike Lewis"]
SURNAMES = ["Li", "Holtzman", "Fried", "Liang", "Eisner",
            "Hashimoto", "Zettlemoyer", "Lewis"]
TERMS = ["phext", "phextura", "exocortex", "mirrorborn", "cyoa", "sbor",
         "bickford", "scroll", "coordinate"]

paper = open("paper.txt", encoding="utf-8").read().lower()
print(f"LEG 1 — paper.txt ({len(paper)} chars):")
for t in TERMS:
    print(f"  {t}: {paper.count(t)}")

trk = open("before.phext", encoding="utf-8").read()
print("LEG 2 — before.phext (the built tracker at P066 close):")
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
for n in NAMES + ["contrastive decoding", "open-ended text generation as optimization"]:
    print(f"  {n}: {low.count(n.lower())}")
