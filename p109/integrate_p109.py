#!/usr/bin/env python3
"""Paper 104 integration into build_research_phext.py.

Venkatesa Chandrasekaran, 'An algebraic quantization of gravity
from the null cone' (arXiv:2611.34924v1, 2026) — a Will-posted
ingestion, no queue rank. Chapter 122; concepts 1.2.1132-1.2.1145;
questions Q472-Q477; cluster BB founded; author check #112.
Mirrors integrate_p108.py, with the path edit in Pass #53's merged
form (one detailed entry, numbered 34, NEXT superseded in place).
"""
import hashlib
import sys
from pathlib import Path

RT = Path.home() / "workspace" / "research-tracker"
P108 = Path.home() / "workspace" / "thirst-quest" / "p108"
P109 = Path.home() / "workspace" / "thirst-quest" / "p109"
BUILDER = RT / "build_research_phext.py"
EXPECTED_SHA = "f72ae0937d33ced5ec9413de9eefcfceab0c526fe8bd4ce57d8b16610ce1d245"

digest = hashlib.sha256(BUILDER.read_bytes()).hexdigest()
if digest != EXPECTED_SHA:
    sys.exit(f"STOP: builder hash {digest} != integrated state {EXPECTED_SHA}")

src = BUILDER.read_text(encoding="utf-8")
T = P109 / "texts"
T108 = P108 / "texts"


def text(name, base=T):
    return (base / name).read_text(encoding="utf-8")


def count(hay, needle):
    n = hay.count(needle)
    assert n == 1, f"anchor occurs {n}x (expected 1): {needle[:70]!r}"
    return n


def rep(s, old, new):
    count(s, old)
    return s.replace(old, new, 1)


# --- Chapter 122 entries (tuple kinds read from the LIVE builder's
# entries for Chapter 121: 1.1 chapter, 1.2-1.6 scroll, 2.1 section,
# 2.2 scroll, 3.1 section; concepts are ("scroll", body) 2-tuples) ---
CH = []
for kind, sec, fname in [
    ("chapter", "1.1", "ch122_11.txt"), ("scroll", "1.2", "ch122_12.txt"),
    ("scroll", "1.3", "ch122_13.txt"), ("scroll", "1.4", "ch122_14.txt"),
    ("scroll", "1.5", "ch122_15.txt"), ("scroll", "1.6", "ch122_16.txt"),
    ("section", "2.1", "ch122_21.txt"), ("scroll", "2.2", "ch122_22.txt"),
    ("section", "3.1", "ch122_31.txt"),
]:
    CH.append((kind, sec, text(fname).rstrip()))

CONCEPTS = [(n, text(f"c{n}.txt").rstrip()) for n in range(1132, 1146)]

# --- E1a: narrative header ---
src = rep(src,
          "# World-model narrative — v117 (after Paper 103, 2026-11-25)",
          "# World-model narrative — v118 (after Paper 104, 2026-11-26)")

# --- E1b: narrative append (Paper 103's paragraph read from p108) ---
old_narr = text("edit_narrative103.txt", T108).rstrip()
src = rep(src, old_narr,
          old_narr + "\n\n" + text("edit_narrative104.txt").rstrip())

# --- E2: source index append (live form carries no separator) ---
_src103 = text("edit_srcindex103.txt", T108).rstrip().lstrip("\n")
src = rep(src, _src103,
          _src103 + text("edit_srcindex104.txt").rstrip().lstrip("\n"))

# --- E4: clusters header ---
src = rep(src,
          "CLUSTERS (1131 canonical concepts after Paper 103)",
          "CLUSTERS (1145 canonical concepts after Paper 104)")

# --- E5: cluster BB founding, appended at the map scroll's tail ---
src = rep(src,
          "1.2.716 remains J's only\nresident).",
          "1.2.716 remains J's only\nresident)."
          + text("edit_bb104.txt").rstrip())

