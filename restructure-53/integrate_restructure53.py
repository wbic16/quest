#!/usr/bin/env python3
"""Restructuring Pass #53 integration (Pass #52's shape, five edits).

E1: the pass's record at 1.1.5, inserted before the Pass #52 record.
E2: the pass's path entry at 1.5.5, replacing the standing NEXT block.
R1: path repair — Paper 103's detailed entry renumbered 103 -> 33.
R2: path repair — the duplicate summary entry for Paper 103 removed.
R3: reference-area repair — Paper 103's frontier paragraph appended
    to 1.5.4's frontier narrative, drawn from 121.3.1.

Every anchor asserted to occur exactly once on the original builder
text before any replacement; the builder's sha256 asserted against
the entry hash before anything is written (single-writer discipline).
"""
import hashlib
import pathlib

BUILDER = pathlib.Path.home() / "workspace/research-tracker/build_research_phext.py"
TEXTS = pathlib.Path.home() / "workspace/thirst-quest/restructure-53/texts"
ENTRY_BUILDER_SHA = "ed8604844332b62c774b9ca5761e14a0e2a0048c7f4cd304e6a2eb759929940d"

A1 = "- Pass #52 (2026-11-25; standalone\npass — no taking-in;"
A2 = ("NEXT: Restructuring Pass #53\nSTANDS DUE — the 1,120-concept\n"
      "line was crossed at this filing\n(1.2.1120), and the pass is not\n"
      "run by this filing; the next\npaper is Paper 104; questions\n"
      "stand open at Q471.")
A3 = ("103. Breaking the Square-Root\nBarrier for the Log-Rank\n"
      "Conjecture — Cogentic (no human")
A4 = ("\n33. Paper 103 (Chapter 121) —\nCogentic, 'Breaking the\n"
      "Square-Root Barrier for the\nLog-Rank Conjecture' (a\n"
      "Will-directed test-filing, no\nqueue rank): the conjecture and\n"
      "its chain; rectangle density and\nthe reduction; the barrier as a\n"
      "property of degree-1 methods and\nthe Rademacher witness to its\n"
      "tightness; the KL-stable sign\nmatrices Theorem 3.1 excludes;\n"
      "the cubic identity; the bulk,\nthe slices, and the degree-2\n"
      "tilt. The reduction layer\nrecomputed and closes; the\n"
      "§§4–6 core filed unchecked, its\nopen ends at Q467-Q471.\n")
A5 = "and the would-be pool now stands at 995."

R3 = ("and the would-be pool now stands at 995. Paper 103's frontier "
      "(121.3.1): nineteen references — the paper's own bibliography "
      "is held entire, [1]-[19]; the refs leg yielded all nineteen "
      "outright on the numbered dialect; the frontier tool returned "
      "0 in-queue, 0 probable, 19 new (its would-be ranks "
      "queue-relative, 625-643), corrected by hand-verification "
      "entire against the queue, the filed book and the would-be "
      "pool: none already filed, none in-queue, none pool-standing, "
      "and the nineteen are new at would-be ranks 996-1014 in "
      "bibliography order, continuing the frontier sequence from "
      "Paper 102's 890-995; the would-be pool now stands at 1,014.")


def main():
    src = BUILDER.read_bytes()
    sha = hashlib.sha256(src).hexdigest()
    assert sha == ENTRY_BUILDER_SHA, f"builder drift: {sha} != {ENTRY_BUILDER_SHA}"
    text = src.decode("utf-8")

    record = (TEXTS / "pass53_record.txt").read_text(encoding="utf-8")
    path_entry = (TEXTS / "pass53_path_entry.txt").read_text(encoding="utf-8")

    # Assertions on the pass's own texts, from their written bytes.
    assert record.startswith("- Pass #53 (2026-11-25; standalone")
    assert "(i) 1.2.1108, latent prior transport, into" in record
    assert "(v) 1.2.1125, biased KL-stable sign" in record
    assert "Areas audit, on the rule 16 audit:" in record
    assert record.rstrip("\n").endswith("canonical concepts.")
    assert "Paper 130 or 1140" in record
    assert path_entry.startswith("Restructuring Pass #53 — run as its")
    assert "(Pass #54)\nfalls due at" in path_entry
    assert path_entry.rstrip("\n").endswith("open at Q471.")

    # All anchors counted on the original text before any replacement.
    for name, a in [("E1", A1), ("E2", A2), ("R1", A3), ("R2", A4), ("R3", A5)]:
        assert text.count(a) == 1, f"{name} anchor count {text.count(a)}"

    text = text.replace(A3, A3.replace("103. Breaking", "33. Breaking", 1), 1)  # R1
    text = text.replace(A4, "", 1)                                            # R2
    text = text.replace(A5, R3, 1)                                            # R3
    text = text.replace(A1, record + A1, 1)                                   # E1
    text = text.replace(A2, path_entry.rstrip("\n"), 1)                       # E2

    BUILDER.write_text(text, encoding="utf-8")
    new_sha = hashlib.sha256(BUILDER.read_bytes()).hexdigest()
    print(f"integrated: builder sha256 now {new_sha}")


if __name__ == "__main__":
    main()
