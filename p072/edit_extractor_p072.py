#!/usr/bin/env python3
"""Paper 072 extractor edit: mirror of edit_extractor_p071.py,
written against the extractor's actual forms (verified
first-hand this pass): EXPECTED_SHA re-pointed at the Phase A
build (re-pointed again at the final build after the Section
4 regen; counts must be identical); CHAPTER_SOURCE line 90;
the concept_source branch for 1.2.868-1.2.874; OVERRIDES
tuples for 90.1.3 and 90.1.6 (anchored on Paper 071's
override tail, the entry now standing before 1.2.270);
CLAIM_TIGHTEN entries for 90.1.1, 90.1.3, 90.1.6;
override_evidence entries for 90.1.3 and 90.1.6. Evidence
strings keep arXiv identifiers and version-shaped tokens
out (the phextura converter reads version-shaped tokens as
coordinates -- leg 26's lesson). Every anchor
count-asserted unique before replacing."""
import pathlib, sys
P = pathlib.Path("/home/hatch/workspace/research-tracker/epistemic/extract_registry.py")
s = P.read_text(encoding="utf-8")
def rep(old, new, name):
    global s
    n = s.count(old)
    if n != 1:
        print(f"FAIL {name}: {n} occurrences"); sys.exit(1)
    s = s.replace(old, new, 1); print("ok", name)

rep('EXPECTED_SHA = "734d3af28ee296cb5170d476b0a3345bf9e5df9b05874a594eefc90e7565f28e"',
    'EXPECTED_SHA = "60dfa58f06bf748bf06c310855271cf4e959f8015628d926e0799d174e711f75"',
    "EXPECTED_SHA")

rep('''    89: "Paper 071 (Austin et al., 'Program Synthesis with Large Language Models', arXiv:2108.07732v1, submitted 2021-08-16)",''',
    '''    89: "Paper 071 (Austin et al., 'Program Synthesis with Large Language Models', arXiv:2108.07732v1, submitted 2021-08-16)",
    90: "Paper 072 (Cobbe et al., 'Training Verifiers to Solve Math Word Problems', arXiv:2110.14168v2, submitted 2021-10-27)",''',
    "chapter source 90")

rep('''    if scroll_no <= 867:
        return "Paper 071 (Austin et al., 'Program Synthesis with Large Language Models', arXiv:2108.07732v1, submitted 2021-08-16)"''',
    '''    if scroll_no <= 867:
        return "Paper 071 (Austin et al., 'Program Synthesis with Large Language Models', arXiv:2108.07732v1, submitted 2021-08-16)"
    if scroll_no <= 874:
        return "Paper 072 (Cobbe et al., 'Training Verifiers to Solve Math Word Problems', arXiv:2110.14168v2, submitted 2021-10-27)"''',
    "concept source branch")

OVR_TAIL = '''        "record and its afterlife of reviews)",
    ),
    "1.1.1/1.1.1/1.2.270": ('''
OVR_NEW = '''        "record and its afterlife of reviews)",
    ),
    "1.1.1/1.1.1/90.1.3": (
        "True",
        "verified",
        "The house check for Paper 072, run by Emise 2026-11-25: "
        "the work's internal arithmetic recomputed against the "
        "held text -- by declaration through the house "
        "pre-processor's check harness (p072.check -- seven "
        "declarations, seven pass: the single appendix table's "
        "shape at twenty-three rows by one column, its cells "
        "empty in the extraction on this dialect; the split "
        "closing at 8,500; the size ratio standing at 29.1667; "
        "the ablation difference at 15.4 points; the fallen "
        "share at 0.2524; two load-bearing sentences present) "
        "-- and by hand (verify_tables.py: twenty-three "
        "checks, twenty-three pass -- the split and the "
        "twenty-nine references closing; the related-dataset "
        "census as printed; the recipe stated in body and "
        "appendix and agreeing, epochs, dropout, the "
        "hundred-completion budget, the batch-size factor of "
        "four, the three-hundred-completion exception "
        "declared in the table's own note; the four base "
        "learning rates falling strictly with size; the error "
        "census standing inside its own appendix bound, 1.7 "
        "percent against below two; and the designed negative "
        "-- the body text's percentages exactly four, no "
        "headline solve rate standing in the text, the "
        "central comparison figure-borne only) -- as recorded "
        "at 90.1.3, where no model was run from this desk and "
        "every generation score stands attributed, the "
        "figure-borne comparison, the single largest-model "
        "run, the self-labelled naive extrapolation, the "
        "disclosed buggy calculator and the answer-only "
        "labels carried as caveats at 90.1.4, and the hand "
        "work recorded as hand work",
    ),
    "1.1.1/1.1.1/90.1.6": (
        "True",
        "verified",
        "The author check for Paper 072, run by Emise "
        "2026-11-25 under charter rule 15: the held paper "
        "text scanned entire (42,677 characters; no 'phext', "
        "'Phext', 'scrollspace', 'Mirrorborn', 'Exocortex', "
        "'wbic16' or 'Bickford'; 'scroll' and 'coordinate' "
        "zero times each); the built tracker scanned for all "
        "twelve names (five zero; seven occurring only as "
        "co-authors of Paper 070, checked in full there -- "
        "seven authors returning, their vectors drawn in "
        "this chapter's researchers entry from their Paper "
        "070 balances on the standing basis, this filing's "
        "increments carried whole; 'Kaiser' once more as a "
        "surname in another work's byline); Will's Twitter "
        "archive (export of 2026-11-21) searched entire as "
        "data (one author as a mentioned account in another "
        "user's tweet, a metadata entry; one author twice, "
        "both the same quoted tweet about a company's "
        "funding round, carried twice in the export; neither "
        "touches phext); the web searched twice, the authors "
        "with the work and with phext, Bickford and "
        "Exocortex (no tie in either; the first surfaces the "
        "paper, its arXiv record, the laboratory's own "
        "announcement and independent reviews; the second's "
        "one surname hit a different Bickford entire)",
    ),
    "1.1.1/1.1.1/1.2.270": ('''
