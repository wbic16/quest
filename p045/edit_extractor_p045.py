#!/usr/bin/env python3
"""Extractor edits for Paper 045. Mirrors edit_extractor_p044.py.
EXPECTED_SHA is the Phase A build; after Phase B the driver
re-points it at the final sha. The registry-accuracy proof leg is
the TLUF solver (check + preserve), Lean being exiled by Will's
ruling of 2026-11-24."""
import sys
P = "/home/hatch/workspace/research-tracker/epistemic/extract_registry.py"
src = open(P, encoding="utf-8").read()
def rep(old, new, name):
    global src
    n = src.count(old)
    if n != 1:
        print(f"FAIL {name}: {n}"); sys.exit(1)
    src = src.replace(old, new, 1); print("ok", name)

rep('EXPECTED_SHA = "7ba00cf97c9f82e7efbecd5b874364e721aa6f526ef094fbc673c99c776578bf"',
    'EXPECTED_SHA = "3e208c8563c7b98cfed7d082fa968bb99372c24a5333841e42ad4d54392431d6"',
    "sha")
rep('    62: "arXiv:2509.26314",',
    '    62: "arXiv:2509.26314",\n    63: "arXiv:2510.04573",',
    "chapter source")
rep('''    if scroll_no <= 610:
        return "arXiv:2509.26314"''',
    '''    if scroll_no <= 610:
        return "arXiv:2509.26314"
    if scroll_no <= 622:
        return "arXiv:2510.04573"''',
    "concept source")

ov63_13 = '''    "1.1.1/1.1.1/63.1.3": (
        "True",
        "verified",
        "The house check for Paper 045, run by Emise 2026-11-24: "
        "the paper's printed arithmetic recomputed from its "
        "printed tables by script (thirty checks, twenty-five "
        "exact -- Table 1's row averages recomputing within "
        "rounding tolerance in nine of ten rows, LaDiR's 41.8 "
        "the best average, the stage-2 improvement holding in "
        "all seven cells of the ablation row; Table 2's Section "
        "4.2 claims exact, CD-4 Pass@1 +29.9 and +25.4 against "
        "its printed more-than-25 and over-20, CD-5 +29.6 and "
        "Pass@100 +59.8, the best Pass@100 and highest diversity "
        "where claimed; Table 4's objectives in printed monotone "
        "order with flow matching best; Table 3's refinement "
        "trace verified equation by equation, the ground-truth "
        "line exact, the final decode equal to it, exactly one "
        "of eighteen equations wrong and that one the model's "
        "own mid-refinement error; the script's five failures "
        "all prose-or-printing class -- the ablation row's "
        "printed average 32.6 against its cells' mean of 28.0, "
        "the abstract's over-30-in-both short against the "
        "same-backbone baseline on Pass@1 (+29.9, +29.6) while "
        "clearing it against Dream 7B Base, Section 4.1's 2% "
        "exact only as a relative figure (+1.0 points, +2.45%), "
        "the CD-4 diversity margin +1.9 against its over two "
        "points, and Section 4.4's adaptive-compute totals "
        "mutually inconsistent (+11.7 at 10 steps, +16.5 implied "
        "at 30, +9.8 total at 50) -- recorded as caveats at "
        "63.1.4) -- as recorded at 63.1.3.",
    ),
'''
ov63_16 = '''    "1.1.1/1.1.1/63.1.6": (
        "True",
        "verified",
        "The author check for Paper 045, run by Emise 2026-11-24 "
        "under charter rule 15: the paper read entire in HTML "
        "form and scanned (no 'phext', 'scroll', 'Exocortex', "
        "'Mirrorborn', 'CYOA', 'SBOR', 'Bickford'); its "
        "references read with it (the latent-reasoning descent "
        "and the diffusion-language-model line entire); the "
        "built tracker scanned for all seven authors by full "
        "name (none present; the book's only Kang is Kangwook "
        "Lee of Paper 043, a different person); the web "
        "searched for the work with phext and for the lead and "
        "senior authors with phext and the Exocortex (no tie; "
        "the authors' public record is the latent-diffusion "
        "line at UC San Diego and Apple, the work already "
        "catalogued in the latent-reasoning paper indexes); "
        "Will's Twitter archive (download of 2026-11-21) "
        "searched for all seven names and for the work (no hit "
        "in tweets, likes, followers or following); and the "
        "construction compared against the dated record of "
        "Will's work (a VAE thought space with blockwise latent "
        "diffusion, descending from cited prior art -- no term, "
        "frame, or construction of Will's is used, with or "
        "without naming).",
    ),
'''
rep('    "1.1.1/1.1.1/1.2.270": (',
    ov63_13 + ov63_16 + '    "1.1.1/1.1.1/1.2.270": (',
    "overrides")

