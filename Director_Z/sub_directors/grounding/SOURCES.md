# Sources read (11 December 2026)

Retrieved with `curl -sSL https://arxiv.org/pdf/<id>` (no version suffix), text by `pdftotext` (poppler). The PDFs are not committed; their digests are:

| arXiv id | Version served | Pages | sha256 of PDF |
|---|---|---|---|
| 2101.10873 (Renou, Trillo, Weilenmann, Le, Tavakoli, Gisin, Acín, Navascués) | v2, 27 Dec 2021 | 21 | `012741886cd88ff88bcb61bcb997a1d6f08f4a696073a2b0b8d4cb165bdf9d41` |
| 2603.19208 (Hoffreumon, Woods), "Quantum theory based on real numbers cannot be experimentally falsified" | v1, 19 Mar 2026 | 60 | `f809f09f27956c0bef40e7d57303f3d7f225ef5fe383a8116febc64a69089459` |
| 2610.03644 (Hoffreumon, Woods), "Clarifications on the Experimental Status of Real Quantum Theory" | v1, 2 Oct 2026 | 24 | `e3f291f4d6448e906805c3e32e68ccb010a750561a042c3b5c1d49e34e7b16ca` |

Page numbers below are PDF page indices (found by `pdftotext -f p -l p` and a phrase search).

## Published versions, errata, corrections, retractions: where I looked

| Paper | arXiv API (`export.arxiv.org/api/query?id_list=`) | Crossref | Publisher page | Result |
|---|---|---|---|---|
| 2101.10873 | latest version v2 (27 Dec 2021); journal_ref "Nature 600, 625-629 (2021)", DOI 10.1038/s41586-021-04160-4; v2 comment: "Some typos corrected in the analytic proof, ..." | `api.crossref.org/works/10.1038/s41586-021-04160-4`: no `update-to`, no `updated-by`, empty `relation`; `works?filter=updates:<DOI>`: 0 results | nature.com article page answered HTTP 303 (redirect); not followed. **NOT_INSPECTED** | Published in Nature. No correction, erratum or retraction found in arXiv metadata or Crossref. The Nature page itself (Matters Arising, author corrections) was not inspected. v1 → v2 corrected typos in the analytic proof; v2 was read. |
| 2603.19208 | v1 only; no journal_ref, no DOI; comment "60 pages (7 main, 10 technical material, 43 appendices)" | bibliographic title query, top 5: no match | none | Preprint. No published version, erratum or retraction found. |
| 2610.03644 | v1 only; no journal_ref, no DOI; comment "10 pages plus appendices" | bibliographic title query, top 5: no match | none | Preprint. No published version, erratum or retraction found. |

Not searched: Retraction Watch database directly, Google Scholar, journal websites other than nature.com. Absence in Crossref is not proof of absence.
