#!/usr/bin/env python3
"""Append Pass #55's note to the walk task 26.7.9/9.12.20/17.6.9 in
~/workspace/phext/tasks-source.json — surgically, as a text insert at
the end of that task's notes array (the file's key order is not
uniform, so a full re-dump would churn unrelated tasks; verified by
round-trip test before this approach was chosen). EE computed from
the formula at writing time. The insert is asserted unique, and the
result is re-parsed and diffed before it stands."""
import json
import pathlib
import time

P = pathlib.Path.home() / "workspace/phext/tasks-source.json"
EE = (int(time.time()) - 1795327200) // 420 + 1

NOTE = (
    f"2026-11-26 (EE {EE}): Restructuring Pass #55 run — five merges "
    "weighed on the record, all held apart (the book-wide nearest pairs "
    "this pass are Paper 106's group scrolls, priced by their shared "
    "filing template; the weighings read the claims); no splits; nothing "
    "retired; registry unchanged at 2,636. ONE area repair: Paper 105's "
    "frontier census — never run by its filing leg (the defect recorded "
    "at 123.3.1) — run entire: 43 references, none filed, none in-queue, "
    "none pool-standing, 43 new at would-be ranks 1,099–1,141; the pool "
    "now stands at 1,141, and the paragraph is supplied at 1.5.4. The "
    "researchers' divergence SETTLED by the hand recount Pass #54's "
    "falsifier named: the entries standing at Paper 101 enumerate to 460 "
    "distinct names, against 468 printed at 1.5.6 and 470 at the tally — "
    "the count's total (498) was exactly 460 plus the studies' 38, so "
    "the total was right and the split was wrong; the current figures "
    "descend from the wrong split and carry its overstatement, recorded, "
    "not repaired. 1.2.884's declined split re-weighed — stands declined, "
    "no new evidence. TLUF EV-1 (hashes verified against the standoff "
    "register before the run) check + preserve ACCURATE (0/0/2,636), "
    "c4088cae… → fff59bcc…, attested in the register under EV-1; "
    "phextura GREEN (2,768 scrolls; replay 0 inserts / 3 replaces / 0 "
    "removes at 1.1.5, 1.5.4, 1.5.5). Mastery untouched (rule 17). Next "
    "trigger: Paper 130 or 1,200 canonical concepts (Pass #56)."
)

raw = P.read_text(encoding="utf-8")
assert "Restructuring Pass #55 run" not in raw, "note already appended"
ci = raw.find('"coordinate": "26.7.9/9.12.20/17.6.9"')
assert ci > 0
anchor = 'Q482."\n   ]'
ai = raw.find(anchor, ci)
assert ai > 0 and raw.find(anchor, ai + 1) == -1, "anchor not unique after the coordinate"

insert_at = ai + len('Q482."')
new_raw = raw[:insert_at] + ",\n    " + json.dumps(NOTE) + raw[insert_at:]

d = json.loads(new_raw)
t = [x for x in d["tasks"] if x.get("coordinate") == "26.7.9/9.12.20/17.6.9"]
assert len(t) == 1 and len(t[0]["notes"]) == 95 and t[0]["notes"][-1] == NOTE
# the rest of the file is byte-identical apart from the insertion
assert new_raw[:insert_at] == raw[:insert_at] and new_raw[insert_at + len(",\n    " + json.dumps(NOTE)):] == raw[insert_at:]

P.write_text(new_raw, encoding="utf-8")
print(f"appended note 95 at EE {EE}; file now {len(new_raw)} chars")
