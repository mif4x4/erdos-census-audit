# Measuring the Gap in Declarative Math Catalogs

**Independent Literature & Provenance Audit of the Erdős Problems Census**

[![License: Apache 2.0](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](LICENSE)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24860711.svg)](https://doi.org/10.5281/zenodo.24860711)
[![Codity](https://img.shields.io/badge/framework-Codity%20v1.0.0-informational)](https://doi.org/10.5281/zenodo.23681953)

**Pre-registered audit of 405 Erdős Problems census records** under the Codity framework:
bibliographic resolution, personal remarks vs. publications, non-publication (AI) attributions,
and explicit Out-of-Scope boundaries.

**TL;DR.** Of 405 census records, 232 cite some literature and 212 enter the resolvable
denominator. We resolved **145 / 212 = 68.4 %** against external bibliographic sources, while
**39 / 212 = 18.4 %** required honest `UNRESOLVED` coding, well inside the pre-registered 40 %
stop line. The principal finding is not a resolution rate: it is that **45 entries in the
knowledge branch are `census_defect`** — predominantly personal acknowledgements from the site's
"Additional thanks to" block leaking into the bibliographic column — and that **13 attributions
are not publications at all** (AI-attributed model names and online handles).

## Scope & Non-Goals

| | |
|---|---|
| **Framework** | Codity v1.0.0 — DOI [10.5281/zenodo.23681953](https://doi.org/10.5281/zenodo.23681953). The general claim: agreement across independent measurement layers tracks semantic density. |
| **This package** | One measuring stand: the Erdős Problems census. Every number below belongs to this stand and does **not** describe the framework. |
| **Not a verdict on mathematics** | The audit measures *bibliographic and provenance integrity of a catalog*. It says nothing about whether any Erdős problem is solved. |
| **Not an oracle** | It does not certify truth, priority, or novelty. It reports what a pre-registered procedure resolved, and what it could not. |

### Two layers, two names

Codity distinguishes two projections, and this audit keeps them apart throughout:

- **`P_D` — declarative projection.** What a catalog *asserts*: titles, attributions, prose
  claims. Zero evidentiary weight on its own. A catalog entry saying "attributed to X" is `P_D`.
- **`P_M` — material projection.** What can be *verified externally*: a resolvable identifier,
  a record in a bibliographic database, a proof that compiles. Only `P_M` carries weight.

The audit's core operation is measuring how much of a catalog's `P_D` survives promotion to `P_M`.

## Executive Summary

| # | Quantity | Value | Source |
|---|---|---:|---|
| 1 | Census records audited | **405** | `data/lit_resolution_1g.json` |
| 2 | Records citing any literature | **232** | `data/lit_resolution_1g.json` |
| 3 | Resolvable denominator (after −20 carried from phase 1B) | **212** | `data/lit_resolution_1g.json` |
| 4 | `NO_REFERENCE` (outside denominator) | **173** | `data/lit_resolution_1g.json` |
| 5 | **`RESOLVED`** | **145 / 212 = 68.4 %** | `data/lit_resolution_1g.json` |
| 6 | **`UNRESOLVED`** (stop line: ≤ 40 %) | **39 / 212 = 18.4 %** | `data/lit_resolution_1g.json` |
| 7 | **`NOT_A_WORK`, task level** (outside the bibliographic subset) | **28 / 212 = 13.2 %** | `data/lit_resolution_1g.json` |
| 8 | Resolution on the bibliographic subset | **145 / (145+39) = 78.8 %** | `data/lit_resolution_1g.json` |
| 9 | **`census_defect` entries in the knowledge branch** | **45** (39 newly added in phase 1G) | `data/kb_branch/dump.jsonl` |
| 10 | **Non-publication segments in manual adjudication** (of 71 disputed segments) | **13** | `data/adjudication_1g.json` |

> **Two denominators, both closed to the unit — do not mix them.**
> At **task level**: `145 RESOLVED + 39 UNRESOLVED + 28 NOT_A_WORK = 212`.
> At **segment level**, the manual adjudication of 71 disputed segments closes as
> `14 RESOLVED + 44 UNRESOLVED + 13 NOT_A_WORK = 71`.
> Row 10 counts *segments*; row 7 counts *tasks*. They are different units on different
> populations and are never summed.

## Methodology & Pre-Registration

Everything was fixed before measurement. The pre-registration ships byte-identical — verified by
hash, not asserted: the published `prereg/PREREG_phase1g.md` has the same SHA-256 as the internal
original (14,227 bytes), because the file contained no internal hosts, paths, credentials or
sector vocabulary.

- [`prereg/PREREG_phase1g.md`](prereg/PREREG_phase1g.md) — denominators, sampling, stop lines.
- Stop line: `UNRESOLVED ≤ 40 %` of the resolvable denominator. **Not triggered** (18.4 %).
- The phase inherits the denominator construction from phase 1B: 232 citing records minus 20
  already resolved there.

Deviation codes used in this stand (inherited from the internal protocol):

| Code | Meaning |
|---|---|
| `D1G.1` | Denominator 212 = 232 − 20 carried from phase 1B; 173 `NO_REFERENCE` excluded |
| `COVERAGE_GAP` / `D1G.6` | OpenAlex returned HTTP 429 (free daily budget on a shared IP); the pipeline ran on zbMATH + site bibliography + targeted Crossref |
| Out-of-Scope | Absence of a source is coded `OUT_OF_SCOPE`, never as "semantic failure" |

**Source limitation, stated plainly.** The census wiki itself is **frozen as of 30 June 2026**
("The wiki is no longer updated. The latest data is as of Jun 30, 2026"). This audit measures a
snapshot, not a live system.

## Key Findings

### 1. Personal remarks leaked into the bibliographic column

The largest defect class in the catalog is not missing literature — it is *non-literature
presented as literature*.

**Mechanism.** Names in the census's bibliographic column frequently coincide with entries in the
site's "Additional thanks to" block. That block records **personal thanks, not publications**. When
such a name is treated as a citation, an automated resolver cannot resolve it — correctly. The
defect therefore surfaces as `UNRESOLVED` and is coded `census_defect` rather than `NOT_A_WORK`,
because the catalog's *volume* is defective, not the literature record.

| Status in manual adjudication (71 disputed segments) | Count |
|---|---:|
| `RESOLVED` — a real work with a verifiable external ID | **14** |
| `UNRESOLVED` — a personal remark, or a work that cannot be confirmed | **44** |
| `NOT_A_WORK` — an AI attribution or online handle | **13** |

> **Two numbers that are often confused, kept separate here.** 45 entries in the knowledge branch
> are `census_defect` (39 of them added in phase 1G); 44 segments are `UNRESOLVED` in the manual
> adjudication of 71 disputed segments. These are different operations on different units: 45
> knowledge-base records vs. 44 hand-adjudicated segments. They are not the same count and are
> never summed.

### 2. Non-publication attributions

13 adjudicated segments resolve to no publication whatsoever. They carry model identifiers in the
`GPT-5.x` family and online handles (`KoishiChan`, `DottedCalculator`, `Aristotle`) — direct
evidence that machine-generated names entered a human-curated catalog's bibliographic apparatus.

### 3. Knowledge branch

`data/kb_branch/dump.jsonl` — 79 records, database equals dump (verified):

| Record type | Total | New in phase 1G |
|---|---:|---:|
| `prior_art` | 25 | 11 |
| `census_defect` | 45 | 39 |
| `audit_finding` | 9 | 0 |
| **Total** | **79** | **50** |

Every `prior_art` record carries a verified external identifier (zbMATH or arXiv). Note that
`census_defect` at 45 includes 6 records carried over from earlier phases and is not exclusively
personal-acknowledgement cases; the "Additional thanks to" coincidence explains the majority.

## Rejected Metrics / Honest Failures & Out-of-Scope Boundaries

This section exists because the negative results are part of the audit.

### The phase-1 NO-GO, kept as a NO-GO

The echo-test phase returned **NO-GO**: `CONFIRMED` fired **0 times on 33 tasks**, and concordance
on classes with a defined expectation was **10 / 16 = 62 %** against a pre-registered GO threshold
of 80 %. The NO-GO has two distinguishable causes, reported separately rather than merged:

| Cause | Measurement | Whose failure |
|---|---|---|
| Threshold not comparable to the task | best score across the run **0.7852** at `T_para = 0.9798` (the frozen cosine threshold of the F3 paraphrase detector); deficit 0.1946 | the instrument |
| The base contained no ground truth | **4 of 6** ECHO tasks had no positive in the base at all | the base |

The ranking itself did work: where the ground truth existed, search placed it **first of 18 in
**3 of 3 cases** (probability under randomness 1.7·10⁻⁴). The discriminating step works; the
absolute threshold was calibrated on a different domain.

Source for every figure in this subsection: [`data/phase1_nogo_1g.json`](data/phase1_nogo_1g.json).

### Declarative prose is not a measurement

Phase 1G treats unbacked declarative claims of the catalog strictly as declarative prose — the
`P_D` projection, with **zero evidentiary weight** — and refuses to promote them to verified
provenance evidence (`P_M`). An assertion in a catalog is not a provenance record; only a
resolvable external identifier is.

### Oracle blindness, coded as Out-of-Scope

OpenAlex coverage for this corpus is unusable (HTTP 429 exhausted the free daily budget), and
where it does answer, title-based matching under-recalls severely — a property of the oracle, not
of the census. This is `COVERAGE_GAP`, **not** evidence about the catalog.

## Reproducibility & Repository Layout

```
README.md                    this file
REPORT.md                    full technical report of the phase
PROTOCOL.md                  measurement definitions and denominators
verification_steps.md        acceptance criterion for every number
prereg/PREREG_phase1g.md     pre-registration (byte-identical, hash-verified)
reports/ru/                  original Russian phase report (protocol primary source)
data/                        aggregated JSON / JSONL artefacts behind every number
scripts/                     deterministic parsing, resolution, adjudication, verification
CITATION.cff                 citation metadata
LICENSE                      Apache License 2.0
NOTICE                       attribution
MANIFEST_SHA256.txt          SHA-256 of every file in this repository
.notes/                      manifest and disclosure audit of this package
```

**Every phase-1G number in this README** is recomputable from `data/` with the scripts in
`scripts/`. The phase-1 NO-GO figures (0.7852, 0.1946, 10/16, 4/6, 3/3) come from the earlier pilot
protocol and are shipped separately as `data/phase1_nogo_1g.json`; they are reported for
completeness and are not re-derived by the phase-1G scripts.

```bash
python -X utf8 scripts/check_numbers.py      # re-checks every number in this README
python -X utf8 scripts/_e1g_parse.py         # census parsing
python -X utf8 scripts/_e1g_verify.py        # external-source verification
python -X utf8 scripts/_e1g_adjudicate.py    # adjudication of disputed segments
python -X utf8 scripts/_e1g_branch.py        # knowledge-branch assembly
```

**Paths.** The analysis scripts accept an optional `--root` argument pointing at a directory that
contains `data/`. Run them from the repository root and they read `./data/`; the original internal
pipeline ran against `<workdir>/erdos/[redacted]`, and that path survives only as the default fallback for
historical reproducibility, not as a requirement.

**Integrity.** `MANIFEST_SHA256.txt` lists every file with its SHA-256 as committed (LF line
endings, `.gitattributes` set to `* -text`), so hashes survive a clone on any platform. Verify with
`sha256sum -c MANIFEST_SHA256.txt`.

## Citation

**DOI: [10.5281/zenodo.24860711](https://doi.org/10.5281/zenodo.24860711)** (concept DOI, always resolves to the latest version).
Versions v1.0.0-v1.0.2 are archived; the latest (v1.0.2) is [10.5281/zenodo.24866265](https://doi.org/10.5281/zenodo.24866265).

## Related Audits & Citation

- **Framework.** Codity v1.0.0 — DOI [10.5281/zenodo.23681953](https://doi.org/10.5281/zenodo.23681953).
- **Companion audit.** [`mif4x4/math-openai-audit`](https://github.com/mif4x4/math-openai-audit) —
  formal vs semantic validity in 751 machine-generated manuscripts.
- **Companion audit (this series).** [`mif4x4/lefttosolve-audit`](https://github.com/mif4x4/lefttosolve-audit) —
  multi-layer audit of the lefttosolve / open-math-agents platform.

```bibtex
@misc{erdos_census_audit_2026,
  title  = {Measuring the Gap in Declarative Math Catalogs: Independent Literature and Provenance Audit of the Erdős Problems Census},
  author = {Dyachkov, Mikhail},
  year   = {2026},
  note   = {Audit conducted under the Codity framework, DOI 10.5281/zenodo.23681953},
  url    = {https://github.com/mif4x4/erdos-census-audit}
}
```

See [CITATION.cff](CITATION.cff).

## License

Apache License 2.0. See [NOTICE](NOTICE). The census corpus itself is **not** redistributed;
`data/` contains aggregated audit output and resolvable identifiers only.