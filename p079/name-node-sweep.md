# Name-node identification sweep — MOAT reference-network walk (EE 679, 2026-11-25)

Bookkeeping and identification only: no paper filed, research.phext
untouched (sha256 9b3c9e2ecd86052e2661a6d6f9ef9855a364c426043a464f1fa04b74091af0f2
before and after). Queue: 624 lines before and after. Method precedent:
p079/identification.md (leg 40). Identification rested on held records
only — zero external fetches.

The consecutive name-node run is ranks 43–46 (all key `n:`, all
cited_by_chapters [56], all graph sources ["name-mention"], count 1,
all tier3 via "chapter-text" from Chapter 56). Rank 47 is the first
non-name-node and stops the sweep.

## Rank 43 — n:geiping — DUPLICATE (closed this sweep)

Trail per p079/identification.md: Chapter 56's held text (p038/paper.txt)
carries seven Geiping occurrences — six in-text "Geiping et al., 2025"
and one bibliography entry (bib_edges ch 56, bibkey "15"): Geiping,
McLeish, Jain, Kirchenbauer, Singh, Bartoldson, Kailkhura, Bhatele &
Goldstein, "Scaling up test-time compute with latent reasoning: A
recurrent depth approach", arXiv:2502.05171, 2025. That work is filed:
queue rank 13 = Paper 048, Chapter 66 (Huginn), version of record v1.
Marked in place: status "duplicate", duplicate_of_rank 13,
filed_as "Paper 048, Chapter 66", identified EE 679.

## Rank 44 — n:ouro — DUPLICATE of rank 19

Sources read: queue record (bare name only); graph.json node
(sources ["name-mention"], count 1); tier3 (ch 56, via chapter-text);
bib_edges ch 56; p038/paper.txt (102 "Ouro" occurrences); p055
distillation.

Evidence: "Ouro" is not an author surname at all — it is a model-family
name (Ouro-1.4B, Ouro-2.6B, Ouro-Thinking) used throughout Chapter 56's
prose. The chapter's bibliography carries exactly one work that the
name denotes: bibkey "43", Rui-Jie Zhu et al., "Scaling latent
reasoning via looped language models" (2025) — the paper that
introduces the Ouro models. No Ouro-authored or Ouro-titled entry
exists anywhere in the chapter's record. That work is filed: queue
rank 19, arXiv:2510.25741 (version of record v1) = Paper 055,
Chapter 73; its distillation heads the filing "Ouro / Scaling Latent
Reasoning via Looped Language Models" and its held text is ouro.txt.
Marked in place: status "duplicate", duplicate_of_rank 19,
filed_as "Paper 055, Chapter 73", identified EE 679.

## Rank 45 — n:prairie — RESOLVES UNFILED (left queued, not marked)

Sources read: queue record (bare name only); graph.json node
(sources ["name-mention"], count 1); tier3 (ch 56, via chapter-text);
bib_edges — NO Prairie/Parcae entry anywhere in the file (searched
entire); p038/paper.txt (7 "Prairie" occurrences: six in-text
"Prairie et al., 2026" and one bibliography entry); queue.jsonl
searched entire (no Parcae record besides this node); distillations
and research.phext (Parcae appears only as a mentioned model family
inside Chapter 56's own filing — 8 mentions, no scroll of its own).

Identification: the held text's bibliography entry [29] names the
work entire — Hayden Prairie, Zachary Novack, Taylor
Berg-Kirkpatrick, and Daniel Y. Fu, "Parcae: Scaling laws for stable
looped language models", arXiv preprint, 2026. (The held text prints
no arXiv ID — the entry's ID slot stands empty in the extraction —
so none is recorded here.) The work is NOT in the book: no queue
record, no chapter, no filing. Per the sweep's terms it is not marked
and not filed; its filing stands for its own briefed pass as the
walk's next-but-one candidate (rank 45, after rank 47 — see below —
or as the coordinator directs).

## Rank 46 — n:zhu — DUPLICATE of ranks 19 and 28

Sources read: queue record; graph.json node (["name-mention"],
count 1); tier3 (ch 56, chapter-text); bib_edges ch 56 (searched
entire); p038/paper.txt (13 "Zhu" occurrences); p055 and p064
distillations.

Evidence: Chapter 56 carries exactly two Zhu citations, and its
in-text mentions are exhausted by them — "Zhu et al., 2025a"
(repeatedly) and "Zhu et al., 2025b" (once):
- bibkey "43": Rui-Jie Zhu et al., "Scaling latent reasoning via
  looped language models", arXiv:2510.25741 — the 2025a work —
  filed via rank 19 as Paper 055, Chapter 73.
- bibkey "44": Ruike Zhu et al., "Beyond Parameters: Exploring
  Virtual Logic Depth for Scaling Laws", arXiv:2506.18233 — its own
  entry is labelled "2025b" — filed via rank 28 as Paper 064,
  Chapter 82.
The bare surname cannot be pinned to a single mention instance, but
every work it can denote in this chapter is already in the book, so
the node is an echo either way. Marked in place: status "duplicate",
duplicate_of_rank [19, 28], both filings named in filed_as and in the
record's note, identified EE 679.

## Sweep stop — the walk's next paper candidate

Rank 47 is the first non-name-node: key `arxiv:2605.02598`,
arXiv ID 2605.02598, year 2026, title and authors null,
cited_by_chapters [55], status queued. (Rank 50, `n:elo`, is another
name-node but stands beyond the stop point, in Chapter 55's band,
and was not swept.)

## Tally

- Ranks swept: 43, 44, 45, 46 (the whole consecutive run).
- Duplicates closed: 43, 44, 46 — three queue ranks that carried no
  paper, closed without inflating the paper count.
- Resolves unfiled: 45 (Parcae) — identification recorded, filing
  stands for its own pass.
- Unresolvable: none.
- Fetches: 0. research.phext untouched; queue 624 lines preserved.
