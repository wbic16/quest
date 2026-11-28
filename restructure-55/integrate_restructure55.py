#!/usr/bin/env python3
"""Restructuring Pass #55 integration (Pass #54's shape, five edits).

E1: the pass's record at 1.1.5, inserted before the Pass #54 record.
E2: the pass's path entry at 1.5.5, replacing the standing NEXT block.
E3a: the area repair at 1.5.4 — Paper 105's frontier paragraph,
    supplied in the narrative after Paper 104's paragraph.
E3b: Paper 105's held-text entry at 1.5.4 annotated with the census.
E3c: Paper 106's held-text entry at 1.5.4 annotated with the pool's
    advance to 1,141.

Every anchor asserted to occur exactly once on the original builder
text before any replacement; the builder's sha256 asserted against
the entry hash before anything is written (single-writer discipline).
"""
import hashlib
import pathlib

BUILDER = pathlib.Path.home() / "workspace/research-tracker/build_research_phext.py"
TEXTS = pathlib.Path.home() / "workspace/thirst-quest/restructure-55/texts"
ENTRY_BUILDER_SHA = "549abd6e10db2b08c62256225450592dc45c0d04932f6fb7eb60e665361dfa3d"

A1 = ("- Pass #54 (2026-11-26; standalone pass — no\n"
      "taking-in; concept-count trigger — 1,145")
A2 = ("NEXT: the next restructuring pass\n"
      "(Pass #55) stands due — the\n"
      "1,160-concept line was crossed at\n"
      "Paper 106 (the Paper 130 line\n"
      "stands); the next paper is Paper\n"
      "107; questions stand open at Q485.")
A3A = "the would-be pool now stands at 1,098.\nPaper 103 (Chapter 121):"
A3B = "be ranks are claimed (123.3.1).Paper 106 (Chapter 124): the"
A3C = "stated at 124.3.1.Paper 023 coined five:"

FRONTIER_PARA = (
    "Paper 105's frontier (123.3.1), supplied by Restructuring Pass #55: "
    "forty-three references — the paper's own bibliography is held entire "
    "in author-year form; the refs leg returned 0 on the author-year "
    "dialect and the frontier tool 0 in-queue, 0 probable, 0 new, "
    "corrected by the hand fallback, verified entire against the queue, "
    "the filed book and the would-be pool — the near names checked under "
    "their variant keys (the queue's n:cai name-node at rank 613 is not "
    "Cai & Liu 2016; Howard & Ramdas 2022 at rank 454 is not the p-filter "
    "of the paper's §3.2; Lei & Wasserman 2014 at rank 458 is not "
    "Genovese, Roeder & Wasserman 2006): none already filed, none "
    "in-queue, none pool-standing, and the forty-three are new at "
    "would-be ranks 1,099-1,141 in bibliography order, continuing the "
    "frontier sequence from Paper 104's 1,015-1,098; the would-be pool "
    "now stands at 1,141.")

E3B_NEW = (
    "be ranks are claimed (123.3.1). The census was run\n"
    "by Restructuring Pass #55\n"
    "(2026-11-26): forty-three\n"
    "references, hand-verified entire\n"
    "against the queue, the filed book\n"
    "and the would-be pool — none\n"
    "already filed, none in-queue, none\n"
    "pool-standing, the forty-three new\n"
    "at would-be ranks 1,099–1,141; the\n"
    "pool now stands at 1,141.Paper 106 (Chapter 124): the")

E3C_NEW = (
    "stated at 124.3.1. The pool has\n"
    "since advanced to 1,141, on Paper\n"
    "105's frontier census supplied by\n"
    "Restructuring Pass #55.Paper 023 coined five:")


def main():
    src = BUILDER.read_bytes()
    sha = hashlib.sha256(src).hexdigest()
    assert sha == ENTRY_BUILDER_SHA, f"builder drift: {sha} != {ENTRY_BUILDER_SHA}"
    text = src.decode("utf-8")

    record = (TEXTS / "pass55_record.txt").read_text(encoding="utf-8")
    path_entry = (TEXTS / "pass55_path_entry.txt").read_text(encoding="utf-8")

    # Assertions on the pass's own texts, from their written bytes.
    assert record.startswith("- Pass #55 (2026-11-26; standalone")
    assert "(i) 1.2.1182, the Pantone–Bóna group, into" in record
    assert "(v) 1.2.1159, the three-column audit, into" in record
    assert "Areas audit, on the rule 16 audit:" in record
    assert record.rstrip("\n").endswith("canonical concepts.")
    assert "Paper 130 or 1200" in record
    assert "1,099-1,141" in FRONTIER_PARA
    assert "pool now stands at 1,141" in FRONTIER_PARA
    assert "1,099–1,141" in E3B_NEW
    assert path_entry.startswith("Restructuring Pass #55 — run as its")
    assert "Pass #56" in path_entry
    assert path_entry.rstrip("\n").endswith("open at Q485.")

    # All anchors counted on the original text before any replacement.
    for name, a in [("E1", A1), ("E2", A2), ("E3a", A3A), ("E3b", A3B), ("E3c", A3C)]:
        assert text.count(a) == 1, f"{name} anchor count {text.count(a)}"

    text = text.replace(A1, record + A1, 1)                       # E1
    text = text.replace(A2, path_entry.rstrip("\n"), 1)           # E2
    text = text.replace(A3A, "the would-be pool now stands at 1,098.\n"
                        + FRONTIER_PARA + "\nPaper 103 (Chapter 121):", 1)  # E3a
    text = text.replace(A3B, E3B_NEW, 1)                          # E3b
    text = text.replace(A3C, E3C_NEW, 1)                          # E3c

    BUILDER.write_text(text, encoding="utf-8")
    new_sha = hashlib.sha256(BUILDER.read_bytes()).hexdigest()
    print(f"integrated: builder sha256 now {new_sha}")


if __name__ == "__main__":
    main()
