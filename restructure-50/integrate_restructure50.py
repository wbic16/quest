#!/usr/bin/env python3
"""Restructuring Pass #50 integration (Pass #49's shape, three edits).

E1: the pass's record at 1.1.5 (concept map and restructuring log),
    inserted before the Pass #49 record (the log's head).
E2a: the areas repair at 1.5.5 (the path) — Paper 093's entry head and
    body restored ahead of its surviving tail block.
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
TEXTS = pathlib.Path.home() / "workspace/thirst-quest/restructure-50/texts"
ENTRY_BUILDER_SHA = "9c60eb5f7587b822d58c3759a78d88516f7a52b5dc1d0fdb25cfdd2a352165da"


def main():
    src = BUILDER.read_bytes()
    sha = hashlib.sha256(src).hexdigest()
    assert sha == ENTRY_BUILDER_SHA, f"builder drift: {sha} != {ENTRY_BUILDER_SHA}"
    text = src.decode("utf-8")

    record = (TEXTS / "pass50_record.txt").read_text(encoding="utf-8")
    head93 = (TEXTS / "path93_head.txt").read_text(encoding="utf-8")
    path_entry = (TEXTS / "pass50_path_entry.txt").read_text(encoding="utf-8")

    # Assertions on the pass's own texts, from their written bytes.
    assert record.startswith("- Pass #50 (2026-11-25; standalone")
    assert "(i) 1.2.1059, the [n]-part of the" in record
    assert "(v) 1.2.1057, the homology groups" in record
    assert "Area repair, on the rule 16 audit:" in record
    assert "or 1080 canonical concepts." in record
    assert head93.startswith("23. Paper 093 (Chapter 111) —")
    assert head93.rstrip("\n").endswith("Eleven\nconcepts")
    assert "1.2.1041" not in head93  # the tail keeps its own crossing sentence
    assert path_entry.startswith("Restructuring Pass #50 — run as its")
    assert "Paper\n093's entry, which stood as a bare" in path_entry
    assert "Pass #51) falls due at" in path_entry
    assert path_entry.rstrip("\n").endswith("open at Q432.")

    # E1 — the record at the head of 1.1.5.
    a1 = "- Pass #49 (2026-11-25; standalone\npass — no taking-in;"
    assert text.count(a1) == 1, f"E1 anchor count {text.count(a1)}"
    text = text.replace(a1, record + a1, 1)

    # E2a — the repair: restore Paper 093's head+body ahead of its tail.
    a2a = ("(1.2.1034-1.2.1044), no revision,\n"
           "no foundation, five questions\n"
           "(Q418-Q422).")
    assert text.count(a2a) == 1, f"E2a anchor count {text.count(a2a)}"
    text = text.replace(a2a, head93.rstrip("\n") + "\n" + a2a, 1)

    # E2b — the pass's path entry replaces the standing NEXT block.
    a2b = ("NEXT: Restructuring Pass #50\n"
           "falls due before Paper 096 —\n"
           "the 1,060 canonical-concept line\n"
           "is crossed at this filing; the\n"
           "next paper is Paper 096;\n"
           "questions stand open at Q432.")
    assert text.count(a2b) == 1, f"E2b anchor count {text.count(a2b)}"
    text = text.replace(a2b, path_entry.rstrip("\n"), 1)

    BUILDER.write_text(text, encoding="utf-8")
    new_sha = hashlib.sha256(BUILDER.read_bytes()).hexdigest()
    print(f"integrated: builder sha256 now {new_sha}")


if __name__ == "__main__":
    main()
