#!/usr/bin/env python3
"""Close task 10.5.5/5.6.9/9.5.5 (Paper 033) in tasks-source.json."""
import json, pathlib

P = pathlib.Path.home() / "workspace/phext/tasks-source.json"
d = json.loads(P.read_text(encoding="utf-8"))
target = None
for t in d["tasks"]:
    if t.get("coordinate") == "10.5.5/5.6.9/9.5.5":
        target = t
        break
assert target is not None
assert isinstance(target["notes"], list)

target["status"] = "closed"
target["notes"] += [
    "DONE 2026-11-21: the draft was located from Q166's own pointers — Ravi Vakil's Math 216 post (2026-11-20 18:18:42 UTC) linked the PDF; fetched once at human pace: 'The Music of the Primes', Alessandro Maria Masullo, 940 pages, 6,756,996 bytes, SHA-256 e039d3f6cf0a4b14f03c7edb85097752dd65c0a2fe543c76fe992be234f97bf5. Read as recorded at 51.1.1 (front matter, full contents, introduction at depth, ch. 13 entire, ch. 14 opening; 305-statement census).",
    "Filed as Chapter 51, cluster AO EXTENDED (not refounded): concepts 1.2.464-1.2.469, foundations 1.3.347-1.3.348. The registry's first False entries land here: 1.2.465 (the draft's completeness claim) and 1.2.468 (the section 1.4.3 uniform boundedness assertion), both refuted on the house's own receipts at 51.1.3 (the chapter-13 census; the Fatou computation), kind naive. The trace formula (1.2.466), the device (1.2.467) and the cap (1.2.469) stand attributed, machinery unverified.",
    "Q166 CLOSED, answered at 51.2.1 (the two witnesses do not meet). Q167-Q170 opened. Axis judged in writing at filing: NO (51.1.5). NI 6/469 = 0.0128, ledger only. Oracle moved ~62% to ~75% on the FALSE gate moving to half-met (grounds at 51.1.5; flagged to Will as his instrument). Machines +3 to 171 (143 stated, 28 inferred). Author check #41: no evidence.",
    "Gates: registry 1,204 -> 1,221 exact (True 500, Unknown 712, False 2, Fiction 7), Lean re-proof clean on aletheia-core (both trees, axioms within the standard set), research.phextura validate.py GREEN (replay compared_diff empty, NI from log = canonical), Singular residual 0. Canonical sha256 d1da2c45f2b01c27e3ea031c6aaad4e62877ca3af2b050781c25607a67fbbace. Mastery entry 26 journals the process.",
    "Nothing owed: the filing is complete. The RH artifact build of Paper 032 continues under its own watch (rh-artifact-build-watch); 1.2.460's step remains governed by that build's completion, untouched by this chapter.",
]
P.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding="utf-8")
print("task closed; notes now", len(target["notes"]))
