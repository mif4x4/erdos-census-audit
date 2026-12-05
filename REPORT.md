# Report — Erdos census audit, phase 1G

**Status:** ready for review. **Audit window:** compiled 2026-12-04.
**Pre-registration:** `prereg/PREREG_phase1g.md`, fixed before the first measurement.

## 1. Headline

| Quantity | Value |
|---|---:|
| Census records | 405 |
| Citing any literature | 232 |
| Resolvable denominator (`D1G.1`) | 212 |
| Resolved | **145 (68.4 %)** |
| `UNRESOLVED` | **39 (18.4 %)**; stop line 40 % not triggered |
| Resolved on the bibliographic subset | 145 / 184 = **78.8 %** |
| `NO_REFERENCE` (outside denominator) | 173 |

## 2. The finding that matters

The dominant defect in this catalog is not missing literature. It is **non-literature presented as
literature**.

| Quantity | Value | Unit |
|---|---:|---|
| `census_defect` records in the knowledge branch | **45** | knowledge-base records |
| of which newly added in phase 1G | 39 | knowledge-base records |
| `UNRESOLVED` segments in manual adjudication | **44** | hand-adjudicated segments |
| `NOT_A_WORK` attributions | **13** | hand-adjudicated segments |

These are **different units of different operations** and are never summed. 45 describes the
knowledge branch; 44 describes 71 hand-adjudicated segments.

### Mechanism

Names in the census's bibliographic column frequently coincide with entries in the site's
"Additional thanks to" block. That block lists **personal thanks**, not publications. When such a
name is treated as a citation, the automated resolver cannot resolve it — correctly. The defect
therefore surfaces as `UNRESOLVED`, and is coded `census_defect` rather than `NOT_A_WORK`, because
the catalog's *volume* is defective, not the literature record.

### Non-publication attributions

13 attributions resolve to no publication. They carry model identifiers in the `GPT-5.x` family
and online handles (`KoishiChan`, `DottedCalculator`, `Aristotle`). This is direct evidence that
machine-generated names entered a human-curated catalog's bibliographic apparatus.

## 3. Knowledge branch

`data/kb_branch/dump.jsonl` — 79 records; database equals dump.

| Type | Total | New in 1G | Content |
|---|---:|---:|---|
| `prior_art` | 25 | 11 | all carry a verified zbMATH or arXiv identifier |
| `census_defect` | 45 | 39 | personal remarks, non-publications |
| `audit_finding` | 9 | 0 | methodological observations |
| **Total** | **79** | **50** | |

## 4. The phase-1 NO-GO, retained

`CONFIRMED` fired 0 times on 33 tasks; concordance 10/16 = 62 % against a GO threshold of 80 %.
Two causes, reported separately: a threshold calibrated on another domain (best score 0.7852 vs
`T_para` 0.9798) and a base that in 4 of 6 ECHO tasks contained no positive at all. The ranking
worked where ground truth existed (first of 18 in 3 of 3 cases).

## 5. Limits

1. **Oracle coverage gap.** OpenAlex returned HTTP 429 (free daily budget on a shared address) for
   the whole pipeline window; work ran on zbMATH, the site bibliography, and targeted Crossref.
   This is `COVERAGE_GAP` — a limit of measurement, not a finding about the catalog.
2. **Frozen snapshot.** The census wiki is frozen at 30 June 2026.
3. **Manual adjudication is human-judgement work.** 71 segments were read individually; the coding
   rule is stated in `PROTOCOL.md` §3 so that a reader can re-apply it and disagree.
4. **No claim about mathematics.** Nothing here says whether any Erdos problem is solved.

## 6. Reproduction

Every number in this report is recomputable from `data/`:

```bash
python -X utf8 scripts/_e1g_autofinal.py
```

See `verification_steps.md` for the acceptance criterion attached to each number.

## 7. Deviation log

| Code | Content |
|---|---|
| `D1G.1` | Denominator 212 = 232 − 20 carried from phase 1B; 173 `NO_REFERENCE` excluded |
| `COVERAGE_GAP` / `D1G.6` | OpenAlex HTTP 429; zbMATH + site bibliography + Crossref used instead |
| Out-of-Scope | Absence of a source coded `OUT_OF_SCOPE`, never as semantic failure |
