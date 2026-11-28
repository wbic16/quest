#!/usr/bin/env python3
"""Paper 097 extractor patch: EXPECTED_SHA to the first
build, CHAPTER_SOURCE[115], OVERRIDES + evidence for
115.1.3 / 115.1.6, CLAIM_TIGHTEN entries, and the
concept_source branch bound. Mirror of p098's patch;
every substitution asserted to occur exactly once.
Every anchor was read from the live extractor's bytes
before this patch was written."""
import pathlib

P = pathlib.Path("/home/hatch/workspace/research-tracker/epistemic/extract_registry.py")
src = P.read_text(encoding="utf-8")

def rep(old, new, label):
    global src
    n = src.count(old)
    assert n == 1, f"{label}: occurs {n} times"
    src = src.replace(old, new)
    print("ok", label)

# 1. expected sha -> first build of the integrated builder
rep("EXPECTED_SHA = \"cb5cbf04933ef03fdb24056bf6e2172d8563d736d886b8bd281a2f5812a6c2e2\"",
    "EXPECTED_SHA = \"06c99485521f671aca1c26522ac44610fafb6e705c89abdebc8161a1b8e3d78d\"",
    "sha")

# 2. chapter source
old114 = "    114: \"Paper 096 (Stafford & Wallach, 'The restriction of admissible modules to parabolic subalgebras', Transactions of the American Mathematical Society 272 (1982), no. 1, 333-350)\","
new114 = old114 + "\n    115: \"Paper 097 (Nastasescu & Van Oystaeyen, 'Graded and Filtered Rings and Modules', Lecture Notes in Mathematics, vol. 758, Springer, Berlin, 1979)\","
rep(old114, new114, "chapter_source")

# 3. overrides
rep("    \"1.1.1/1.1.1/114.1.3\": (",
    "    \"1.1.1/1.1.1/115.1.3\": (\n"
    "        \"True\", \"verified\",\n"
    "        \"the identification closes on the citing record entire, the spend closes on the held bytes, and the held record stands entire under the partial-text clause\"\n"
    "    ),\n"
    "    \"1.1.1/1.1.1/115.1.6\": (\n"
    "        \"True\", \"verified\",\n"
    "        \"both authors new by full name, their surnames standing only as pointers at this work inside the preceding filing's scrolls; the held record and the tracker searched entire and the web searched for a tie and none found; the open-record leg returning the book's own catalogue record and unrelated items only\"\n"
    "    ),\n"
    "    \"1.1.1/1.1.1/114.1.3\": (",
    "overrides")

# 4. override evidence
rep("    \"1.1.1/1.1.1/114.1.3\": \"Paper 096 house check:",
    "    \"1.1.1/1.1.1/115.1.3\": \"Paper 097 house check: the identification closes on held records entire (Chapter 54's [NVO79] bibliography form; the publisher's own book record and Crossref's record agreeing field for field; the first author's own publication list printing the same work; the queue's rank-67 record, its title carrying the second author's surname at its head and its authors field truncating him), the spend closes on the held bytes (Chapter I, Proposition 5.10(1),(3) once in the citing text, inside the completion proof whose other warrant is Paper 096's Theorem 2.1), and the held record stands entire under the partial-text clause (the publisher's chapters behind its access wall; the 1979 edition in snippet view only; no author-posted copy and no arXiv form; the publisher's record and contents, Crossref's record, the first author's own list, and the citing record held entire) -- thirty-three declarations through the house pre-processor, thirty-three pass, and twenty-four hand checks beside them (the held-record hashes and sizes, the queue record's fields, the citing contexts, the author forms on the flattened basis and the scrolls they stand in, the publisher's contents and its overlap at p. 127, both ISBN check digits recomputed, the filing arithmetic); the proofs attributed, the check verifying the record of the claims and not the mathematics\",\n"
    "    \"1.1.1/1.1.1/115.1.6\": \"Paper 097 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; two new names enter -- Constantin Nastasescu and Freddy Van Oystaeyen, neither full name standing anywhere in the tracker before this filing in any form, the surnames 3 standings each, every standing a pointer at this work inside Paper 096's scrolls; the system terms zero in the held record, its sbor count zero as well, there being no Osborne in it; the open-record leg returning the book's own catalogue record and unrelated items only; the work itself already standing in the book as queue rank 67 out of the founding chapter's bibliography, spent by the founding chapter once\",\n"
    "    \"1.1.1/1.1.1/114.1.3\": \"Paper 096 house check:",
    "evidence")

# 5. claim tighten, after the 114.1.6 entry's tail
rep("the open-record leg returning the mathematicians' own record and namesakes only; no web tie\",",
    "the open-record leg returning the mathematicians' own record and namesakes only; no web tie\",\n"
    "        \"1.1.1/1.1.1/115.1.1\": \"Paper 097 (Nastasescu & Van Oystaeyen 1979), Ch 115: the identification stands on the citing record entire ([NVO79] in Chapter 54's bibliography and body, Chapter I, Proposition 5.10(1),(3) once), filed under the partial-text clause on the held record entire: the publisher's chapters behind its access wall, the 1979 edition in snippet view only, no author-posted copy and no arXiv form; the publisher's record and contents, Crossref's record, the first author's own publication list, and the citing record held entire\",\n"
    "        \"1.1.1/1.1.1/115.1.3\": \"the identification closes on the citing record, the publisher's record, Crossref's record and the first author's own list; the spend closes on the held bytes; the held record stands entire under the partial-text clause; 33 harness declarations and 24 hand checks pass\",\n"
    "        \"1.1.1/1.1.1/115.1.6\": \"author check #105: NO EVIDENCE for both authors -- Nastasescu and Van Oystaeyen both new by full name (0 standings in every form; surnames 3 standings each, all pointers at this work inside Paper 096's scrolls); the system terms zero in the held record, its sbor count zero too; the open-record leg returning the book's own catalogue record and unrelated items only; no web tie\",",
    "tighten")

# 6. concept source branch
rep("    if scroll_no <= 1069:\n        return \"Paper 096 (Stafford & Wallach, 'The restriction of admissible modules to parabolic subalgebras', 1982)\"",
    "    if scroll_no <= 1073:\n        return \"Paper 097 (Nastasescu & Van Oystaeyen, 'Graded and Filtered Rings and Modules', 1979)\"",
    "concept_source")

P.write_text(src, encoding="utf-8")
print("extractor patched")
