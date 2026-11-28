#!/usr/bin/env python3
"""Paper 080 extractor edit: mirror of edit_extractor_p079.py.
EXPECTED_SHA re-pointed at the Phase A build (2d04fba7...;
re-pointed again at the final build after the regen; counts
must be identical); CHAPTER_SOURCE line 98; the concept_source
branch for 1.2.921-1.2.926; OVERRIDES tuples for 98.1.3 and
98.1.6 (anchored on Paper 079's override tail, the entries now
standing before 1.2.270); CLAIM_TIGHTEN entries for 98.1.1,
98.1.3, 98.1.6; override_evidence entries for 98.1.3 and
98.1.6. Evidence strings keep arXiv identifiers and
version-shaped tokens out (the phextura converter reads
version-shaped tokens as coordinates). Every anchor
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

rep('EXPECTED_SHA = "75c0dec98529916c2f465aabe61197a9b4e97e9b6b94721630960dddaa61aa8d"',
    'EXPECTED_SHA = "9ec67f2e2b3495a6a6afe560baf39ba4c98ac73ece7ce388c7c544720c5abaaa"',
    "EXPECTED_SHA")

rep('''    97: "Paper 079 (Prairie et al., 'Parcae: Scaling Laws For Stable Looped Language Models', arXiv:2604.12946v1, submitted 2026-04-14)",''',
    '''    97: "Paper 079 (Prairie et al., 'Parcae: Scaling Laws For Stable Looped Language Models', arXiv:2604.12946v1, submitted 2026-04-14)",
    98: "Paper 080 (Moreira Tomei & Klein Teeselink, 'What Jobs Can AI Learn? Measuring Exposure by Reinforcement Learning', arXiv:2605.02598v2, submitted 2026-05-04)",''',
    "chapter source 98")

rep('''    if scroll_no <= 920:
        return "Paper 079 (Prairie et al., 'Parcae: Scaling Laws For Stable Looped Language Models', arXiv:2604.12946v1, submitted 2026-04-14)"''',
    '''    if scroll_no <= 920:
        return "Paper 079 (Prairie et al., 'Parcae: Scaling Laws For Stable Looped Language Models', arXiv:2604.12946v1, submitted 2026-04-14)"
    if scroll_no <= 926:
        return "Paper 080 (Moreira Tomei & Klein Teeselink, 'What Jobs Can AI Learn? Measuring Exposure by Reinforcement Learning', arXiv:2605.02598v2, submitted 2026-05-04)"''',
    "concept source branch")

OVR_TAIL = '''        "workshop predecessor, and coverage of the work "
        "itself)",
    ),
    "1.1.1/1.1.1/1.2.270": ('''
OVR_NEW = '''        "workshop predecessor, and coverage of the work "
        "itself)",
    ),
    "1.1.1/1.1.1/98.1.3": (
        "True",
        "verified",
        "The house check for Paper 080, run by Emise "
        "2026-11-25: the work's internal arithmetic "
        "recomputed against the held text -- by declaration "
        "through the house pre-processor's check harness "
        "(p080.check -- seventy-eight declarations, "
        "seventy-eight pass: the coverage arithmetic "
        "closing entire (the submitted task count less the "
        "fifty-eight without a valid primary score; the "
        "fifty-eight decomposing as printed, eight without "
        "a gate decision and fifty passing the gate but "
        "incomplete; the other annotators' missing counts "
        "closing the same way; the three models' common "
        "sample implying exactly one task missing under "
        "two of them); the gate split closing (the failing "
        "count at its printed share of the scored tasks, "
        "the passing count standing, and the printed task "
        "mean reproduced from the conditional mean over "
        "the passing share); the principal-component table "
        "closing entire (the eigenvalues summing to the "
        "printed total at rounding, every variance share "
        "and the cumulative column recomputing, the second "
        "component's dominant loading matching its prose); "
        "the wage-and-seniority regression table's "
        "coefficients standing as printed, the prose "
        "roundings following, and the printed seniority "
        "peaks recomputing exactly from the coefficients; "
        "the comparison table's sixteen correlations "
        "standing in printed order against the text's own "
        "quoted values; the quadrant table closing entire "
        "(occupation counts summing, shares summing, the "
        "off-diagonal quadrants at their printed position "
        "total); five further tables standing row by row, "
        "including the scoreboard panel's descending order "
        "and its ten zero-scored occupations; the designed "
        "fragments present verbatim; the tables arm's "
        "shapes) -- and by hand (verify_tables.py, "
        "thirty-one checks: the same closures recomputed "
        "independently, the two-abstracts assertions "
        "verified against three held artifacts (both "
        "abstract pages serving the first version's "
        "abstract; the second version's abstract standing "
        "in the paper text; the first abstract's "
        "validation clause occurring nowhere in the "
        "second version's body), and the bibliography "
        "counted at forty-one entries) -- with the "
        "designed items carried as questions (the two "
        "abstracts, Q357; the unreported audit yield, "
        "Q358; the fifty-eight's distribution, Q359) and "
        "one rounding grain recorded in the scroll (the "
        "quadrant table's position components against its "
        "printed total) -- as recorded at 98.1.3, where no "
        "solver was run from this desk and every index "
        "value stands attributed, the figure-borne "
        "profiles and the proprietary employment "
        "aggregates carried as caveats at 98.1.4, and the "
        "hand work recorded as hand work",
    ),
    "1.1.1/1.1.1/98.1.6": (
        "True",
        "verified",
        "The author check for Paper 080, run by Emise "
        "2026-11-25 under charter rule 15: the held paper "
        "text scanned entire (89,514 characters; no "
        "'phext', 'phextura', 'exocortex', 'mirrorborn', "
        "'cyoa', 'bickford', 'scroll' or 'coordinate' -- "
        "all zero; 'sbor' four times, every one inside "
        "the surname Osborne in citations of the "
        "employment-futures literature); the built "
        "tracker scanned for both authors' full names and "
        "surnames (no full name anywhere; each surname "
        "twice, every standing as the maker of the index "
        "the citing chapter borrowed -- in that index's "
        "own scroll and in the citing chapter's "
        "author-check verdict -- both authors new to the "
        "book as authors, no returning vector to update); "
        "Will's Twitter archive (export of 2026-11-21) "
        "searched entire as data (neither full name, nor "
        "the work's name; one surname's string once, an "
        "actress of that name in a retweeted anagram "
        "joke, a different person entire); the web "
        "searched twice, the work by its exact title and "
        "the authors with phext, exocortex and mirrorborn "
        "(no tie in either; the surfaces are the work's "
        "own record, its public data release, its "
        "economics listing, and coverage of the work "
        "itself)",
    ),
    "1.1.1/1.1.1/1.2.270": ('''
rep(OVR_TAIL, OVR_NEW, "overrides 98")

T97 = '''    "1.1.1/1.1.1/97.1.6": "Paper 079 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; all four authors new to the book as authors, entered fresh at 1.5.6, none drawn -- no full name of any of the four standing anywhere in the built tracker before this filing, the first author's surname standing only as this work's own citation in the citing chapter's lineage lists",'''
rep(T97, T97 + '''
    "1.1.1/1.1.1/98.1.1": "Paper 080 delta: the RL-exposure paper (Moreira Tomei & Klein Teeselink) -- every task in the occupational classification scored for whether it could become a reinforcement-learning training environment: a binary physical gate zeroing embodied tasks unscored, structured reasoning before scoring, eight dimensions at equal weight rescaled to a hundred, occupation scores as importance-weighted means -- six concepts (1.2.921-1.2.926), one held concept revised (1.2.519, the index itself: the founding construction now stated first, the citing chapter's three-dimension principal-component port as its descendant), no foundation laid, no word coined, cluster AS extended (its second paper; the stratum widened from the anatomy of research work to the anatomy of work itself, the citing relation running backward -- Chapter 55 borrowed three of this index's dimensions forty-three chapters before the founding work was held), cluster J weighed a twenty-seventh time and not joined (the annotators' verdicts spent on a published index, not inside a judged computation; the binding-constraint audit checking the annotator against its own prediction, the reference being the judged object's other half; the weighing does not testify on Q288 and leaves Q323's shape untouched; 1.2.716 remains J's only resident), the infrastructure alternative declined an eleventh time under Chapter 84's restated condition, two claims by receipt (the house check at 98.1.3 -- seventy-eight declarations, seventy-eight pass, and thirty-one hand checks beside them; the author check at 98.1.6), queue rank 47 of the reference frontier, leg 42 of the network walk, a pre-processed pass, outside the pre-registered sample, no seal",
    "1.1.1/1.1.1/98.1.3": "Paper 080 house check: the work's internal arithmetic recomputed by Emise on 2026-11-25 against the held text (seventy-eight declarations through the house pre-processor, seventy-eight pass -- the coverage and gate arithmetic closing entire, the principal-component table closing entire, the regression coefficients and seniority peaks recomputing, the comparison correlations standing in printed order, the quadrant machine closing, five further tables standing row by row; and the hand checks -- the same closures independently, the two abstracts verified across three held artifacts, the bibliography counted -- with the check working as designed against the work's own record: the abstract the record serves belongs to the first version, its top occupations withdrawn and its validation clause nowhere kept in the second version's body), no solver run from this desk, the scores attributed",
    "1.1.1/1.1.1/98.1.6": "Paper 080 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; both authors new to the book as authors, entered fresh at 1.5.6, neither drawn -- no full name of either standing anywhere in the built tracker before this filing, their surnames standing twice each as the makers of the index the citing chapter borrowed, in its scroll and in its author-check verdict",''',
    "claim_tighten 98")

E97 = '''        "1.1.1/1.1.1/97.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held paper text scanned entire for 'phext', 'phextura', 'exocortex', 'mirrorborn', 'cyoa', 'sbor', 'bickford', 'scroll' and 'coordinate' -- all zero; the built tracker scanned for all four full names and all four surnames -- no full name anywhere, two surnames zero, one standing only inside ordinary words and a different researcher's citation, the first author's surname three times as this work's own citation; Will's Twitter archive of 2026-11-21 searched entire as data -- no author's name, and not the work's name; the web searched twice, the work by its exact title and the authors with phext, exocortex and mirrorborn -- no tie)",'''
rep(E97, E97 + '''
        "1.1.1/1.1.1/98.1.3": "Emise's own recomputation of 2026-11-25 over the held text (327,685 bytes of HTML) and its extracted text, the declarations run through the house pre-processor's harness (run record checkfile_run.txt) and the hand work by verify_tables.py, recorded at 98.1.3 of the built phext",
        "1.1.1/1.1.1/98.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-25 (the held paper text scanned entire for 'phext', 'phextura', 'exocortex', 'mirrorborn', 'cyoa', 'sbor', 'bickford', 'scroll' and 'coordinate' -- all zero but 'sbor', four times, every one inside the surname Osborne; the built tracker scanned for both full names and both surnames -- no full name anywhere, each surname twice as the borrowed index's makers; Will's Twitter archive of 2026-11-21 searched entire as data -- neither name, and not the work's name, one surname's string once for an actress of that name in a joke; the web searched twice, the work by its exact title and the authors with phext, exocortex and mirrorborn -- no tie)",''',
    "override_evidence 98")

P.write_text(s, encoding="utf-8")
print("extractor updated for Paper 080")
