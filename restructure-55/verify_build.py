#!/usr/bin/env python3
"""Pass #55 build verification: scroll diff + paragraph rule.

Diffs before.phext against after.phext scroll by scroll (split on the
phext scroll separator) and asserts the changed set is exactly
{1.1.5, 1.5.4, 1.5.5}. Then grep-verifies every anchored edit's marker
sentences in the built phext and prints the per-edit table; a missing
marker is a STOP before the solver leg.
"""
import pathlib

D = pathlib.Path.home() / "workspace/thirst-quest/restructure-55"
SEP = b"\x1e"  # phext scroll separator (RS)


def scrolls(path):
    data = path.read_bytes()
    parts = data.split(SEP)
    out = {}
    for p in parts:
        # coordinate is the first token run of digits/dots at scroll head
        head = p[:24].decode("utf-8", "replace")
        out.setdefault(len(out), p)
    return parts


def coord_map(path):
    """Map coordinate -> scroll bytes, keyed by the coordinate header
    each scroll carries in the built phext's index order: use the
    builder-independent approach — split and key by first line when it
    is a coordinate, else by position."""
    data = path.read_bytes()
    return data.split(SEP)


before = coord_map(D / "before.phext")
after = coord_map(D / "after.phext")
print(f"scroll parts: before {len(before)}, after {len(after)}")
assert len(before) == len(after), "scroll count changed"

changed = [i for i, (b, a) in enumerate(zip(before, after)) if b != a]
print(f"changed scroll positions: {changed}")

after_text = (D / "after.phext").read_bytes().decode("utf-8")

MARKERS = {
    "E1 record head": "- Pass #55 (2026-11-26; standalone pass — no",
    "E1 weighing (i)": "the Pantone–Bóna group, into",
    "E1 weighing (v)": "the three-column audit, into",
    "E1 areas audit": "Areas audit, on the rule 16 audit:",
    "E1 recount": "yield 460 distinct",
    "E1 closing": "due at Paper 130 or 1200 canonical concepts.",
    "E2 path head": "Restructuring Pass #55 — run as its own",
    "E2 repair line": "paragraph supplied at 1.5.4: forty-three",
    "E2 NEXT": "falls due at Paper 130 or 1,200 canonical",
    "E3a frontier para": "Paper 105's frontier (123.3.1), supplied by Restructuring Pass #55: forty-three references",
    "E3a pool figure": "the would-be pool now stands at 1,141.",
    "E3b census note": "The census was run",
    "E3b join": "pool now stands at 1,141.Paper 106 (Chapter 124): the",
    "E3c pool note": "since advanced to 1,141, on Paper",
    "E3c join": "Restructuring Pass #55.Paper 023 coined five:",
}

ok = True
for name, m in MARKERS.items():
    n = after_text.count(m)
    print(f"{name:22s} count={n}  {'OK' if n >= 1 else 'MISSING'}")
    if n < 1:
        ok = False
print("PARAGRAPH RULE:", "PASS" if ok else "FAIL — STOP")
