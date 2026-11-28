# Paper 097 — distillation (leg 61 of the network walk)

C. Năstăsescu & F. Van Oystaeyen, "Graded and Filtered Rings and Modules," Lecture Notes in Mathematics 758, Springer, Berlin, 1979. DOI 10.1007/BFb0067331. Queue rank 67 → Chapter 115, cluster AR's seventeenth paper. Filed EE 762–764 (2026-11-25).

## Identification
Closed on held records entire, no search spent on identity: Chapter 54's bibliography carries the work in full form as [NVO79]; its body spends it exactly once — "[NVO79, Chapter I, Proposition 5.10(1),(3)]" — for exactness of completion, inside the completion proof whose other warrant is [SW82, Theorem 2.1] (Paper 096), in the same sentence. No other held paper text carries it (the cluster's later papers spend the completion through Chapter 54's forms). The queue's rank-67 record carried the scars: its title field held the second author's surname at its head ("Oystaeyen, Graded and Filtered Rings and Modules") and its authors field truncated him to "F. Van" — both completed at the marking.

## Location
The body text is not publicly readable in a sanctioned form: the publisher's chapters sit behind its access wall; the 1979 edition is snippet-view only at Google Books; no author-posted copy exists; no arXiv form exists. Filed under the partial-text clause (the Papers 081/090/091/092/094/096 precedent) on the held record entire (3,058 B, sha256 d4867fa3…): the publisher's record and contents, Crossref's record, the first author's own publication list entry, a catalogue record, and the citing record. The records disagree on the book's extent (the author's list: x+148 pp.; the publisher: XII, 152; a catalogue: xii, 152 p.) and the publisher's own contents overlap at p. 127, where Chapter II ends and Chapter III begins; the publisher's bibliographic block drops the "Van" its own contents lines keep. Both ISBN check digits (softcover 978-3-540-09708-2) recompute to their printed values. Trail: p099/location-trail.md.

