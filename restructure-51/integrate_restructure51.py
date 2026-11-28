#!/usr/bin/env python3
"""Restructuring Pass #51 integration (Pass #50's shape, three edits).

E1: the pass's record at 1.1.5 (concept map and restructuring log),
    inserted before the Pass #50 record (the log's head).
E2a: the areas repair at 1.5.5 (the path) — Paper 097's and Paper 098's
    entries, absent entire, restored ahead of entry 29 (Paper 099).
E2b: the pass's path entry at 1.5.5, replacing the standing NEXT block
    (which announced this pass) and closing with the new NEXT block.

Anchored replaces; every anchor asserted to occur exactly once; the
builder's sha256 asserted against the entry hash before anything is
written (single-writer discipline). Assertions on the pass's texts are
taken from the texts' own written bytes.
"""
import hashlib
import pathlib

BUILDER = pathlib.Path.home() / "workspace/research-tracker/build_research_phext.py"
TEXTS = pathlib.Path.home() / "workspace/thirst-quest/restructure-51/texts"
ENTRY_BUILDER_SHA = "188a80c7ebe73b1698bc3dfd918fb84fe299a9a7bd3f2bc8e6c735f411a5977c"


def main():
    src = BUILDER.read_bytes()
    sha = hashlib.sha256(src).hexdigest()
    assert sha == ENTRY_BUILDER_SHA, f"builder drift: {sha} != {ENTRY_BUILDER_SHA}"
    text = src.decode("utf-8")

    record = (TEXTS / "pass51_record.txt").read_text(encoding="utf-8")
    entries = (TEXTS / "path97_98_entries.txt").read_text(encoding="utf-8")
    path_entry = (TEXTS / "pass51_path_entry.txt").read_text(encoding="utf-8")

    # Assertions on the pass's own texts, from their written bytes.
    assert record.startswith("- Pass #51 (2026-11-25; standalone")
    assert "(i) 1.2.1074, finite generation" in record
    assert "(v) 1.2.1080, Levi decompositions" in record
    assert "Area repair, on the rule 16 audit:" in record
    assert record.rstrip("\n").endswith("or 1100 canonical concepts.")
    assert entries.startswith("27. Paper 097 (Chapter 115) —")
    assert "28. Paper 098 (Chapter 116) —" in entries
    assert entries.rstrip("\n").endswith("crossed at this filing.")
    assert path_entry.startswith("Restructuring Pass #51 — run as its")
    assert "Pass #52) falls due at" in path_entry
    assert path_entry.rstrip("\n").endswith("open at Q452.")

    # E1 — the record at the head of 1.1.5.
    a1 = "- Pass #50 (2026-11-25; standalone\npass — no taking-in;"
    assert text.count(a1) == 1, f"E1 anchor count {text.count(a1)}"
    text = text.replace(a1, record + a1, 1)

    # E2a — the repair: restore entries 27 and 28 ahead of entry 29.
    a2a = "29. Paper 099 (Chapter 117) —"
    assert text.count(a2a) == 1, f"E2a anchor count {text.count(a2a)}"
    text = text.replace(a2a, entries.rstrip("\n") + "\n\n" + a2a, 1)

    # E2b — the pass's path entry replaces the standing NEXT block.
    a2b = ("NEXT: the next restructuring pass (Pass #51) falls due "
           "before Paper 100 (the concept line of 1,080 set by Pass #50 "
           "is crossed); the next paper is Paper 100; questions stand "
           "open at Q452.")
    assert text.count(a2b) == 1, f"E2b anchor count {text.count(a2b)}"
    text = text.replace(a2b, path_entry.rstrip("\n"), 1)

    BUILDER.write_text(text, encoding="utf-8")
    new_sha = hashlib.sha256(BUILDER.read_bytes()).hexdigest()
    print(f"integrated: builder sha256 now {new_sha}")


if __name__ == "__main__":
    main()