# --- E6: machines prepend ---
src = rep(src,
          "Paper 103's machines (Chapter\n121):",
          text("edit_machines104.txt").rstrip()
          + "\nPaper 103's machines (Chapter\n121):")

# --- E7: tally whole-portion replacement ---
old_tally = text("edit_tally103.txt", T108).rstrip()
new_tally = text("edit_tally104.txt").rstrip()
assert "awaiting a first drawing of the new shape." in old_tally
assert "awaiting a first drawing of the new shape." in new_tally
src = rep(src, old_tally, new_tally)

# --- E9: references append ---
src = rep(src,
          text("edit_ref103.txt", T108).rstrip(),
          text("edit_ref103.txt", T108).rstrip()
          + text("edit_ref104.txt").rstrip())

# --- E9b: frontier narrative append (the form Pass #53 used) ---
src = rep(src,
          "the would-be pool now stands at 1,014.",
          "the would-be pool now stands at 1,014."
          + text("edit_frontier104.txt").rstrip())

# --- E10: standoff line ---
src = rep(src,
          "and so on to 121.3.1 — 120 of them",
          "and so on to 122.3.1 — 121 of them")

# --- E11: path — detailed entry 34 in place of the NEXT block,
# the NEXT superseded (Pass #53's merged convention) ---
next_old = ("NEXT: the next restructuring pass (Pass #54)\n"
            "falls due at Paper 130 or 1,140 canonical\n"
            "concepts; the next paper is Paper 104;\n"
            "questions stand open at Q471.")
src = rep(src, next_old, text("edit_path104.txt").rstrip())

# --- E12: researchers append ---
src = rep(src,
          text("edit_researchers103.txt", T108).rstrip(),
          text("edit_researchers103.txt", T108).rstrip()
          + text("edit_researchers104.txt").rstrip())

# --- E13: researchers count line ---
src = rep(src,
          "THE COUNT: 509 named researchers, six companies and one machine author — 480\nacross the 103 papers and Fringe F001; 38 named for the studies",
          "THE COUNT: 510 named researchers, six companies and one machine author — 481\nacross the 104 papers and Fringe F001; 38 named for the studies")

# --- E15a: checks count ---
src = rep(src, "111 checks stand run", "112 checks stand run")

# --- E15b: checks list tail ---
src = rep(src,
          "100, 101, 102 and 103, Studies S004,",
          "100, 101, 102, 103 and 104, Studies S004,")

# --- E16: detection cases append ---
src = rep(src,
          text("edit_detection103.txt", T108).rstrip(),
          text("edit_detection103.txt", T108).rstrip()
          + text("edit_detection104.txt").rstrip())

# --- E17: drawing prepend (newest first) ---
src = rep(src,
          text("edit_drawing103.txt", T108).rstrip(),
          text("edit_drawing104.txt").rstrip() + "\n"
          + text("edit_drawing103.txt", T108).rstrip())

# --- E18: concepts before the Foundations section marker ---
marker = '    ("section", """# Foundations — the level-zero layer (charter rule 9)'
count(src, marker)
block = "".join(
    f'    ("scroll", """{body}"""),\n' for n, body in CONCEPTS)
src = src.replace(marker, block + marker, 1)

# --- E19: chapter tuples at the tail of SCROLLS (after 121.3.1) ---
tail_anchor = '    ("section", """# 121.3.1 — References (19): the classical record'
count(src, tail_anchor)
start = src.index(tail_anchor)
close = src.index('"""),', start) + len('"""),')
tuples = "".join(
    f'\n    ("{kind}", """{body}"""),' for kind, sec, body in CH)
src = src[:close] + tuples + src[close:]

BUILDER.write_text(src, encoding="utf-8")
print("integrated Paper 104: builder bytes", len(src.encode("utf-8")))
print("new builder sha256:",
      hashlib.sha256(BUILDER.read_bytes()).hexdigest())
