#!/usr/bin/env python3
"""Paper 098 extractor patch: EXPECTED_SHA to the first
build, CHAPTER_SOURCE[116], OVERRIDES + evidence for
116.1.3 / 116.1.6, CLAIM_TIGHTEN entries, and the
concept_source branch bound. Mirror of p099's patch;
every substitution asserted to occur exactly once.
Every anchor was read from the live extractor's bytes
before this patch was written (its EXPECTED_SHA stands
at the post-Pass-#50 build, re-pointed here)."""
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
rep("EXPECTED_SHA = \"62aa6966db4605e615a28c1d241a6f3da166d2676e0afa4cdd23812f63577640\"",
    "EXPECTED_SHA = \"3ea58c7bff32d46c965c28b61863fc0e374ff513f8d6642f514e88651dd8d908\"",
    "sha")

# 2. chapter source
old115 = "    115: \"Paper 097 (Nastasescu & Van Oystaeyen, 'Graded and Filtered Rings and Modules', Lecture Notes in Mathematics, vol. 758, Springer, Berlin, 1979)\","
new115 = old115 + "\n    116: \"Paper 098 (Casselman & Osborne, 'The restriction of admissible representations to n', Mathematische Annalen, vol. 233, no. 3, 193-198, 1978)\","
rep(old115, new115, "chapter_source")

# 3. overrides
rep("    \"1.1.1/1.1.1/115.1.3\": (",
    "    \"1.1.1/1.1.1/116.1.3\": (\n"
    "        \"True\", \"verified\",\n"
    "        \"the identification closes on held records entire, the spends close on the held bytes, and the held record stands entire under the partial-text clause\"\n"
    "    ),\n"
    "    \"1.1.1/1.1.1/116.1.6\": (\n"
    "        \"True\", \"verified\",\n"
    "        \"one author new by full name (Osborne: full name 0 standings, initials form 2, surname 81), the other already standing (Casselman, entered at Paper 089's check); the held record and the tracker searched entire and the web searched for a tie and none found; the open-record leg returning the first author's own publications page and the citing literature only\"\n"
    "    ),\n"
    "    \"1.1.1/1.1.1/115.1.3\": (",
    "overrides")

# 4. override evidence
rep("    \"1.1.1/1.1.1/115.1.3\": \"Paper 097 house check:",
    "    \"1.1.1/1.1.1/116.1.3\": \"Paper 098 house check: the identification closes on held records entire (Chapter 54's [CO78] bibliography form; Crossref's record answering the same fields entire, the authors in full-name form; the first author's own publications page listing the work among his real-group papers; the queue's rank-68 record, its title truncated at the journal's name), the spends close on the held bytes (Chapter 54 once, jointly with Hecht and Schmid's Lemma 2.22, inside the completion proof whose other warrants are Papers 096 and 097; Paper 082 three times, at its Lemma 14.1 source line, its Corollary 1.2 spend, and its bibliography; Paper 095 never under the CO78 tag, its result quoted as Lemma 2.22 with Corollary 2.23 drawn from it), and the held record stands entire under the partial-text clause (the publisher's page returning nothing to this client and its archive behind a paywall; the Gottingen archive's legacy endpoints not answering; no author-posted copy and no arXiv form; the three citing records, the first author's own page, and Crossref's record held entire) -- thirty-three declarations through the house pre-processor, thirty-three pass, and twenty-two hand checks beside them (the held-record hashes and sizes, the queue record's fields, the citing contexts, the author forms on the flattened basis and the scrolls they stand in, Crossref's fields parsed, the namesakes kept apart on the bytes, the filing arithmetic); the proofs attributed, the check verifying the record of the claims and not the mathematics\",\n"
    "    \"1.1.1/1.1.1/116.1.6\": \"Paper 098 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; one new name enters -- M. Scott Osborne, his full name standing 0 times before this filing in every form, the initials form twice and the surname 81 times, carried by Osborne's conjecture, the Casselman-Osborne lemmas, and the citations of this work and its 1975 companion; his co-author William Casselman already standing, entered at Paper 089's check, his full name 12 standings and his surname 508; the system terms zero in the held record, its 9 sbor hits exactly its 9 Osborne; the open-record leg returning the first author's own publications page and the citing literature only; the work itself already standing in the book as queue rank 68 out of the founding chapter's bibliography, spent by the founding chapter once\",\n"
    "    \"1.1.1/1.1.1/115.1.3\": \"Paper 097 house check:",
    "evidence")

# 5. claim tighten, after the 115.1.6 entry's tail
rep("unrelated items only; no web tie\",",
    "unrelated items only; no web tie\",\n"
    "        \"1.1.1/1.1.1/116.1.1\": \"Paper 098 (Casselman & Osborne 1978), Ch 116: the identification stands on held records entire ([CO78] in Chapter 54's bibliography and body once, Paper 082 at Corollary 1.2, Paper 095 as its Lemma 2.22), filed under the partial-text clause on the held record entire: the publisher's page returning nothing to this client, the Gottingen archive's legacy endpoints not answering, no author-posted copy and no arXiv form; the three citing records, the first author's own publications page, and Crossref's record held entire\",\n"
    "        \"1.1.1/1.1.1/116.1.3\": \"the identification closes on held records entire, the spends close on the held bytes, and the held record stands entire under the partial-text clause; 33 harness declarations and 22 hand checks pass\",\n"
    "        \"1.1.1/1.1.1/116.1.6\": \"author check #106: NO EVIDENCE on both standing questions -- Osborne new by full name (0 standings in every full-name form; the initials form twice; the surname 81, carried by the conjecture and the lemmas); Casselman already standing (entered at Paper 089's check; full name 12, surname 508); the system terms zero in the held record, its 9 sbor hits exactly its 9 Osborne; the open-record leg returning the first author's own page and the citing literature only; no web tie\",",
    "tighten")

# 6. concept source branch
rep("    if scroll_no <= 1073:\n        return \"Paper 097 (Nastasescu & Van Oystaeyen, 'Graded and Filtered Rings and Modules', 1979)\"",
    "    if scroll_no <= 1075:\n        return \"Paper 098 (Casselman & Osborne, 'The restriction of admissible representations to n', 1978)\"",
    "concept_source")

P.write_text(src, encoding="utf-8")
print("extractor patched")
