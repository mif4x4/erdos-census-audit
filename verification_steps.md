# Verification steps — how to reproduce every number

Conventions: thresholds were pre-registered; `UNRESOLVED ≤ 40 %` was fixed before the run. Python
3.10+ with the standard library is sufficient.

## 1. Denominator — 405 / 232 / 212 / 173

**Numbers:** 405 records, 232 citing, 212 resolvable, 173 `NO_REFERENCE`.

**Reproduce:**

```python
import json
d = json.load(open('data/lit_resolution_1g.json'))
print(d['denominator']['records'])       # 405
print(d['denominator']['citing'])        # 232
print(d['denominator']['resolvable'])    # 212
print(d['denominator']['no_reference'])  # 173
```

**Acceptance:** `resolvable == citing - 20` and `resolvable + no_reference == records`.

## 2. Resolution — 145 / 212 = 68.4 %

**Acceptance:** `resolved / resolvable` between 0.68 and 0.69, and `unresolved / resolvable`
below 0.40 (the stop line).

## 3. Bibliographic subset — 145 / (145+39) = 78.8 %

**Acceptance:** `resolved / (resolved + unresolved)` = 0.788 ± 0.002.

## 4. Knowledge branch — 79 records

```python
import json, collections
k = collections.Counter()
for line in open('data/kb_branch/dump.jsonl', encoding='utf-8'):
    if line.strip():
        k[json.loads(line)['kind']] += 1
print(k)   # {'prior_art': 25, 'census_defect': 45, 'audit_finding': 9}
```

**Acceptance:** total 79; `census_defect` 45; no record without a `kind`.

## 5. Adjudication — 14 / 44 / 13

```python
import json, collections
a = json.load(open('data/adjudication_1g.json'))
print(collections.Counter(x['status'] for x in a))
```

**Acceptance:** `RESOLVED` 14, `UNRESOLVED` 44, `NOT_A_WORK` 13; total 71.

## 6. Integrity

```bash
sha256sum -c MANIFEST_SHA256.txt
```

**Acceptance:** every line OK. Pre-registrations that required cleaning carry both hashes in
`prereg/REDACTION_NOTE.md`; a cleaned file never appears under its pre-cleaning hash.
