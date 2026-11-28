#!/usr/bin/env python3
"""Extract named scrolls from research.phext to files in restructure-42/.
Usage: extract_scrolls.py <phext> <coord-prefix...>  (e.g. 1.1.1/1.1.1/1.1.5)
Writes scroll_<sanitized>.txt for each requested coordinate, plus prints sizes.
"""
import sys, pathlib
sys.path.insert(0, "/home/hatch/workspace/phext")
from parse_phext import parse

phext = sys.argv[1]
wanted = sys.argv[2:]
scrolls = dict(parse(phext))
out = pathlib.Path("/home/hatch/workspace/thirst-quest/restructure-42")
for w in wanted:
    text = scrolls.get(w)
    if text is None:
        print(f"MISSING {w}")
        continue
    name = "scroll_" + w.replace("/", "_").replace(".", "") + ".txt"
    (out / name).write_text(text, encoding="utf-8")
    print(f"{w}: {len(text)} chars -> {name}")
print(f"total scrolls: {len(scrolls)}")
