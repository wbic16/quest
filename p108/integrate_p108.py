#!/usr/bin/env python3
"""Paper 103 integration into build_research_phext.py.

Cogentic, 'Breaking the Square-Root Barrier for the Log-Rank
Conjecture' (cogentic_research_papers, google-research, 2026) —
a Will-directed test-filing, no queue rank. Chapter 121;
concepts 1.2.1120-1.2.1131; questions Q467-Q471; cluster BA
founded; author check #111. Mirrors integrate_p107.py.
"""
import hashlib
import re
import sys
from pathlib import Path

RT = Path.home() / "workspace" / "research-tracker"
P107 = Path.home() / "workspace" / "thirst-quest" / "p107"
P108 = Path.home() / "workspace" / "thirst-quest" / "p108"
BUILDER = RT / "build_research_phext.py"
EXPECTED_SHA = "be5c1fa9a01f7645a3e69de857cd76ae7adde89017921813b806ba42ba6392dc"

digest = hashlib.sha256(BUILDER.read_bytes()).hexdigest()
if digest != EXPECTED_SHA:
    sys.exit(f"STOP: builder hash {digest} != integrated state {EXPECTED_SHA}")

src = BUILDER.read_text(encoding="utf-8")
T = P108 / "texts"
T107 = P107 / "texts"


def text(name, base=T):
    return (base / name).read_text(encoding="utf-8")


def count(hay, needle):
    n = hay.count(needle)
    assert n == 1, f"anchor occurs {n}x (expected 1): {needle[:70]!r}"
    return n


def rep(s, old, new):
    count(s, old)
    return s.replace(old, new, 1)


# --- Chapter 121 entries (tuple kinds read from the LIVE builder's
# entries for Chapter 120: 1.1 chapter, 1.2-1.6 scroll, 2.1 section,
# 2.2 scroll, 3.1 section; concepts are ("scroll", body) 2-tuples) ---
CH = []
for kind, sec, fname in [
    ("chapter", "1.1", "ch121_11.txt"), ("scroll", "1.2", "ch121_12.txt"),
    ("scroll", "1.3", "ch121_13.txt"), ("scroll", "1.4", "ch121_14.txt"),
    ("scroll", "1.5", "ch121_15.txt"), ("scroll", "1.6", "ch121_16.txt"),
    ("section", "2.1", "ch121_21.txt"), ("scroll", "2.2", "ch121_22.txt"),
    ("section", "3.1", "ch121_31.txt"),
]:
    CH.append((kind, sec, text(fname).rstrip()))

CONCEPTS = [(n, text(f"c{n}.txt").rstrip()) for n in range(1120, 1132)]

# --- E1a: narrative header ---
src = rep(src,
          "# World-model narrative — v116 (after Paper 102, 2026-11-25)",
          "# World-model narrative — v117 (after Paper 103, 2026-11-25)")

# --- E1b: narrative append (Paper 102's paragraph read from p107) ---
old_narr = text("edit_narrative102.txt", T107).rstrip()
src = rep(src, old_narr,
          old_narr + "\n\n" + text("edit_narrative103.txt").rstrip())

# --- E2: source index append (the live builder's form carries no
# leading blank line on the Paper 102 entry — regen normalization;
# anchor and append in the live form) ---
_src102 = text("edit_srcindex102.txt", T107).rstrip().lstrip("\n")
src = rep(src, _src102,
          _src102 + text("edit_srcindex103.txt").rstrip().lstrip("\n"))

# --- E3: ledger append ---
src = rep(src,
          "at this filing, by one.",
          "at this filing, by one."
          + text("edit_ledger103.txt").rstrip())

# --- E4: clusters header ---
src = rep(src,
          "CLUSTERS (1119 canonical concepts after Paper 102)",
          "CLUSTERS (1131 canonical concepts after Paper 103)")

