#!/usr/bin/env python3
"""Recovery fix, Paper 091: correct the award styling in
109.1.6 (the Board of Trustees Award for Excellence in
Research, held by Wallach at Rutgers -- the integrated
text mis-styled it and added a year the record does not
carry). One anchored replacement in the builder, asserted
exactly once; the builder's sha is re-verified first
(single-writer discipline: it must equal the post-integrate
state this pass produced)."""
import hashlib, pathlib, subprocess, sys

ROOT = pathlib.Path("/home/hatch/workspace/research-tracker")
BUILDER = ROOT / "build_research_phext.py"
EXPECTED = "ce64891bd2d2530e7f41290b242034a68984216779eadc785009c64f3080a7d5"
actual = hashlib.sha256(BUILDER.read_bytes()).hexdigest()
assert actual == EXPECTED, f"BUILDER DRIFT: {actual} != {EXPECTED}"
print("builder sha256 verified:", actual)

src = BUILDER.read_text(encoding="utf-8")
old = ("tracker: a UC San Diego\nmathematician (Rutgers before it,\n"
       "where the university's Board of\nGovernors Award for research stands\n"
       "in his name for 1982), editor of the\nBulletin of the AMS in the 1990s,")
new = ("tracker: a UC San Diego\nmathematician (Rutgers before it,\n"
       "where he held the Board of Trustees\nAward for Excellence in Research),\n"
       "editor of the Bulletin of the AMS\nin the 1990s,")
n = src.count(old)
assert n == 1, f"anchor occurs {n} times (need exactly 1)"
src = src.replace(old, new, 1)
BUILDER.write_text(src, encoding="utf-8")
print("builder corrected; new sha256:",
      hashlib.sha256(BUILDER.read_bytes()).hexdigest())
r = subprocess.run([sys.executable, "build_research_phext.py"], cwd=ROOT,
                   capture_output=True, text=True)
print(r.stdout.strip())
print(r.stderr.strip()[-300:] if r.stderr else "")
sys.exit(r.returncode)
