#!/usr/bin/env python3
"""Append Pass #56's note to the walk task 26.7.9/9.12.20/17.6.9 in
~/workspace/phext/tasks-source.json — surgically, as a text insert at
the end of that task's notes array (the file's key order is not
uniform, so a full re-dump would churn unrelated tasks; the approach
is Pass #55's, its round-trip lesson carried). EE computed from the
formula at writing time. The insert anchor is the current last
note's JSON encoding, asserted unique after the task's coordinate;
the result is re-parsed and byte-diffed before it stands."""
import json
import pathlib
import time

P = pathlib.Path.home() / "workspace/phext/tasks-source.json"
EE = (int(time.time()) - 1795327200) // 420 + 1

NOTE = (
    f"2026-11-28 (EE {EE}): Restructuring Pass #56 run — five merges "
    "weighed on the record, all held apart (the nearest pair is Paper "
    "107's own: the truncated Hermite expansion against the variance "
    "split, the instrument against one price it buys; the worst-case "
    "FDR against the priced BH of 1.2.329 — the seal's named candidate, "
    "confirmed on the claims; the dimension-free bound against the "
    "conservative constants, ratifying the filing's grain split; the "
    "Hermite expansion against Paper 035's two-term tail expansion — "
    "the shared word the whole resemblance; the dyadic threshold "
    "ladder against monochromatic rectangle density — a shared "
    "technique, not a shared claim); no splits; nothing retired; "
    "registry unchanged at 2,654. Areas audit: NO DEFECT — Paper 107 "
    "entered correctly in every area it touched (path entry 37; its "
    "machine at 1.5.2; its authors at 1.5.6, check #115; the tally at "
    "1.5.3 fresh at 2,654 with the full split, matching the pass's "
    "extraction exactly; its frontier paragraph at 1.5.4, pool 1,160), "
    "and the standoff line's advance to 125.3.1 (124 companions) "
    "verified correct on the bytes. The researchers' figures carry "
    "Pass #55's settled overstatement of eight, recorded, not "
    "repaired. 1.2.884's declined split re-weighed — stands declined, "
    "no new evidence. TLUF EV-1 (hashes verified against the standoff "
    "register before the run, on both trees) check + preserve "
    "ACCURATE (0/0/2,654), 79d0c14d… → 03227d39…, attested in the "
    "register under EV-1; phextura GREEN (2,787 scrolls; base sync "
    "0/0/0 — Pass #55's carried diff settled inside Paper 107's "
    "replay; replay 0 inserts / 2 replaces / 0 removes at 1.1.5, "
    "1.5.5). Mastery untouched (rule 17). Next trigger: Paper 130 or "
    "1,240 canonical concepts (Pass #57)."
)

raw = P.read_text(encoding="utf-8")
assert "Restructuring Pass #56 run" not in raw, "note already appended"
d0 = json.loads(raw)
t0 = [x for x in d0["tasks"] if x.get("coordinate") == "26.7.9/9.12.20/17.6.9"]
assert len(t0) == 1
n0 = len(t0[0]["notes"])
assert t0[0]["notes"][-1].endswith("canonical concepts (Pass #56).")
# The file stores notes as raw UTF-8 JSON strings (no \u escapes), so
# the anchor is the last note's raw tail fragment plus its closing
# quote, asserted unique in the file and followed by the array close.
tail = 'Next trigger: Paper 130 or 1,200 canonical concepts (Pass #56)."'
assert raw.count(tail) == 1, "raw tail anchor not unique"
ai = raw.find(tail)
assert raw[ai + len(tail):ai + len(tail) + 5] == "\n   ]", "notes array close not where expected"

insert_at = ai + len(tail)
addition = ",\n    " + json.dumps(NOTE, ensure_ascii=False)
new_raw = raw[:insert_at] + addition + raw[insert_at:]

d = json.loads(new_raw)
t = [x for x in d["tasks"] if x.get("coordinate") == "26.7.9/9.12.20/17.6.9"]
assert len(t) == 1 and len(t[0]["notes"]) == n0 + 1 and t[0]["notes"][-1] == NOTE
assert new_raw[:insert_at] == raw[:insert_at] and new_raw[insert_at + len(addition):] == raw[insert_at:]

P.write_text(new_raw, encoding="utf-8")
print(f"appended note {n0 + 1} at EE {EE}; file now {len(new_raw)} chars")