## The filing
- Concepts 1.2.1070–1.2.1073, all attributed: the filtered ring · completion with respect to a filtration and its exactness (Chapter I, Proposition 5.10 as spent) · the associated graded ring · the Noetherian graded ring and its local conditions. 0 revisions (1.2.1066/1.2.1000/1.2.935/1.2.507 read and held).
- Questions Q438–Q442: Proposition 5.10's exact form including its unspent part (2) · the book's unheld bibliography and Chapter I's sources · the extent disagreement and the p. 127 overlap · the graded half's silent use in the cluster · Chapter III's local conditions in exact form.
- One stated machine (the I-adic completion, as the citing record states it on this book's warrant) → 364 held (327 stated / 37 inferred).
- Cluster AR extended to seventeen papers. J weighed a 44th time, not joined. Infrastructure founding declined a 28th time.
- Author check #105: NO EVIDENCE for both authors, both new by full name — Constantin Năstăsescu (Bucharest) and Freddy Van Oystaeyen (Antwerp); the surnames stood 3 times each before filing, every standing a pointer at this work inside Paper 096's scrolls; the system terms 0 in the held record, 'sbor' 0 (no Osborne in it). Researchers: 495 named, 467 across 97 papers.

## Checks
House check 33/33 PASS (15 present + 9 count + 8 arith + 1 jsonl-rows) and 24/24 hand checks, both first run. Paragraph rule 31/31 markers exactly once in the built phext (run on the true first build; see Owned items).

## Phase A
Pre-registered split (p099/preregistration.txt, written EE 762, before Phase A): 13 additions; True +2 → 670 (454/216); Unknown +11 (attributed +9 → 1,589; open +1 → 87; synthesis +1 → 78; estimate 2) → 1,756; total 2,435. Extraction landed EXACT on every line — the sixth consecutive exact landing (P092–P097).

## Proof legs
- TLUF: check ACCURATE / assumptions: none; preserve ACCURATE (13 additions, 0 legal transitions, 2,422 unchanged).
- Phextura: base sync 0/0/0; absorption 13 inserts / 13 replaces / 0 removes; replay vs direct conversion 2,556 same / 0 diff; validate.py GREEN against this pass's conversion report (checksum 22cc4733… declared == recomputed; char accounting exact 267,024 = 267,024; NI-from-log == canonical 4/1073).
- Mastery 90 via push_tree.py only: commit 43f4de97ed2a9078de38445720653c2ffe9941c7, parent a1681ee2 (Paper 096's commit); remote blob f43b7830caf870f9123def90aed1fa815c808eb1 (876,819 B) == locally computed blob sha.
- Final phext: 2,435 scrolls, 5,784,725 B, sha256 0cde16061189ca4b0b347cc42cd1468c5c8352cb0a83c1e14cb4e4657a470c2b. Rank 67 marked filed (filed_ee 764), 624 queue lines preserved. tasks.phext CURRENT.

## Frontier
The book's own bibliography is not held, so no reference leg could run on it: refs returned 0 records; the frontier tool read 0/0/0 on zero records. The walk-side frontier is stated by hand at 115.3.1: rank 66 filed as this proof's sentence-mate, rank 68 (Casselman & Osborne 1978) next in the queue.

## Cost profile
- Fetches: the location trail's handful (publisher, Crossref, Google Books, the first author's list, a catalogue) — single-threaded, held and reused; no fetch was repeated.
- Held text: 3,058 B assembled record; citing record 99,893 B.
- Census: 7 lines / 192 B (sections empty on the assembled record — backlog #3 noise).
- Declarations vs hand work: 33 harness declarations; 24 hand checks hand-scripted; refs/frontier as named hand fallbacks entire (backlog #1 — no bibliography held at all).
- Phase A arithmetic source: moat-prep arith on before.phext at filing; pre-registered split EXACT.
- Step count: ~60 tool steps across the pass's two sessions (identification, location, drafting, and integration were complete at the coordinator's checkpoint and verified against the bytes on resume; this session ran the paragraph rule, extractor patch, extraction, regen, TLUF, phextura, mastery, queue marking, tasks note, and the warrant-edge recovery entire).

## Trigger statement
Concepts stand at 1,073 — the 1,080 line NOT crossed (seven short). Restructuring Pass #51 does not stand due. The next lines stand at Paper 130 / 1,080 canonical concepts.

## Owned items
1. **The spurious warrant edge.** The first phextura validation passed (exit 0) but its warrant-edge tally carried a kind no prior run had: `"the": 1`. Traced to my own synthesis scroll (115.2.1): my line break put "warrant:" at a line start, and the phextura layer reads line-start tokens as structure — the same class as leg 56's version-shaped tokens in evidence strings. The text was reworded at the source ("warrant by warrant —" with the break moved), the builder restored byte-exact from its git record (commit ffc55c5, sha 427f128d…), integration re-run entire, and every downstream leg re-run to identical verdicts with the edge gone. The intermediate paragraph-rule run against a post-regen build showed the concept heads twice each (scroll + §4 list) — a staging artifact of running that rule on the wrong build, cured by restoring the house order, not a defect in the build.
2. The extractor patch's first write had inconsistent backslash escapes and died on a SyntaxError before touching anything; rewritten with double-quoted strings. Its tighten anchor then missed once: the extractor's raw bytes carry a plain apostrophe where a summary rendering showed an escaped one — settled by counting both forms on the bytes (plain 1, escaped 0).
3. The phextura recovery's first attempt named the predecessor's replay output by the wrong paper number (p098 for p096) and the chain broke before any state moved; the correct file was located by listing, the shadow restored from it, and the replay re-run clean.

## What surprised me
The queue's order filed one proof's three legs at three consecutive ranks — 66, 67, 68 — and the middle leg is a 148-page treatise of which the entire cluster spends exactly one proposition, two parts of it. The book is the ground the ground stands on, and it is held by a single sentence. Also: both authors' surnames stood exactly three times each in the whole tracker before this filing, and every one of those standings was inside the single preceding filing's scrolls — the walk had never once looked at this book except through the paper that cites it alongside it.
