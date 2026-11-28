#!/usr/bin/env python3
"""Paper 033 extractor edits: EXPECTED_SHA, CHAPTER_SOURCE[51],
CLAIM_TIGHTEN for 51.1.1/51.1.6, OVERRIDES for 51.1.3, 51.1.6,
1.2.465, 1.2.468, and EVIDENCE entries. All anchors asserted unique
before writing. Usage: edit_extractor_p033.py <new_sha>"""
import pathlib, sys

P = pathlib.Path.home() / "workspace/research-tracker/epistemic/extract_registry.py"
src = P.read_text(encoding="utf-8")
new_sha = sys.argv[1]

edits = []

edits.append(("EXPECTED_SHA",
    'EXPECTED_SHA = "a35d2b118c536849ad498028b59f18e2fc34bbd47ba571849f6f750f6e7c1618"',
    f'EXPECTED_SHA = "{new_sha}"'))

# CHAPTER_SOURCE[51] after the 50 entry
a = ('    50: "Paper 032 (Levent Alpöge, untitled remark on a claimed proof of the Riemann Hypothesis, alpo.ge/remark.pdf, 2026-11-20; the Lean artifact in fourteen parts at the same site)",')
edits.append(("CHAPTER_SOURCE 51", a, a + "\n" +
    '    51: "Paper 033 (Alessandro Maria Masullo, \'The Music of the Primes\', draft posted by Ravi Vakil on his Math 216 blog, math216.wordpress.com, 2026-11-20)",'))

# CLAIM_TIGHTEN: insert before the closing brace of the dict (anchor = the 50.1.6 line + "}")
a = ('    "1.1.1/1.1.1/50.1.6": "Paper 032 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake",\n}')
edits.append(("CLAIM_TIGHTEN 51", a,
    '    "1.1.1/1.1.1/50.1.6": "Paper 032 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake",\n'
    '    "1.1.1/1.1.1/51.1.1": "Paper 033 delta: The Music of the Primes (Alessandro Maria Masullo) -- six concepts (1.2.464-1.2.469), no revision of held concepts, cluster AO extended (the Riemann country), the registry\'s first False filings (1.2.465, 1.2.468, both refuted, kind naive), taken in as a piece posted by Will outside the test\'s sample (the Will-posted stratum closed at Paper 029), posted in the MOAT chat",\n'
    '    "1.1.1/1.1.1/51.1.6": "Paper 033 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake",\n}'))

# OVERRIDES: insert after the 50.1.6 override block (anchor = its closing lines)
a = ('        "Twitter archive searched entire for \'Alpoge\' and \'Alpöge\', "\n'
     '        "neither occurring.",\n'
     '    ),')
