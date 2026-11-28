#!/usr/bin/env python3
"""Paper 082 extractor edit: mirror of edit_extractor_p081.py.
EXPECTED_SHA pointed at the Phase A build (bf2a182e...; to be
re-pointed at the final build after the regen, counts identical);
CHAPTER_SOURCE line 100; the concept_source branch for
1.2.931-1.2.938; OVERRIDES tuples for 100.1.3 and 100.1.6 (anchored
on the standing override tail, the entries now standing before
1.2.270); CLAIM_TIGHTEN entries for 100.1.1, 100.1.3, 100.1.6;
override_evidence entries for 100.1.3 and 100.1.6. Evidence strings
keep version-shaped tokens out. Every anchor count-asserted
unique before replacing."""
import pathlib, sys
P = pathlib.Path("/home/hatch/workspace/research-tracker/epistemic/extract_registry.py")
s = P.read_text(encoding="utf-8")
def rep(old, new, name):
    global s
    n = s.count(old)
    if n != 1:
        print(f"FAIL {name}: {n} occurrences"); sys.exit(1)
    s = s.replace(old, new, 1); print("ok", name)

rep('EXPECTED_SHA = "ff94ec17cb416015d8e6c98def0bb2a2b7755db3c20d3c65513993161dd14d3c"',
    'EXPECTED_SHA = "bf2a182e2754925134cb2602c8bd0a855f73c91597354d6416833ffa16a5e8f0"',
    "EXPECTED_SHA")

rep('''    99: "Paper 081 (Stokes, 'Pasteur's Quadrant: Basic Science and Technological Innovation', Brookings Institution Press, 1997)",''',
    '''    99: "Paper 081 (Stokes, 'Pasteur's Quadrant: Basic Science and Technological Innovation', Brookings Institution Press, 1997)",
    100: "Paper 082 (Chan, Wu, Yu & Zhang, 'Stability of the smooth Casselman-Jacquet functor', arXiv:2606.06243v2, submitted 2026-06-04)",''',
    "chapter source 100")

rep('''    if scroll_no <= 930:
        return "Paper 081 (Stokes, 'Pasteur's Quadrant: Basic Science and Technological Innovation', Brookings Institution Press, 1997)"''',
    '''    if scroll_no <= 930:
        return "Paper 081 (Stokes, 'Pasteur's Quadrant: Basic Science and Technological Innovation', Brookings Institution Press, 1997)"
    if scroll_no <= 938:
        return "Paper 082 (Chan, Wu, Yu & Zhang, 'Stability of the smooth Casselman-Jacquet functor', arXiv:2606.06243v2, submitted 2026-06-04)"''',
    "concept source branch")

OVR_TAIL = '''        "substrate existed)",
    ),
    "1.1.1/1.1.1/1.2.270": ('''
OVR_NEW = '''        "substrate existed)",
    ),
    "1.1.1/1.1.1/100.1.3": (
        "True",
        "verified",
        "The house check for Paper 082, run by Emise "
        "2026-11-25: the held text (152,974 bytes -- the "
        "arXiv HTML of the version of record, fetched "
        "once and extracted whole) recomputed and "
        "searched by declaration through the house "
        "pre-processor's check harness (p083.check -- "
        "thirty-six declarations, thirty-six pass: the "
        "text stamping its own version on its first "
        "page; the four authors and their addresses "
        "closing; the version chain closing "
        "arithmetically, forty pages grown to "
        "forty-nine; the census reading the work's "
        "nineteen sections back as its section map, "
        "section four standing by its first subsection "
        "in the extraction as the census also reads it; "
        "the twelve key results of the work's own "
        "diagram each traced to its statement in the "
        "body; the filing's sums closing -- nine "
        "in-queue and twenty-eight new references "
        "making the bibliography's thirty-seven, the "
        "concept ledger at nine hundred thirty-eight, "
        "the registry at two thousand one hundred "
        "sixty-five; the queue standing preserved at "
        "624 records) -- and by hand (verify_hand.py, "
        "twenty-three checks: the four designed items "
        "each standing exactly once, quoted byte-exact "
        "from the text; the bibliography's thirty-seven "
        "entries parsed by the hand fallback, exactly "
        "one carrying an in-queue identifier; the "
        "tracker standings of the four authors) -- "
        "with four designed items carried in the "
        "chapter as the text's own slips, filed and "
        "not resolved (a submodule subscript naming "
        "the quotient's limit element in the "
        "surjectivity proof; an example citing the "
        "wrong predecessor example for its space; a "
        "lemma's malformed index set; a stray comma "
        "in a range) -- as recorded at 100.1.3, the "
        "proofs themselves attributed to their "
        "authors, no solver run from this desk",
    ),
    "1.1.1/1.1.1/100.1.6": (
        "True",
        "verified",
        "The author check for Paper 082, run by Emise "
        "2026-11-25 under charter rule 15: the held "
        "text scanned entire (152,974 characters; no "
        "'phext', 'phextura', 'exocortex', 'mirrorborn', "
        "'cyoa', 'bickford', 'scroll' or 'coordinate' "
        "-- all zero; 'sbor' once, inside the surname "
        "Osborne in the work's bibliography, a namesake "
        "substring, not the term); the built tracker "
        "scanned for the authors' full names (three "
        "standing nowhere; the fourth, Jun Yu, seven "
        "times, every standing inside Paper 036's "
        "filing, where he already stands as a "
        "researcher -- the citing paper's co-author, "
        "checked there); Will's Twitter archive "
        "(export of 2026-11-21) searched entire as "
        "data (no full name of any author; neither "
        "'Casselman' nor 'Jacquet' anywhere); the web "
        "searched for this check (the work by its "
        "exact title -- its arXiv record and mirrors, "
        "and its sequels citing it as a four-author "
        "preprint of 2026 -- and the authors' names "
        "with phext, exocortex and mirrorborn: no tie "
        "of any kind, the returns being their "
        "mathematics, their institutions and "
        "namesakes entire)",
    ),
    "1.1.1/1.1.1/1.2.270": ('''
