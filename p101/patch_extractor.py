#!/usr/bin/env python3
"""Paper 099 extractor patch: EXPECTED_SHA to the first
build, CHAPTER_SOURCE[117], OVERRIDES + evidence for
117.1.3 / 117.1.6, CLAIM_TIGHTEN entries, and the
concept_source branch bound. Mirror of p100's patch;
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
rep("EXPECTED_SHA = \"22a5a47ce886be8ec8e45ad356399770aef556b5f080bf21c71eaa1687f14eb3\"",
    "EXPECTED_SHA = \"2b5e1ae5f3424857cab9b762912ad05d87c3f501dd3b0963f818eccc9e19fd27\"",
    "sha")

# 2. chapter source
old116 = "    116: \"Paper 098 (Casselman & Osborne, 'The restriction of admissible representations to n', Mathematische Annalen, vol. 233, no. 3, 193-198, 1978)\","
new116 = old116 + "\n    117: \"Paper 099 (Borel & Tits, 'Groupes réductifs', Publications Mathématiques de l'IHÉS, tome 27, 55-151, 1965)\","
rep(old116, new116, "chapter_source")

# 3. overrides
rep("    \"1.1.1/1.1.1/116.1.3\": (",
    "    \"1.1.1/1.1.1/117.1.3\": (\n"
    "        \"True\", \"verified\",\n"
    "        \"the identification closes on held records entire, the spends close on the held bytes, and the text stands held entire from the journal's official archive\"\n"
    "    ),\n"
    "    \"1.1.1/1.1.1/117.1.6\": (\n"
    "        \"True\", \"verified\",\n"
    "        \"both authors new by full name (Borel: full name 0 standings, initials form 4, surname 111; Tits: full name 0 standings, surname 7, every standing a citation of this work or its sequel); the held text and the tracker searched entire and the web searched for a tie and none found; the open-record leg returning the journal's archive and the citing literature only\"\n"
    "    ),\n"
    "    \"1.1.1/1.1.1/116.1.3\": (",
    "overrides")

# 4. override evidence
rep("    \"1.1.1/1.1.1/116.1.3\": \"Paper 098 house check:",
    "    \"1.1.1/1.1.1/117.1.3\": \"Paper 099 house check: the identification closes on held records entire (Chapter 54's [BT65] bibliography form in full; the journal's own archive record, Numdam item PMIHES_1965__27__55_0, answering the same fields entire, the authors in full-name form, and the PDF's metadata naming the work and both authors; the queue's rank-69 work record, its title field truncated to its page range and its authors field carrying the title and journal entire), the spends close on the held bytes (Chapter 54 twice as a tag: the bibliography entry and one body spend, Proposition 3.11 for the multiplication assertion, the proposition standing in the held text at its section, the scan's OCR printing its number '3.ii'; the cluster's other held texts carrying the pair only as the 1972 Compléments' citation, Paper 084's bibliography [6], kept apart entire), and the text stands held entire from the journal's official archive (98 archive pages, the article's 97 journal pages, its bibliography's forty entries counted on the scan's dress) -- thirty-two declarations through the house pre-processor, thirty-two pass, and twenty-nine hand checks beside them (the held files' hashes and sizes, the queue record's fields and its neighbours', the citing contexts, the author forms on the flattened basis and the scrolls they stand in, the bibliography's forty entries, the paper's structure points, the filing arithmetic); the proofs attributed, the check verifying the record of the claims and not the mathematics\",\n"
    "    \"1.1.1/1.1.1/117.1.6\": \"Paper 099 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; two new names enter -- Armand Borel and Jacques Tits, both new by full name (0 standings in every full-name form; 'A. Borel' four times, in the references scrolls of Chapters 103, 106, 107 and 109; the surname Borel 111 times, carried by Borel's lemma, the Borel subgroups and subalgebras, and the Borel-Wallach volumes; 'Tits' seven times, every standing a citation of this work or of its 1972 sequel); the system terms zero in the held text, its 'sbor' count zero; the open-record leg returning the journal's archive and the citing literature only; the work itself already standing in the book as queue rank 69 out of the founding chapter's bibliography, spent by the founding chapter once\",\n"
    "    \"1.1.1/1.1.1/116.1.3\": \"Paper 098 house check:",
    "evidence")

# 5. claim tighten, after the 116.1.6 entry's tail
rep("the first author's own page and the citing literature only; no web tie\",",
    "the first author's own page and the citing literature only; no web tie\",\n"
    "        \"1.1.1/1.1.1/117.1.1\": \"Paper 099 (Borel & Tits 1965), Ch 117: the identification stands on held records entire ([BT65] in Chapter 54's bibliography, spent once in its body at Proposition 3.11; the pair's 1972 Compléments kept apart as Paper 084's bibliography [6]), filed on the full text held entire from the journal's official archive, Numdam (98 archive pages; the article's 97 journal pages; its bibliography of forty entries); no partial-text clause\",\n"
    "        \"1.1.1/1.1.1/117.1.3\": \"the identification closes on held records entire, the spends close on the held bytes, and the text stands held entire; 32 harness declarations and 29 hand checks pass\",\n"
    "        \"1.1.1/1.1.1/117.1.6\": \"author check #107: NO EVIDENCE on both standing questions -- both authors new by full name (Armand Borel 0 standings in every full-name form, 'A. Borel' 4, the surname 111; Jacques Tits 0, 'Tits' 7, every standing a citation of this work or its sequel); the system terms zero in the held text, its sbor count zero; the open-record leg returning the journal's archive and the citing literature only; no web tie\",",
    "tighten")

# 6. concept source branch
rep("    if scroll_no <= 1075:\n        return \"Paper 098 (Casselman & Osborne, 'The restriction of admissible representations to n', 1978)\"",
    "    if scroll_no <= 1085:\n        return \"Paper 099 (Borel & Tits, 'Groupes réductifs', 1965)\"",
    "concept_source")

P.write_text(src, encoding="utf-8")
print("extractor patched")