# --- E5: cluster BA founding, appended at the map scroll's tail ---
src = rep(src,
          "Standoff map for cluster AV (1.2.1107-1.2.1119): foundations 1.3.278-1.3.281 and 1.3.372.",
          "Standoff map for cluster AV (1.2.1107-1.2.1119): foundations 1.3.278-1.3.281 and 1.3.372."
          + text("edit_ba103.txt").rstrip())

# --- E6: machines prepend ---
src = rep(src,
          "Paper 102's machines (Chapter 120):",
          text("edit_machines103.txt").rstrip()
          + "\nPaper 102's machines (Chapter 120):")

# --- E7: tally whole-scroll replacement ---
old_tally = text("edit_tally102.txt", T107).rstrip()
new_tally = text("edit_tally103.txt").rstrip()
assert "awaiting a first drawing of the new shape." in old_tally
assert "awaiting a first drawing of the new shape." in new_tally
src = rep(src, old_tally, new_tally)

# --- E9: references append ---
src = rep(src,
          text("edit_ref102.txt", T107).rstrip(),
          text("edit_ref102.txt", T107).rstrip()
          + text("edit_ref103.txt").rstrip())

# --- E10: standoff line ---
src = rep(src,
          "and so on to 120.3.1 — 119 of them",
          "and so on to 121.3.1 — 120 of them")

# --- E11: path span (head preserved byte-exact, NEXT superseded) ---
i = src.index("32. Paper 102 (Chapter 120)")
k = src.index("open at Q466.", i) + len("open at Q466.")
_span = src[i:k]
_h = _span.index("\n\nNEXT:")
_head = _span[:_h]
assert _head.startswith("32. Paper 102 (Chapter 120)")
new_path = _head + "\n\n" + text("edit_path103.txt").rstrip()
src = src[:i] + new_path + src[k:]

# --- E12: researchers append ---
src = rep(src,
          text("edit_researchers102.txt", T107).rstrip(),
          text("edit_researchers102.txt", T107).rstrip()
          + text("edit_researchers103.txt").rstrip())

# --- E13: researchers count line ---
src = rep(src,
          "THE COUNT: 509 named researchers and six companies — 479\nacross the 102 papers and Fringe F001; 38 named for the studies",
          "THE COUNT: 509 named researchers, six companies and one machine author — 480\nacross the 103 papers and Fringe F001; 38 named for the studies")

# --- E15a: checks count ---
src = rep(src, "110 checks stand run", "111 checks stand run")

# --- E15b: checks list tail ---
src = rep(src,
          "100, 101 and 102, Studies S004,",
          "100, 101, 102 and 103, Studies S004,")

# --- E16: detection cases append ---
src = rep(src,
          text("edit_detection102.txt", T107).rstrip(),
          text("edit_detection102.txt", T107).rstrip()
          + text("edit_detection103.txt").rstrip())

# --- E17: drawing prepend (newest first) ---
src = rep(src,
          text("edit_drawing102.txt", T107).rstrip(),
          text("edit_drawing103.txt").rstrip() + "\n"
          + text("edit_drawing102.txt", T107).rstrip())

# --- E18: concepts before the Foundations section marker ---
marker = '    ("section", """# Foundations — the level-zero layer (charter rule 9)'
count(src, marker)
block = "".join(
    f'    ("scroll", """{body}"""),\n' for n, body in CONCEPTS)
src = src.replace(marker, block + marker, 1)

# --- E19: chapter tuples at the tail of SCROLLS (after 120.3.1) ---
tail_anchor = '    ("section", """# 120.3.1 — References and the frontier'
count(src, tail_anchor)
start = src.index(tail_anchor)
close = src.index('"""),', start) + len('"""),')
tuples = "".join(
    f'\n    ("{kind}", """{body}"""),' for kind, sec, body in CH)
src = src[:close] + tuples + src[close:]

BUILDER.write_text(src, encoding="utf-8")
print("integrated Paper 103: builder bytes", len(src.encode("utf-8")))
print("new builder sha256:",
      hashlib.sha256(BUILDER.read_bytes()).hexdigest())
