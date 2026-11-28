#!/usr/bin/env python3
"""Restructuring Pass #54 integration (Pass #53's shape, two edits).

E1: the pass's record at 1.1.5, inserted before the Pass #53 record.
E2: the pass's path entry at 1.5.5, replacing the standing NEXT block.

No repairs this pass — the rule 16 audit found no defect.
Every anchor asserted to occur exactly once on the original builder
text before any replacement; the builder's sha256 asserted against
the entry hash before anything is written (single-writer discipline).
"""
import hashlib
import pathlib

BUILDER = pathlib.Path.home() / "workspace/research-tracker/build_research_phext.py"
TEXTS = pathlib.Path.home() / "workspace/thirst-quest/restructure-54/texts"
ENTRY_BUILDER_SHA = "96f38b00fd332c877d188e93094cabe18bf3a1d3e17bd171ab1cd723470461ad"

A1 = "- Pass #53 (2026-11-25; standalone pass — no\ntaking-in; concept-count trigger — 1,131"
A2 = ("NEXT: Restructuring Pass #54\nSTANDS DUE — the 1,140-concept\n"
      "line was crossed at this filing\n(1.2.1140), and the pass is not\n"
      "run by this filing; the next\npaper is Paper 105; questions\n"
      "stand open at Q477.")


def main():
    src = BUILDER.read_bytes()
    sha = hashlib.sha256(src).hexdigest()
    assert sha == ENTRY_BUILDER_SHA, f"builder drift: {sha} != {ENTRY_BUILDER_SHA}"
    text = src.decode("utf-8")

    record = (TEXTS / "pass54_record.txt").read_text(encoding="utf-8")
    path_entry = (TEXTS / "pass54_path_entry.txt").read_text(encoding="utf-8")

    # Assertions on the pass's own texts, from their written bytes.
    assert record.startswith("- Pass #54 (2026-11-26; standalone")
    assert "(i) 1.2.1133, the gravitational clock, into" in record
    assert "(v) 1.2.1136, the algebra of observables\nfrom action deformations, into 1.2.1034," in record
    assert "Areas audit, on the rule 16 audit:" in record
    assert record.rstrip("\n").endswith("canonical concepts.")
    assert "Paper 130 or 1160" in record
    assert path_entry.startswith("Restructuring Pass #54 — run as its")
    assert "Pass #55" in path_entry
    assert path_entry.rstrip("\n").endswith("open at Q477.")

    # All anchors counted on the original text before any replacement.
    for name, a in [("E1", A1), ("E2", A2)]:
        assert text.count(a) == 1, f"{name} anchor count {text.count(a)}"

    text = text.replace(A1, record + A1, 1)              # E1
    text = text.replace(A2, path_entry.rstrip("\n"), 1)  # E2

    BUILDER.write_text(text, encoding="utf-8")
    new_sha = hashlib.sha256(BUILDER.read_bytes()).hexdigest()
    print(f"integrated: builder sha256 now {new_sha}")


if __name__ == "__main__":
    main()