rep(OVR_TAIL, OVR_NEW, "overrides 100")

T99 = '''    "1.1.1/1.1.1/99.1.6": "Paper 081 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; the author new to the book as a researcher, entered fresh at 1.5.6, not drawn -- his full name standing nowhere in the built tracker before this filing, his surname exactly once, as the cited authority inside 1.2.518's borrowed clause; he died in January 1997, the year the book appeared",'''
rep(T99, T99 + '''
    "1.1.1/1.1.1/100.1.1": "Paper 082 delta: the smooth Casselman-Jacquet functor paper (Chan, Wu, Yu & Zhang) -- the work Chapter 54's proof of Casselman's comparison conjecture consumed (cited there as a four-author preprint of 2026) for its finite-level globalization theorem, filed at its source: the quotient and submodule functors defined with closure for every standard parabolic, the submodule's stability, the seminorm family that prices depth, surjectivity onto the quotient with its strict short exact sequence, exactness on the Casselman-Wallach category by a transferred Artin-Rees lemma, globalization of the partial functors, the Hausdorff derivative, and the real Bernstein-Zelevinsky filtration -- eight concepts (1.2.931-1.2.938), no held concept revised (1.2.507 weighed and held: it states the quotient functor truly as Paper 036 used it, and this work confirms its stated surjection rather than correcting it), no foundation laid, cluster AR extended (its second paper; the stratum deepened downward, from the comparison the functor serves to the functor itself), cluster J weighed a twenty-ninth time and not joined (functors that transform their object; no reference consulted for a verdict spent inside a judged computation; no testimony on Q288, Q323 untouched; 1.2.716 remains J's only resident), the infrastructure alternative declined a thirteenth time under Chapter 84's restated condition, two claims by receipt (the house check at 100.1.3 -- thirty-six declarations, thirty-six pass, and twenty-three hand checks beside them; the author check at 100.1.6), queue rank 51 of the reference frontier, leg 45 of the network walk, a pre-processed pass, outside the pre-registered sample, no seal -- FILED ON THE ENTIRE TEXT: the arXiv HTML of the version of record (the citing chapter's bibliography names that version; the text stamps it on its first page), held whole, the held scope stated at 100.1.1",
    "1.1.1/1.1.1/100.1.3": "Paper 082 house check: the held text recomputed by Emise on 2026-11-25 (thirty-six declarations through the house pre-processor, thirty-six pass -- the version self-stamped on the text's first page, the authors and addresses closing, the version chain closing arithmetically, the census's section map closing, the twelve key results traced to their statements, the bibliography's thirty-seven closing as nine in-queue and twenty-eight new, the queue preserved; and the hand checks -- the four designed items standing exactly once each, the fallback's parse, the authors' tracker standings) -- with the check working as designed against the work's own text: four apparent slips standing in it, quoted byte-exact and filed unresolved, none touching a filed claim; the proofs attributed, the check verifying the record of the claims and not the mathematics",
    "1.1.1/1.1.1/100.1.6": "Paper 082 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; three authors new to the book as researchers, entered fresh at 1.5.6, not drawn -- their full names standing nowhere in the built tracker before this filing; the fourth, Jun Yu, already standing as Paper 036's co-author, his seven standings all inside that chapter -- an author of a filed work who is also an author of that work's cited foundation",''',
    "claim_tighten 100")

E99 = '''        "1.1.1/1.1.1/99.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held text scanned entire for 'phext', 'phextura', 'exocortex', 'mirrorborn', 'cyoa', 'sbor', 'bickford', 'scroll' and 'coordinate' -- all zero but 'scroll', once, in the pass's own framing of the citing record; the built tracker scanned for the author's full name and surname -- no full name anywhere, the surname once, inside 1.2.518's clause; Will's Twitter archive of 2026-11-21 searched entire as data -- neither the name nor the work's name, the surname ten times for a namesake, Jon Stokes; the web searched at the location work and once for this check, the author's name with phext, exocortex and mirrorborn -- no tie; the author died in 1997)",'''
rep(E99, E99 + '''
        "1.1.1/1.1.1/100.1.3": "Emise's own recomputation of 2026-11-25 over the held text (152,974 bytes, the arXiv HTML of the version of record fetched once and extracted whole), the declarations run through the house pre-processor's harness (run record checkfile_run.txt) and the hand work by verify_hand.py, recorded at 100.1.3 of the built phext",
        "1.1.1/1.1.1/100.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held text scanned entire for 'phext', 'phextura', 'exocortex', 'mirrorborn', 'cyoa', 'sbor', 'bickford', 'scroll' and 'coordinate' -- all zero but 'sbor', once, inside the surname Osborne in the bibliography; the built tracker scanned for the four full names -- three nowhere, the fourth seven times, all inside Paper 036's chapter; Will's Twitter archive of 2026-11-21 searched entire as data -- no author's name, and neither 'Casselman' nor 'Jacquet'; the web searched for this check, the work by its exact title and the authors' names with phext, exocortex and mirrorborn -- no tie)",''',
    "override_evidence 100")

P.write_text(s, encoding="utf-8")
print("extractor updated for Paper 082")
