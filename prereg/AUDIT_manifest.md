# Manifest — every file, where it came from, what changed

Package: `erdos-census-audit` (external distribution, English as the working language).

Provenance classes:

- **[A]** copied unchanged from a verified internal artefact.
- **[B]** copied and **edited** (changes listed).
- **[C]** newly written for this distribution.
- **[D]** generated from internal records with **field-level cleaning**.

| File | Class | Origin | Changes |
|---|---|---|---|
| `README.md` | [C] | — | new: audit framing, scope, executive table, rejected measurements |
| `REPORT.md` | [C] | internal Russian phase report | written in English; numbers unchanged |
| `PROTOCOL.md` | [C] | internal protocol notes | rewritten as a protocol document |
| `verification_steps.md` | [C] | — | new: acceptance criterion per number |
| `prereg/PREREG_phase1g.md` | [A] | internal pre-registration | none — byte-identical, no internal identifiers present |
| `reports/ru/REPORT_erdos_phase1g_ru.md` | [D] | internal Russian report | internal paths replaced by placeholders; content unchanged |
| `data/lit_resolution_1g.json` | [D] | internal resolution output | field names normalised; no host or path fields |
| `data/adjudication_1g.json` | [D] | internal adjudication output | field names normalised |
| `data/thanks_check_1g.json` | [D] | internal cross-check output | field names normalised |
| `data/kb_branch/dump.jsonl` | [D] | internal knowledge branch | identifiers kept (they are the finding); no host fields |
| `scripts/_e1g_*.py` | [D] | internal scripts | internal paths → placeholders; syntax re-verified |
| `CITATION.cff`, `NOTICE`, `LICENSE`, `.gitignore` | [C]/[A] | new / copied | — |
| `MANIFEST_SHA256.txt` | [C] | — | generated after all cleaning |

## Discrepancies recorded rather than smoothed

1. **45 vs 44.** 45 `census_defect` records in the knowledge branch; 44 `UNRESOLVED` segments in
   the manual adjudication of 71 disputed segments. Different units, different operations. Both are
   published; neither is presented as the other.
2. **Phase-1 NO-GO is retained** rather than dropped after phase 1G succeeded. The failure and its
   two causes are part of the evidentiary record.
3. **No sampling anywhere.** All 405 records were processed; the manual adjudication covers all 71
   disputed segments, not a subset.

## Not included, and why

- **The census corpus itself** — not redistributed; only aggregated audit output and resolvable
  bibliographic identifiers.
- **Internal project documents** — decision log, task lists; internal process, not the audit.
- **Raw page caches** — several hundred megabytes; the parsed and adjudicated records are shipped
  instead.