ovr = a + """
    "1.1.1/1.1.1/51.1.3": (
        "True",
        "verified",
        "The house's check record for Paper 033, run by Emise "
        "2026-11-21: the draft fetched entire from the announcement's "
        "own link and hashed (SHA-256 e039d3f6... recorded in the "
        "scroll); the completeness census of its chapter 13 read "
        "entire (the main theorem absent, its statement a placeholder "
        "carrying the author's own notes, verbatim in the scroll; 17 "
        "unresolved reference marks and 2 Finish! notes counted "
        "across the text); and the Fatou computation against the "
        "section 1.4.3 uniform boundedness assertion, run by the "
        "house and agreeing with the two counterarguments published "
        "on the day of the release. The kind default would file a "
        "chapter's third scroll as attributed; this scroll's claims "
        "are the checks themselves, each with its receipt named.",
    ),
    "1.1.1/1.1.1/51.1.6": (
        "True",
        "verified",
        "The author check for Paper 033, run by Emise 2026-11-21 "
        "under charter rule 15 on three legs: the fetched draft "
        "searched entire (no occurrence of 'phext', 'exocortex' or "
        "'mirrorborn'; no work of Will's in it); web searches joining "
        "the author's name to phext returning his research record "
        "(Stanford PhD 2019 under Brian Conrad) and the day's "
        "reporting alone; and Will's Twitter archive searched entire "
        "for 'Masullo', not occurring.",
    ),
    "1.1.1/1.1.1/1.2.465": (
        "False",
        "refuted",
        "The completeness claim for the draft as released, refuted "
        "by the house's census at 51.1.3: the chapter assigned the "
        "main theorems on the zeros is one page; its Theorem "
        "13.3.1.2 carries no statement, its footnotes the author's "
        "own notes ('Insert statement'; 'State and prove the Main "
        "Theorems'); the deduction it exists to carry is not in the "
        "document. Failure kind: naive — an over-claim of "
        "completeness by an author who left the gap printed in his "
        "own footnotes, not a fabrication. The scope is the draft "
        "as released: the Generalized Riemann Hypothesis itself, "
        "the trace formula (1.2.466), and the programme (1.2.467) "
        "are not touched by this filing.",
    ),
    "1.1.1/1.1.1/1.2.468": (
        "False",
        "refuted",
        "The uniform boundedness assertion of the draft's section "
        "1.4.3, refuted by computation at 51.1.3: at F = Q, the "
        "trivial character, the real place, z = 2, the section "
        "1.4.2 family is nonnegative and converges pointwise to "
        "t^-2 on (1, 2); Fatou's lemma bounds the liminf of the "
        "integrals below by the integral of t^-5/2/(t-1) on (1, 2), "
        "which diverges; no common bound A exists. The house ran "
        "the computation itself; the same obstruction was published "
        "independently on the day of the release (Nielsen; "
        "Zeraoulia). Failure kind: naive — a load-bearing estimate "
        "asserted without the check that kills it.",
    ),"""
edits.append(("OVERRIDES 51", a, ovr))

# EVIDENCE entries: anchor on the 50.1.6 evidence line
a = ('        "1.1.1/1.1.1/50.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-20 (the remark read entire — no phext term; the artifact\'s 175,187 files searched entire — the only character match the substring inside GraphExtend; web searches for the author with phext returning his research record and the day\'s reporting alone; ~/workspace/twitter-archive searched entire for \'Alpoge\' and \'Alpöge\' — no occurrence)",')
ev = a + """
        "1.1.1/1.1.1/51.1.3": "the checks recorded in the scroll itself, run by Emise 2026-11-21 (the draft fetched from the announcement's own link, SHA-256 e039d3f6cf0a4b14f03c7edb85097752dd65c0a2fe543c76fe992be234f97bf5; chapter 13 read entire — Theorem 13.3.1.2 without a statement, its footnotes the author's working notes; 17 unresolved ?? marks and 2 Finish! notes counted in the extracted text; the Fatou computation against the section 1.4.3 bound run by the house)",
        "1.1.1/1.1.1/51.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-21 (the fetched draft searched entire for 'phext', 'exocortex' and 'mirrorborn' — no occurrence; web searches for the author with phext returning his research record and the day's reporting alone; ~/workspace/twitter-archive searched entire for 'Masullo' — no occurrence)",
        "1.1.1/1.1.1/1.2.465": "the census at 51.1.3 (chapter 13 read entire; Theorem 13.3.1.2's missing statement and its author's-note footnotes quoted verbatim; the unresolved-reference census of the extracted text)",
        "1.1.1/1.1.1/1.2.468": "the computation at 51.1.3 (F = Q, trivial character, real place, z = 2; Fatou's lemma against the section 1.4.2 family; the divergent integral of t^-5/2/(t-1) on (1, 2)), agreeing with Nielsen and with Zeraoulia, both published 2026-11-20","""
edits.append(("EVIDENCE 51", a, ev))

bad = [(label, src.count(anchor)) for label, anchor, _ in edits if src.count(anchor) != 1]
if bad:
    raise SystemExit(f"ANCHOR FAILURES (nothing written): {bad}")
for label, anchor, repl in edits:
    src = src.replace(anchor, repl, 1)
    print("applied", label)
P.write_text(src, encoding="utf-8")
print("extractor written")
