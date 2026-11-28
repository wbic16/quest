#!/usr/bin/env python3
"""Restructuring Pass #52 integration (Pass #51's shape, two edits).

E1: the pass's record at 1.1.5 (concept map and restructuring log),
    inserted before the Pass #51 record (the log's head).
E2: the pass's path entry at 1.5.5, replacing the standing NEXT block
    (which announced this pass) and closing with the new NEXT block.
    No repair edit this pass: the rule 16 audit found the path
    complete; its two tally observations stand on the record at 1.1.5.

Anchored replaces; every anchor asserted to occur exactly once; the
builder's sha256 asserted against the entry hash before anything is
written (single-writer discipline). Assertions on the pass's texts are
taken from the texts' own written bytes.
"""
import hashlib
import pathlib

BUILDER = pathlib.Path.home() / "workspace/research-tracker/build_research_phext.py"
TEXTS = pathlib.Path.home() / "workspace/thirst-quest/restructure-52/texts"
ENTRY_BUILDER_SHA = "384b59e6f479022e192b1bd64e5b0bacfa5ae8007560fcab4ca0ac863624b35a"


def main():
    src = BUILDER.read_bytes()
    sha = hashlib.sha256(src).hexdigest()
    assert sha == ENTRY_BUILDER_SHA, f"builder drift: {sha} != {ENTRY_BUILDER_SHA}"
    text = src.decode("utf-8")

    record = (TEXTS / "pass52_record.txt").read_text(encoding="utf-8")
    path_entry = (TEXTS / "pass52_path_entry.txt").read_text(encoding="utf-8")

    # Assertions on the pass's own texts, from their written bytes.
    assert record.startswith("- Pass #52 (2026-11-25; standalone")
    assert "(i) 1.2.1090, the comparison" in record
    assert "(v) 1.2.1105, the first-order law" in record
    assert "Areas audit, on the rule 16 audit:" in record
    assert record.rstrip("\n").endswith("or 1120 canonical concepts.")
    assert path_entry.startswith("Restructuring Pass #52 — run as its")
    assert "Pass #53) falls due at" in path_entry
    assert path_entry.rstrip("\n").endswith("open at Q461.")

    # E1 — the record at the head of 1.1.5.
    a1 = "- Pass #51 (2026-11-25; standalone\npass — no taking-in;"
    assert text.count(a1) == 1, f"E1 anchor count {text.count(a1)}"
    text = text.replace(a1, record + a1, 1)

    # E2 — the pass's path entry replaces the standing NEXT block.
    a2 = ("NEXT: the next restructuring pass (Pass #52) falls due "
          "now, at 1,106 canonical concepts; the next paper is "
          "Paper 102; questions stand open at Q461.")
    assert text.count(a2) == 1, f"E2 anchor count {text.count(a2)}"
    text = text.replace(a2, path_entry.rstrip("\n"), 1)

    BUILDER.write_text(text, encoding="utf-8")
    new_sha = hashlib.sha256(BUILDER.read_bytes()).hexdigest()
    print(f"integrated: builder sha256 now {new_sha}")


if __name__ == "__main__":
    main()
