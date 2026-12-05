# Disclosure audit (leak check)

This file records a mechanical search of the package for internal identifiers and infrastructure
details, and an item-by-item disposition of every hit.

**Note on this document.** The exact search patterns are held with the internal audit trail and are
deliberately **not** reproduced here — a leak-check file that lists the identifiers it checks for
would itself disclose them. Patterns are described by category; every hit is quoted and disposed of
individually, so a reader can verify the *dispositions* without the pattern list.

**Categories searched:**

| Category | Covers |
|---|---|
| network addresses | private-range IP literals, host:port pairs |
| filesystem paths | internal home directories, local drive letters, mount points |
| credentials | API keys and their prefixes, SSH credential files, passwords, bearer tokens |
| internal component names | internal knowledge-base names, service names |
| personal contact | private e-mail addresses other than the author's published address |
| industrial terms | sector-specific vocabulary from unrelated commercial work |

**Result.** All shipped files scanned; **0 genuine leaks** after cleaning.

**Self-reference.** A scan that includes this file reports more hits than the count above, because
this file describes the categories in order to dispose of them. Those hits are the disposition
tables themselves.

## 1. Real findings, fixed before delivery

| File | What it was | Action |
|---|---|---|
| `reports/ru/*.md` | Russian phase reports contained internal host addresses and home paths | replaced with `<INTERNAL_HOST>`, `<HOME_DIR>`, `<LOCAL_DRIVE>`; text otherwise unchanged |
| `scripts/_e1g_*.py` | interpreter paths pointed at an internal home directory | replaced with a generic reference; `py_compile` re-verified on every file |
| `notes/manifest.md` (this package) | the first draft named the tokens it had removed | rewritten to describe categories only |

## 2. Categories with zero hits

Confirmed absent from every shipped file: network addresses, credential material, internal
knowledge-base names, industrial vocabulary, private e-mail addresses beyond the author's,
local drive letters.

## 3. What is disclosed on purpose

| Disclosed | Why it is safe | Why it is included |
|---|---|---|
| zbMATH and arXiv identifiers | public bibliographic identifiers | they are the resolution evidence |
| The coding rule for `census_defect` | a method, not a device | the finding cannot be checked without it |
| Aggregate counts and percentages | the audit's subject matter | this is what is being published |
| The name of the knowledge-branch record types | internal schema of the audit itself | needed to interpret `dump.jsonl` |

The line: **the method and its results are public; the infrastructure that produced them is not.**
