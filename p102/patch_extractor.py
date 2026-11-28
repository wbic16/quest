#!/usr/bin/env python3
"""Paper 100 extractor patch: EXPECTED_SHA to the first
build, CHAPTER_SOURCE[118], OVERRIDES + evidence for
118.1.3 / 118.1.6, CLAIM_TIGHTEN entries, and the
concept_source branch bound. Mirror of p101's patch;
every substitution asserted to occur exactly once.
Every anchor was read from the live extractor's bytes
before this patch was written (its EXPECTED_SHA stands
at the post-Paper-099 first build, re-pointed here)."""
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
rep("EXPECTED_SHA = \"2b5e1ae5f3424857cab9b762912ad05d87c3f501dd3b0963f818eccc9e19fd27\"",
    "EXPECTED_SHA = \"373399aafe756846fa3724f74b01b409caea20662c01c727b2c7a8ae00e86f0f\"",
    "sha")

# 2. chapter source
old117 = "    117: \"Paper 099 (Borel & Tits, 'Groupes réductifs', Publications Mathématiques de l'IHÉS, tome 27, 55-151, 1965)\","
new117 = old117 + "\n    118: \"Paper 100 (Wu & Yu, 'Canonical Bernstein-Zelevinsky Filtration and Casselman's Comparison Conjecture', arXiv:2606.12288, 2026)\","
rep(old117, new117, "chapter_source")

# 3. overrides
rep("    \"1.1.1/1.1.1/117.1.3\": (",
    "    \"1.1.1/1.1.1/118.1.3\": (\n"
    "        \"True\", \"verified\",\n"
    "        \"the identification closes on held records entire, the spends close on the held bytes, and the text stands held entire from arXiv\"\n"
    "    ),\n"
    "    \"1.1.1/1.1.1/118.1.6\": (\n"
    "        \"True\", \"verified\",\n"
    "        \"both authors already standing as researchers (Wu: entered at Paper 082's check, full name 7 standings; Yu: entered at Paper 036's check, full name 39 standings on the raw bytes, 42 on the flattened basis); the held text and the tracker searched entire and the web searched for a tie and none found; the open-record leg returning the arXiv record, the institutional pages and the citing literature only\"\n"
    "    ),\n"
    "    \"1.1.1/1.1.1/117.1.3\": (",
    "overrides")

# 4. override evidence
rep("    \"1.1.1/1.1.1/117.1.3\": \"Paper 099 house check:",
    "    \"1.1.1/1.1.1/118.1.3\": \"Paper 100 house check: the identification closes on held records entire (Chapter 54's [WY26] bibliography form in full, with its arXiv URL; arXiv's own record, the abstract page naming the work, both authors and the subject math.RT, its history listing v1 only, submitted 10 June 2026; the queue's rank-70 arXiv record, its authors in initials form and its year null), the spends close on the held bytes (Chapter 54 nine times as a tag: the bibliography entry, the three-comparisons statement, section 2's presentation as an update of [CWYZ26] and [WY26], and the three numbered spends -- Definition 4.1, Lemma 4.4, Definition 4.16 and (4.4); Propositions 5.2 and 4.18; Proposition 4.13 and Theorem 5.3 -- each standing in the held text at its numbered place; the acknowledgements thanking Kaidi Wu for the collaborations leading to [CWYZ26] and [WY26]), and the text stands held entire from arXiv (the HTML full text, six sections, its bibliography's thirty-five entries counted on the printed list) -- thirty-two declarations through the house pre-processor, thirty-two pass, and twenty-seven hand checks beside them (the held files' hashes and sizes, the queue record's fields and its neighbours', the citing contexts, the author forms on the raw and flattened bases, the paper's structure points, the filing arithmetic); the proofs attributed, the check verifying the record of the claims and not the mathematics\",\n"
    "    \"1.1.1/1.1.1/118.1.6\": \"Paper 100 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; no new names enter -- Kaidi Wu and Jun Yu both already stand (Wu entered at Paper 082's check as that paper's co-author, full name 7 standings; Yu entered at Paper 036's check as the founding chapter's co-author, full name 39 standings on the raw bytes and 42 on the flattened basis, and co-author of Papers 036, 082 and 084; Wu thanked by name in Chapter 54's acknowledgements for the collaborations leading to Paper 082 and to this work); the system terms zero in the held text, its 'sbor' count one, inside 'Osborne's lemma'; the open-record leg returning the arXiv record, the institutional pages and the citing literature only; the work itself already standing in the book as queue rank 70 out of the founding chapter's bibliography, spent by the founding chapter at named places entire\",\n"
    "    \"1.1.1/1.1.1/117.1.3\": \"Paper 099 house check:",
    "evidence")

# 5. claim tighten, after the 117.1.6 entry's tail
rep("the open-record leg returning the journal's archive and the citing literature only; no web tie\",",
    "the open-record leg returning the journal's archive and the citing literature only; no web tie\",\n"
    "        \"1.1.1/1.1.1/118.1.1\": \"Paper 100 (Wu & Yu 2026), Ch 118: the identification stands on held records entire ([WY26] in Chapter 54's bibliography, spent in its body at the three comparisons, at section 2 entire, and at Definition 4.1, Lemma 4.4, Definition 4.16 and (4.4), Propositions 5.2 and 4.18, and Proposition 4.13 with Theorem 5.3), filed on the full text held entire from arXiv's HTML (version v1, the only version; six sections; its bibliography of thirty-five entries); no partial-text clause\",\n"
    "        \"1.1.1/1.1.1/118.1.3\": \"the identification closes on held records entire, the spends close on the held bytes, and the text stands held entire; 32 harness declarations and 27 hand checks pass\",\n"
    "        \"1.1.1/1.1.1/118.1.6\": \"author check #108: NO EVIDENCE on both standing questions -- both authors already standing as researchers (Kaidi Wu entered at Paper 082's check, full name 7 standings; Jun Yu entered at Paper 036's check, full name 39 standings raw, 42 flattened; co-author of Papers 036, 082, 084); the system terms zero in the held text, its sbor count one, inside Osborne's lemma; the open-record leg returning the arXiv record, the institutional pages and the citing literature only; no web tie\",",
    "tighten")

# 6. concept source branch
rep("    if scroll_no <= 1085:\n        return \"Paper 099 (Borel & Tits, 'Groupes réductifs', 1965)\"",
    "    if scroll_no <= 1098:\n        return \"Paper 100 (Wu & Yu, 'Canonical Bernstein-Zelevinsky Filtration and Casselman's Comparison Conjecture', 2026)\"",
    "concept_source")

P.write_text(src, encoding="utf-8")
print("extractor patched")
