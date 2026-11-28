# Leg 49 — rank 55 duplicate resolution (EE 712, 2026-11-25)

Bookkeeping and identification only: no paper filed, research.phext
untouched (sha256
3f15e4f24cea4e2570825b0ad190c7e360d795a4f4766790758bdb5baef146c7
before and after). Queue: 624 lines before and after. Identification
rested on held records only — zero external fetches. Precedent: the
ranks 43/44/46 markings (p079/name-node-sweep.md); the identification
was first stated on the record at scroll 102.3.1 (Paper 084's
references scroll) and carried in p086/distillation.md and
restructure-45/distillation.md.

## The record under resolution

Queue rank 55, key `w:li|2021|proof of casselman s comparison
theorem represent` — a bibliography ("w:") record: title as
extracted "A proof of Casselman's comparison theorem , Represent",
authors "N. Li, G. Liu, J. Yu", year 2021, arxiv_id null,
cited_by_chapters [54], status queued.

## Sources read (all held)

- queue.jsonl — rank 55's record; rank 53's filed record (Paper
  084, Chapter 102, filed EE 707).
- Paper 036's held text, p036/paper036.txt line 1429 — Chapter 54's
  bibliography entry entire: "[LLY21] N. Li, G. Liu, and J. Yu, A
  proof of Casselman's comparison theorem, Represent. Theory 25
  (2021), 994–1020." The body spends it at line 161 ("Li–Liu–Yu
  [LLY21] gave a direct proof using distributions and the Bruhat
  and transverse-order filtrations").
- network/bib_edges.jsonl line 407 — the Ch 54 LLY21 edge, the
  extraction source of rank 55's record: authors "N. Li, G. Liu,
  J. Yu", title "A proof of Casselman's comparison theorem ,
  Represent", year 2021, arxiv null, raw "N. Li, G. Liu, and J.
  Yu, A proof of Casselman's comparison theorem , Represent.
  Theory 25 (2021), 994–1020.", chapter 54, bibkey "LLY21".
- p085/texts/ch102_31.txt — scroll 102.3.1 as filed: "The same
  work stands queued at rank 55 under its bibliography key
  (w:li|2021); that record is untouched by this pass and will
  resolve as this work's duplicate when reached." Provenance
  there: arXiv:2102.03204, v2 revised August 25, 2021 = version
  of record; journal form Represent. Theory 25 (2021), 994–1020,
  "the form Chapter 54's bibliography cites as [LLY21]".
- p085/distillation.md — leg 47's identification record: "bib_
  edges.jsonl's Ch 54 LLY21 edge matches rank 55's record field
  for field."
- Queue searched entire for competing denotations: the other
  Casselman-titled records are distinct works (rank 59 Casselman
  2000; rank 60 Hecht–Taylor 1998, "A remark on…"; rank 63
  Casselman 1989; rank 68 Casselman 1978; rank 70 a 2026
  Bernstein–Zelevinsky paper). No second Li–Liu–Yu record stands.

## Field-by-field verdicts

- **Key** — `w:li|2021|…` is the bibliography-key form of the
  [LLY21] entry (first-author surname Li, year 2021, title
  fragment). MATCH.
- **Title** — rank 55's "A proof of Casselman's comparison
  theorem , Represent" is the bib_edges title field verbatim:
  the work's title with the entry's journal fragment (",
  Represent") attached by extraction, as the edge's raw string
  shows entire. The title proper is identical to the filed
  work's. MATCH.
- **Authors** — "N. Li, G. Liu, J. Yu" = [LLY21]'s "N. Li, G.
  Liu, and J. Yu" (serial "and" aside); full names as filed at
  rank 53: Ning Li, Gang Liu, Jun Yu. MATCH.
- **Year** — 2021 = the journal year at [LLY21]; arXiv v1
  February 2021, v2 August 2021. MATCH.
- **arXiv ID** — rank 55 carries null, as does its source edge
  (Chapter 54's bibliography prints no arXiv ID). The filed
  work's arXiv:2102.03204 was established at location in leg 47,
  not from this record; the null contradicts nothing — the
  record simply never carried one. MATCH (absence explained by
  the source).
- **cited_by_chapters** — [54] = the chapter whose bibliography
  is the record's source. MATCH.

No field contradicts the identity. The identity holds on every
field the record carries.

## Marking (in place, EE 712)

status "duplicate", duplicate_of_rank 53, filed_as "Paper 084,
Chapter 102", identified_ee 712, identified_date 2026-11-25;
title, authors, arxiv_id, and version completed from the filing
(clean title without the journal fragment; full author names;
arXiv:2102.03204; v2), in the standing form of the ranks 43/44/46
markings; the note names the evidence and the as-extracted title
shape. Tasks note appended to 26.7.9/9.12.20/17.6.9 (62 notes);
tasks.phext rebuilt CURRENT. No TLUF, phextura, or mastery legs —
no tracker change.

## Tally

- Ranks resolved: 55 (one).
- Duplicates closed: 55 — a queue rank that carried no second
  paper, closed without inflating the paper count. Walk ranks
  resolved now 51/624 (45 filed + 4 duplicates [43, 44, 46, 55]
  + 1 non-work + 1 deferred).
- Fetches: 0. research.phext untouched; queue 624 lines
  preserved.
