#!/usr/bin/env python3
"""Paper 101 extractor patch: EXPECTED_SHA to the first
build, CHAPTER_SOURCE[119], OVERRIDES + evidence for
119.1.3 / 119.1.6, CLAIM_TIGHTEN entries, and the
concept_source branch bound. Mirror of p102's patch;
every substitution asserted to occur exactly once.
Every anchor was read from the live extractor's bytes
before this patch was written (its EXPECTED_SHA stands
at the post-Paper-100 first build, re-pointed here)."""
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
rep("EXPECTED_SHA = \"373399aafe756846fa3724f74b01b409caea20662c01c727b2c7a8ae00e86f0f\"",
    "EXPECTED_SHA = \"5930c43c664a7ac5f02ae402aeaeaab26343dee07acbd18efbaecb61a7e0ec09\"",
    "sha")

# 2. chapter source
old118 = "    118: \"Paper 100 (Wu & Yu, 'Canonical Bernstein-Zelevinsky Filtration and Casselman's Comparison Conjecture', arXiv:2606.12288, 2026)\","
new118 = old118 + "\n    119: \"Paper 101 (Pu, 'Ergodicity, CLT and asymptotic maximum of the Airy_1 process', Bernoulli 31 (2025), no. 4, 2624-2648; arXiv:2311.11217)\","
rep(old118, new118, "chapter_source")

# 3. overrides
rep("    \"1.1.1/1.1.1/118.1.3\": (",
    "    \"1.1.1/1.1.1/119.1.3\": (\n"
    "        \"True\", \"verified\",\n"
    "        \"the identification closes on held records entire, the spends close on the citing chapter's bytes, the constants identity recomputed, and the text stands held entire from arXiv\"\n"
    "    ),\n"
    "    \"1.1.1/1.1.1/119.1.6\": (\n"
    "        \"True\", \"verified\",\n"
    "        \"the author already standing as a researcher (entered at Paper 035's check, full name 7 standings on both bases); the held text and the tracker searched entire and the web searched for a tie and none found; the open-record leg returning the arXiv record, the author's university talk announcement of this work and the citation reports only\"\n"
    "    ),\n"
    "    \"1.1.1/1.1.1/118.1.3\": (",
    "overrides")

# 4. override evidence
rep("    \"1.1.1/1.1.1/118.1.3\": \"Paper 100 house check:",
    "    \"1.1.1/1.1.1/119.1.3\": \"Paper 101 house check: the identification closes on held records entire (leg 67's chain: the queue's rank-76 mention record (key m:pu||2025, authors 'Pu et al.', year 2025, cited by Chapter 53); Chapter 53's two '(Pu)' standings, one at 53.1.2 for the association inside Proposition 4.3's pricing and one at 53.1.4 for the first-order law; the citing paper's bibliography entry [15] read entire from its arXiv HTML, printing Bernoulli 31 (2025), no. 4, 2624-2648), the spends close on the citing chapter's bytes, the constants identity recomputed ((1/2)(3/2)^{2/3} = (4 sqrt(2)/3)^{-2/3} = 0.655185348552, Chapter 53's gamma), and the text stands held entire from arXiv (the HTML full text, version of record v3, six sections, Theorems 1.1-1.5, its bibliography's thirty-five entries counted on the held extraction) -- twenty-three declarations through the house pre-processor, twenty-three pass, and twenty-nine hand checks beside them (the held files' hashes measured and asserted in the hand script, the queue record's fields and its neighbours', the citing contexts, the author forms on both bases, the filing arithmetic); the proofs attributed, the check verifying the record of the claims and not the mathematics\",\n"
    "    \"1.1.1/1.1.1/119.1.6\": \"Paper 101 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; no new name enters -- Fei Pu already stands (entered at Paper 035's check as that paper's co-author, full name 7 standings on both the raw and flattened bases; co-author of Paper 035, and the citing paper's own second author citing this, his prior solo work); the system terms zero in the held text, its 'sbor' count zero; the open-record leg returning the arXiv record, the author's university talk announcement of this work and the citation reports only; the work itself already standing in the book as queue rank 76 out of the citing chapter's bibliography, spent by the citing chapter at two named places entire\",\n"
    "    \"1.1.1/1.1.1/118.1.3\": \"Paper 100 house check:",
    "evidence")

# 5. claim tighten, after the 118.1.6 entry's tail
rep("the open-record leg returning the arXiv record, the institutional pages and the citing literature only; no web tie\",",
    "the open-record leg returning the arXiv record, the institutional pages and the citing literature only; no web tie\",\n"
    "        \"1.1.1/1.1.1/119.1.1\": \"Paper 101 (Pu 2025), Ch 119: the identification stands on held records entire (Paper 035's reference [15] in the citing paper's bibliography, spent at the first-order law of the maximum and the association of A_1), filed on the full text held entire from arXiv's HTML (version v3, the author's final version; six sections; its bibliography of thirty-five entries); no partial-text clause\",\n"
    "        \"1.1.1/1.1.1/119.1.3\": \"the identification closes on held records entire, the spends close on the citing chapter's bytes, the constants identity recomputed, and the text stands held entire; 23 harness declarations and 29 hand checks pass\",\n"
    "        \"1.1.1/1.1.1/119.1.6\": \"author check #109: NO EVIDENCE on both standing questions -- the author already standing as a researcher (Fei Pu entered at Paper 035's check, full name 7 standings on both bases); the system terms zero in the held text, its sbor count zero; the open-record leg returning the arXiv record, the author's university talk announcement and the citation reports only; no web tie\",",
    "tighten")

# 6. concept source branch
rep("    if scroll_no <= 1098:\n        return \"Paper 100 (Wu & Yu, 'Canonical Bernstein-Zelevinsky Filtration and Casselman's Comparison Conjecture', 2026)\"",
    "    if scroll_no <= 1098:\n        return \"Paper 100 (Wu & Yu, 'Canonical Bernstein-Zelevinsky Filtration and Casselman's Comparison Conjecture', 2026)\"\n"
    "    if scroll_no <= 1106:\n        return \"Paper 101 (Pu, 'Ergodicity, CLT and asymptotic maximum of the Airy_1 process', 2025)\"",
    "concept_source")

P.write_text(src, encoding="utf-8")
print("extractor patched")