rep(OVR_TAIL, OVR_NEW, "overrides 90")

T89 = '''    "1.1.1/1.1.1/89.1.6": "Paper 071 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; ten of the eleven authors new to the book, entered fresh at 1.5.6; Charles Sutton returning from Paper 017, his vector drawn in this chapter's entry from that entry's collective drawing carried forward",'''
rep(T89, T89 + '''
    "1.1.1/1.1.1/90.1.1": "Paper 072 delta: the verifiers paper (Cobbe et al.) -- GSM8K, 8,500 grade-school word problems whose key is worked solutions in natural language, and a verifier trained on the generator's own sampled solutions labeled by their final answers alone, spent by ranked selection over a hundred samples -- seven concepts (1.2.868-1.2.874), no foundation laid, no held concept revised, no word coined, cluster AY extended (its eighth paper; the examination country's founding for mathematics and its first trained judge), the infrastructure founding weighed under Chapter 84's restated condition and declined a fifth time, cluster J weighed a nineteenth time and not joined (the labels spent on the judge's training before any judged run, Chapter 88's teacher form at the second remove; the selection's verdicts spent on finished candidates after each run, the locus absent under Chapter 84's narrowing; the token-level verdict running along the judged object's length and never spent; the weighing testifies on Q288 as narrowed and carries its forward edge at Q323; 1.2.716 remains J's only resident), no restructuring falls due (874 canonical concepts, short of the 880 line set by Pass #40), two claims by receipt (the house check at 90.1.3 -- seven declarations, seven pass, and twenty-three hand checks; the author check at 90.1.6), queue rank 36 of the reference frontier, leg 33 of the network walk, a pre-processed pass, outside the pre-registered sample, no seal",
    "1.1.1/1.1.1/90.1.3": "Paper 072 house check: the work's internal arithmetic recomputed by Emise on 2026-11-25 against the held text (seven declarations through the house pre-processor, seven pass -- the single appendix table's shape standing, its cells empty in the extraction on this dialect and the numerics worked by hand; and twenty-three hand checks -- the split and bibliography closing, the related-dataset census as printed, the recipe agreeing across body and appendix, the learning rates falling strictly, the error census inside its own bound -- with one line the check working as designed against the work's own pages: no headline solve rate stands in the text, the central comparison existing only as curves in a figure), no model run from this desk, the generation scores attributed",
    "1.1.1/1.1.1/90.1.6": "Paper 072 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; five of the twelve authors new to the book, entered fresh at 1.5.6; seven returning from Paper 070, their vectors drawn in this chapter's entry from their Paper 070 balances carried forward on the standing basis",''',
    "claim_tighten 90")

E89 = '''        "1.1.1/1.1.1/89.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held paper text scanned entire for 'phext', 'phextura', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR', 'Bickford', 'scroll' and 'coordinate' -- all zero; the built tracker scanned for all eleven names -- ten zero, 'Charles Sutton' once as Paper 017's co-author in its collective line; Will's Twitter archive of 2026-11-21 searched entire as data -- no author's name at all, the work's phrase 'program synthesis' four times in its public sense; the web searched twice, the authors with the work and with phext, Bickford and Exocortex -- no tie)",'''
rep(E89, E89 + '''
        "1.1.1/1.1.1/90.1.3": "Emise's own recomputation of 2026-11-25 over the held text (127,021 bytes of HTML, sha256 3a5b3ca3...) and its extracted table, the declarations run through the house pre-processor's harness (run record checkfile_run.txt) and the hand work by verify_tables.py, recorded at 90.1.3 of the built phext",
        "1.1.1/1.1.1/90.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held paper text scanned entire for 'phext', 'Phext', 'scrollspace', 'Mirrorborn', 'Exocortex', 'wbic16', 'Bickford', 'scroll' and 'coordinate' -- all zero; the built tracker scanned for all twelve names -- five zero, seven only as Paper 070 standings, 'Kaiser' once more as another work's byline surname; Will's Twitter archive of 2026-11-21 searched entire as data -- one author as a mention record, one twice in a single quoted tweet about a company's funding, neither tied to phext; the web searched twice, the authors with the work and with phext, Bickford and Exocortex -- no tie)",''',
    "override_evidence 90")

P.write_text(s, encoding="utf-8")
print("extractor updated for Paper 072")
