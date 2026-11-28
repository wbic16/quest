#!/usr/bin/env python3
"""Author check #74 legs 1-3 for Paper 066 (Liu, Xia, Wang, Zhang).
Leg 1: held paper text scanned for Will's terms.
Leg 2: built tracker (before.phext) scanned for the four names + surnames.
Leg 3: Will's Twitter archive scanned entire."""
import re, glob, json

NAMES = ["Jiawei Liu", "Chunqiu Steven Xia", "Chunqiu Xia", "Yuyao Wang",
         "Lingming Zhang"]
TERMS = ["phext", "phextura", "exocortex", "mirrorborn", "cyoa", "sbor",
         "bickford", "scroll", "coordinate"]

paper = open("paper.txt", encoding="utf-8").read().lower()
print("LEG 1 — paper.txt (59,508 chars):")
for t in TERMS:
    print(f"  {t}: {paper.count(t)}")

trk = open("before.phext", encoding="utf-8").read()
print("LEG 2 — before.phext (the built tracker at P065 close):")
for n in NAMES:
    print(f"  {n}: {trk.count(n)}")
for s in ["Liu", "Xia", "Wang", "Zhang"]:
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
for n in NAMES + ["evalplus", "humaneval+", "is your code generated"]:
    print(f"  {n}: {low.count(n.lower())}")
