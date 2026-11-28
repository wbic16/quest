#!/usr/bin/env python3
"""Paper 081 extractor edit: mirror of edit_extractor_p080.py.
EXPECTED_SHA pointed at the Phase A build (96640a3a...; to be
re-pointed at the final build after the regen, counts identical);
CHAPTER_SOURCE line 99; the concept_source branch for
1.2.927-1.2.930; OVERRIDES tuples for 99.1.3 and 99.1.6 (anchored
on the standing override tail, the entries now standing before
1.2.270); CLAIM_TIGHTEN entries for 99.1.1, 99.1.3, 99.1.6;
override_evidence entries for 99.1.3 and 99.1.6. Evidence strings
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

rep('EXPECTED_SHA = "a914a26fe92b01038df5471fefcb8fdf5cc3f60e18c94ca1bd9cd2d2b5a7e647"',
    'EXPECTED_SHA = "96640a3a481ef0ed32d57c7d4b89758aa3311affb945681f3bd5379bd6b4c109"',
    "EXPECTED_SHA")

rep('''    98: "Paper 080 (Moreira Tomei & Klein Teeselink, 'What Jobs Can AI Learn? Measuring Exposure by Reinforcement Learning', arXiv:2605.02598v2, submitted 2026-05-04)",''',
    '''    98: "Paper 080 (Moreira Tomei & Klein Teeselink, 'What Jobs Can AI Learn? Measuring Exposure by Reinforcement Learning', arXiv:2605.02598v2, submitted 2026-05-04)",
    99: "Paper 081 (Stokes, 'Pasteur's Quadrant: Basic Science and Technological Innovation', Brookings Institution Press, 1997)",''',
    "chapter source 99")

rep('''    if scroll_no <= 926:
        return "Paper 080 (Moreira Tomei & Klein Teeselink, 'What Jobs Can AI Learn? Measuring Exposure by Reinforcement Learning', arXiv:2605.02598v2, submitted 2026-05-04)"''',
    '''    if scroll_no <= 926:
        return "Paper 080 (Moreira Tomei & Klein Teeselink, 'What Jobs Can AI Learn? Measuring Exposure by Reinforcement Learning', arXiv:2605.02598v2, submitted 2026-05-04)"
    if scroll_no <= 930:
        return "Paper 081 (Stokes, 'Pasteur's Quadrant: Basic Science and Technological Innovation', Brookings Institution Press, 1997)"''',
    "concept source branch")

OVR_TAIL = '''        "economics listing, and coverage of the work "
        "itself)",
    ),
    "1.1.1/1.1.1/1.2.270": ('''
OVR_NEW = '''        "economics listing, and coverage of the work "
        "itself)",
    ),
    "1.1.1/1.1.1/99.1.3": (
        "True",
        "verified",
        "The house check for Paper 081, run by Emise "
        "2026-11-25: the held text (7,723 bytes -- the "
        "publisher's description entire, the book's "
        "contents, its catalogue record, three verbatim "
        "fragments quoted with page anchors in citing "
        "scholarship, the citing record's operative "
        "statement, and the quadrant table as rendered "
        "in the reference literature) recomputed and "
        "searched by declaration through the house "
        "pre-processor's check harness (p082.check -- "
        "thirty-three declarations, thirty-three pass: "
        "the identity closing across the publisher's "
        "page, the Archive's catalogue and an "
        "independent bibliography entry; the contents' "
        "five chapters and two closing parts closing, "
        "the census reading the five titles back as the "
        "held text's section map; the bibliography's "
        "span at pages 153-173 closing arithmetically "
        "at twenty-one pages; the fragments standing "
        "verbatim and in page order; the citing "
        "record's quadrant thresholds closing entire "
        "-- four cells, no overlaps, no gaps on its "
        "one-to-five scales; the queue standing "
        "preserved at 624 records) -- and by hand "
        "(verify_hand.py, eighteen checks: the surname "
        "standing exactly once in the built tracker, "
        "at the borrowed clause inside 1.2.518; the "
        "phext terms absent from the held text, the "
        "one 'scroll' being the pass's own framing "
        "word; the three recorded extents pairwise "
        "distinct) -- with two designed items carried "
        "as questions (the book's length unreconciled "
        "across its own records, Q363; the fourth cell "
        "unnamed in the work's table and named by its "
        "borrowers, Q362) -- as recorded at 99.1.3, "
        "where the book's body is not held and "
        "everything beyond the held basis stands "
        "attributed in the chapter, no solver run from "
        "this desk",
    ),
    "1.1.1/1.1.1/99.1.6": (
        "True",
        "verified",
        "The author check for Paper 081, run by Emise "
        "2026-11-25 under charter rule 15: the held "
        "text scanned entire (7,723 characters; no "
        "'phext', 'phextura', 'exocortex', 'mirrorborn', "
        "'cyoa', 'bickford' or 'coordinate' -- all "
        "zero; 'sbor' zero; 'scroll' once, in the "
        "pass's own framing of the citing record, not "
        "in any text of the work's); the built tracker "
        "scanned for the author's full name and "
        "surname (no full name anywhere; the surname "
        "exactly once, as the cited authority inside "
        "the borrowed clause of 1.2.518 -- the author "
        "new to the book as a researcher, no returning "
        "vector to update); Will's Twitter archive "
        "(export of 2026-11-21) searched entire as "
        "data (neither the full name nor the work's "
        "name nor 'Pasteur'; the surname ten times, "
        "every one a user mention of Jon Stokes, a "
        "different person entire); the web searched at "
        "the filing's location work and once for this "
        "check (the work's own record entire -- "
        "publisher, catalogue, citing scholarship, the "
        "author's university obituary -- and the "
        "author's name with phext, exocortex and "
        "mirrorborn: no tie of any kind; the author "
        "died in January 1997, the year of the book's "
        "publication and twenty-five years before the "
        "substrate existed)",
    ),
    "1.1.1/1.1.1/1.2.270": ('''
rep(OVR_TAIL, OVR_NEW, "overrides 99")

T98 = '''    "1.1.1/1.1.1/98.1.6": "Paper 080 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; both authors new to the book as authors, entered fresh at 1.5.6, neither drawn -- no full name of either standing anywhere in the built tracker before this filing, their surnames standing twice each as the makers of the index the citing chapter borrowed, in its scroll and in its author-check verdict",'''
rep(T98, T98 + '''
    "1.1.1/1.1.1/99.1.1": "Paper 081 delta: the Pasteur's-quadrant book (Stokes) -- the framework Chapter 55's task dimensions borrowed in one clause ('Pasteur's quadrant (Stokes 1997)'; its documentation reading 'After Stokes (1997)') filed from its source: research classified by two independent goals, the quest for fundamental understanding and considerations of use, giving four cells of which the work names three (Bohr's, Edison's, and Pasteur's -- use-inspired basic research), the fourth standing unnamed in the work's table and named 'neither' by the citing record -- four concepts (1.2.927-1.2.930), no held concept revised (1.2.518 weighed and held: it states no construction of Stokes's, one clause naming a dimension), no foundation laid, cluster AS extended (its third paper; the stratum widened a second time, from research work and work entire to research itself), cluster J weighed a twenty-eighth time and not joined (a classification published, not a verdict spent inside a judged computation; no testimony on Q288, Q323 untouched; 1.2.716 remains J's only resident), the infrastructure alternative declined a twelfth time under Chapter 84's restated condition, two claims by receipt (the house check at 99.1.3 -- thirty-three declarations, thirty-three pass, and eighteen hand checks beside them; the author check at 99.1.6), queue rank 49 of the reference frontier, leg 44 of the network walk, a pre-processed pass, outside the pre-registered sample, no seal -- FILED ON PARTIAL TEXT: the book's body is not publicly readable (the Archive's scan loan-restricted, no posted text found), the held basis being the publisher's description, the book's contents, its catalogue record, three verbatim fragments, and the citing record's operative statement, the held scope stated at 99.1.1",
    "1.1.1/1.1.1/99.1.3": "Paper 081 house check: the held text recomputed by Emise on 2026-11-25 (thirty-three declarations through the house pre-processor, thirty-three pass -- the identity closing across publisher, catalogue and bibliography entry, the contents closing, the bibliography's span closing arithmetically, the fragments verbatim and in page order, the citing record's thresholds closing entire, the queue preserved; and the hand checks -- the surname's single standing in the tracker, the terms' absence, the extents' disagreement -- with the check working as designed against the work's own record: its records disagree on its length (cited at page 196, retailed at 200 pages, catalogued at 180) and its table names three classes where its borrowers run four), the book's body not held, everything beyond the held basis attributed",
    "1.1.1/1.1.1/99.1.6": "Paper 081 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; the author new to the book as a researcher, entered fresh at 1.5.6, not drawn -- his full name standing nowhere in the built tracker before this filing, his surname exactly once, as the cited authority inside 1.2.518's borrowed clause; he died in January 1997, the year the book appeared",''',
    "claim_tighten 99")

E98 = '''        "1.1.1/1.1.1/98.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held paper text scanned entire for 'phext', 'phextura', 'exocortex', 'mirrorborn', 'cyoa', 'sbor', 'bickford', 'scroll' and 'coordinate' -- all zero but 'sbor', four times, every one inside the surname Osborne; the built tracker scanned for both full names and both surnames -- no full name anywhere, each surname twice as the borrowed index's makers; Will's Twitter archive of 2026-11-21 searched entire as data -- neither name, and not the work's name, one surname's string once for an actress of that name in a joke; the web searched twice, the work by its exact title and the authors with phext, exocortex and mirrorborn -- no tie)",'''
rep(E98, E98 + '''
        "1.1.1/1.1.1/99.1.3": "Emise's own recomputation of 2026-11-25 over the held text (7,723 bytes assembled from the publisher's page, the publisher's metadata, the Archive's catalogue record, and citing scholarship fetched entire), the declarations run through the house pre-processor's harness (run record checkfile_run.txt) and the hand work by verify_hand.py, recorded at 99.1.3 of the built phext",
        "1.1.1/1.1.1/99.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held text scanned entire for 'phext', 'phextura', 'exocortex', 'mirrorborn', 'cyoa', 'sbor', 'bickford', 'scroll' and 'coordinate' -- all zero but 'scroll', once, in the pass's own framing of the citing record; the built tracker scanned for the author's full name and surname -- no full name anywhere, the surname once, inside 1.2.518's clause; Will's Twitter archive of 2026-11-21 searched entire as data -- neither the name nor the work's name, the surname ten times for a namesake, Jon Stokes; the web searched at the location work and once for this check, the author's name with phext, exocortex and mirrorborn -- no tie; the author died in 1997)",''',
    "override_evidence 99")

P.write_text(s, encoding="utf-8")
print("extractor updated for Paper 081")
