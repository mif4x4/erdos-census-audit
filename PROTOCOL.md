# Verification protocol — Erdos census audit

This document defines what was measured, on what denominators, and which controls guard the
measurements. Internal infrastructure identifiers are deliberately not part of the protocol.

## 0. Object

The Erdos Problems census: a curated catalog of open problems with, per record, a status line and
a bibliographic column naming works the problem is attributed to.

A **record** is one census entry. A **citation** is the works named in one record's bibliographic
column. A **resolution** is the outcome of searching for a citation in external bibliographic
sources and either finding a matching publication with a verifiable external identifier or not.

## 1. Denominator

| Stage | Count | Note |
|---|---:|---|
| Census records audited | 405 | full census, no sampling |
| Records citing any literature | 232 | the rest are `NO_REFERENCE` |
| Carried as resolved in phase 1B | 20 | subtracted to avoid double counting (`D1G.1`) |
| **Resolvable denominator** | **212** | |
| `NO_REFERENCE` (outside denominator) | 173 | 405 − 232 |

Denominator construction is fixed before search. A record is never moved between strata after a
result is known.

## 2. Resolution procedure

For each of the 212 records:

1. Extract the citation strings from the record's bibliographic column.
2. Query external sources: zbMATH, the site's own bibliography, and targeted Crossref lookups.
3. Accept only a match carrying a verifiable external identifier (zbMATH ID or arXiv ID).
4. Otherwise code `UNRESOLVED`.
5. If the citation string is not a publication at all (a personal name in a thanks block, a forum
   handle, a model name), code `NOT_A_WORK` — kept separate from `UNRESOLVED` on purpose.

Stop line, fixed before the run: `UNRESOLVED ≤ 40 %` of 212. Outcome: **39 / 212 = 18.4 %**, not
triggered.

## 3. Manual adjudication of disputed segments

71 segments were disputed by the automated pass and were adjudicated by hand:

| Status | Count | Rule |
|---|---:|---|
| `RESOLVED` | 14 | a real work with a verifiable external ID |
| `UNRESOLVED` | 44 | a personal remark, or a work that cannot be confirmed |
| `NOT_A_WORK` | 13 | an AI attribution or an online handle |

Rule that governs the largest single class: **a name in the census's literature column that also
appears in the site's "Additional thanks to" block is a personal acknowledgement, not a
publication.** Such entries are coded `census_defect` — a defect of the catalog's *volume*, not a
false claim about the literature.

## 4. Before phase 1G: the echo test that returned NO-GO

The instrument from phase 1 produced `CONFIRMED` zero times on 33 tasks, with concordance
10/16 = 62 % on classes with a defined expectation, against a pre-registered GO threshold of 80 %.
Two distinguishable causes:

| Cause | Evidence | Attributed to |
|---|---|---|
| Threshold mismatch with the task | best score **0.7852** vs `T_para = 0.9798`; deficit 0.1946 | the instrument |
| The base held no ground truth | **4 of 6** ECHO tasks had no positive in the base | the base |

The ranking step itself works: where ground truth existed, it ranked first of 18 in **3 of 3**
cases (random probability 1.7·10⁻⁴). This is why phase 1G does not use thresholded verdicts and
reports resolution and adjudication instead.

## 5. Rejected measurements

| Measurement | Status | Reason |
|---|---|---|
| Thresholded `CONFIRMED` verdicts | **rejected** | class unreachable in this domain; see §4 |
| Declarative prose as provenance evidence | **rejected** | a catalog assertion is not a provenance record |
| Title-based OpenAlex matching | **rejected as an oracle** | coverage gap and severe under-recall on this corpus |

Rejecting a measurement is a result: it states where the instrument has no purchase.

## 6. Source limitation

The census wiki is frozen as of **30 June 2026**. This audit measures that snapshot. Any statement
about "current" census content would be unsupported by this data.

## 7. What this protocol does not claim

- It does not claim any Erdos problem is solved or unsolved.
- It does not claim the catalog is wrong about mathematics; it measures its bibliographic and
  provenance integrity.
- It does not name or judge any individual contributor.
