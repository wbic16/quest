#!/usr/bin/env python3
"""Restructuring Pass #56 integration (Pass #55's shape, two edits —
no area repair was required this pass).

E1: the pass's record at 1.1.5, inserted before the Pass #55 record.
E2: the pass's path entry at 1.5.5, replacing the standing NEXT block
    (the entry carries the new NEXT block for Pass #57).

Every anchor asserted to occur exactly once on the original builder
text before any replacement; the builder's sha256 asserted against
the entry hash before anything is written (single-writer discipline).
"""
import hashlib
import pathlib

BUILDER = pathlib.Path.home() / "workspace/research-tracker/build_research_phext.py"
TEXTS = pathlib.Path.home() / "workspace/thirst-quest/restructure-56/texts"
ENTRY_BUILDER_SHA = "d4c9fb083ece8d779930ecdddcc00f1883666955e997467a3c35bf3d639e4947"

A1 = ("- Pass #55 (2026-11-26; standalone pass — no\n"
      "taking-in; concept-count trigger — 1,192")
A2 = ("NEXT: the next restructuring pass\n"
      "(Pass #56) stands due — the\n"
      "1,200-concept line was crossed at\n"
      "Paper 107 (the Paper 130 line\n"
      "stands); the next paper is Paper\n"
      "108; questions stand open at Q488.")


def main():
    src = BUILDER.read_bytes()
    sha = hashlib.sha256(src).hexdigest()
    assert sha == ENTRY_BUILDER_SHA, f"builder drift: {sha} != {ENTRY_BUILDER_SHA}"
    text = src.decode("utf-8")

    record = (TEXTS / "pass56_record.txt").read_text(encoding="utf-8")
    path_entry = (TEXTS / "pass56_path_entry.txt").read_text(encoding="utf-8")

    # Assertions on the pass's own texts, from their written bytes.
    assert record.startswith("- Pass #56 (2026-11-28; standalone")
    assert "(i) 1.2.1196, the truncated Hermite" in record
    assert "(v) 1.2.1198, the dyadic threshold ladder," in record
    assert "Areas audit, on the rule 16 audit:" in record
    assert "Paper 130 or 1240" in record
    assert record.rstrip("\n").endswith("canonical concepts.")
    assert path_entry.startswith("Restructuring Pass #56 — run as its")
    assert "Pass #57" in path_entry
    assert path_entry.rstrip("\n").endswith("at Q488.")

    # All anchors counted on the original text before any replacement.
    for name, a in [("E1", A1), ("E2", A2)]:
        assert text.count(a) == 1, f"{name} anchor count {text.count(a)}"

    text = text.replace(A1, record + A1, 1)                 # E1
    text = text.replace(A2, path_entry.rstrip("\n"), 1)     # E2

    BUILDER.write_text(text, encoding="utf-8")
    new_sha = hashlib.sha256(BUILDER.read_bytes()).hexdigest()
    print(f"integrated: builder sha256 now {new_sha}")


if __name__ == "__main__":
    main()