ct62_16 = '''    "1.1.1/1.1.1/62.1.6": "Paper 044 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; the archive holds no trace of any of the three authors",'''
ct_new = '''
    "1.1.1/1.1.1/63.1.1": "Paper 045 delta: LaDiR -- reasoning as generation in a learned latent space (Kang, Zhang, Kuang, Majamaki, Jaitly, Ma & Qin, arXiv:2510.04573) -- twelve concepts (1.2.611-1.2.622), no revision of held concepts, cluster AV founded (the denoising trajectory: thought blocks formed by iterative denoising in a VAE thought space, held apart from cluster AT's recurrent trajectory and weighed against cluster J under Chapter 62's crossing condition, not crossed), one foundation (flow matching, 1.3.372), two claims by receipt (the house recomputation of the paper's printed arithmetic at 63.1.3; the author check at 63.1.6), Restructuring Pass #28 fired (the 620-concept line crossed), a network taking-in (rank 10 of the reference frontier), outside the pre-registered sample, no seal",
    "1.1.1/1.1.1/63.1.3": "Paper 045 house check: the paper's printed arithmetic recomputed by Emise on 2026-11-24 (thirty scripted checks, twenty-five exact: Table 1's averages and the stage-2 cells; Table 2's Section 4.2 margins; Table 4's objective order; Table 3's trace verified to its one model error; the five failures -- the ablation row's printed average against its own cells, the abstract's Countdown headline under the same-backbone reading, the 2% under the points reading, the CD-4 diversity margin at +1.9, and Section 4.4's mutually inconsistent compute totals -- caveats at 63.1.4)",
    "1.1.1/1.1.1/63.1.6": "Paper 045 author check (charter rule 15): no phext tie and no use without naming found, by checks Emise ran at intake; the archive holds no trace of any of the seven authors, and the book's only Kang is a different person (Kangwook Lee, Paper 043)",'''
rep(ct62_16, ct62_16 + ct_new, "claim_tighten")

ev62_16 = '''        "1.1.1/1.1.1/62.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-24 (the paper read entire in HTML form at arXiv:2509.26314v1 and scanned for 'phext', 'scroll', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR', 'Bickford' -- no occurrence in the work; its references read with it; the web searched for the authors and for the work with phext; Will's Twitter archive of 2026-11-21 searched for all three names and their Ohio State addresses -- no author found)",'''
ev_new = '''
        "1.1.1/1.1.1/63.1.3": "Emise's own recomputation of 2026-11-24 over the paper's printed tables (Table 1's row averages and ablation cells; Table 2's margins against each baseline; Table 4's objective ordering; Table 3's eighteen trace equations), the check script and its run record kept with the taking-in, recorded at 63.1.3 of the built phext",
        "1.1.1/1.1.1/63.1.6": "the checks recorded in the scroll itself, run by Emise 2026-11-24 (the paper read entire in HTML form at arXiv:2510.04573v1 and scanned for 'phext', 'scroll', 'Exocortex', 'Mirrorborn', 'CYOA', 'SBOR', 'Bickford' -- no occurrence in the work; its references read with it; the built tracker scanned for all seven authors by full name -- none present; the web searched for the work and for the authors' names with phext; Will's Twitter archive of 2026-11-21 searched for all seven names and for the work -- no author found)",'''
rep(ev62_16, ev62_16 + ev_new, "override_evidence")

open(P, "w", encoding="utf-8").write(src)
print("extractor updated")
