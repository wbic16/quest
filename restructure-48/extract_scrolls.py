#!/usr/bin/env python3
"""Extract scrolls from research.phext by coordinate prefix.
Usage: extract_scrolls.py <phext> <coord...> — prints each scroll
with its coordinate header. Coordinates in 9D form a.b.c/d.e.f/g.h.i
or compact section form like 1.2.947 (meaning 1.1.1/1.1.1/1.2.947)."""
import sys
sys.path.insert(0, "/home/hatch/workspace/phext")
from parse_phext import parse

def norm(c):
    parts = c.replace("/", ".").split(".")
    if len(parts) == 3:  # section form 1.2.947 -> 1.1.1/1.1.1/1.2.947
        return (1, 1, 1, 1, 1, 1, int(parts[0]), int(parts[1]), int(parts[2]))
    return tuple(int(x) for x in parts)

def main():
    path = sys.argv[1]
    wanted = [norm(c) for c in sys.argv[2:]]
    scrolls = {tuple(int(x) for x in coord.replace("/", ".").split(".")): text
               for coord, text in parse(path)} if False else {}
    for coord, text in parse(path):
        key = tuple(int(x) for x in coord.replace("/", ".").split("."))
        scrolls[key] = text
    for w in wanted:
        t = scrolls.get(w)
        label = "/".join(".".join(str(x) for x in w[i:i+3]) for i in (0, 3, 6))
        print(f"===== {label} =====")
        print(t if t is not None else "<<NOT FOUND>>")
        print()

if __name__ == "__main__":
    main()
