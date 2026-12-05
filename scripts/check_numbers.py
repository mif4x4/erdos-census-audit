# -*- coding: utf-8 -*-
"""Public number checker for the Erdős census audit package.

Recomputes every figure quoted in README.md and REPORT.md from the files in data/,
with no access to the internal workspace. Exit code 0 = all checks pass.

Usage:
    python -X utf8 scripts/check_numbers.py
    python -X utf8 scripts/check_numbers.py --root path/to/dir-with-data
"""
import hashlib
import io
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
CHECKS = []


def chk(name, got, exp, tol=None):
    if tol is not None and isinstance(got, (int, float)) and isinstance(exp, (int, float)):
        ok = abs(got - exp) <= tol
    else:
        ok = got == exp
    CHECKS.append(ok)
    print("  %s | %-52s got=%-18s exp=%s" % ("OK  " if ok else "FAIL", name, got, exp))
    return ok


def resolve_root():
    import sys
    for i, a in enumerate(sys.argv):
        if a == "--root" and i + 1 < len(sys.argv):
            return sys.argv[i + 1]
        if a.startswith("--root="):
            return a.split("=", 1)[1]
    if os.path.isdir("data"):
        return "data"
    if os.path.isdir(os.path.join(os.path.dirname(__file__), "..", "data")):
        return os.path.join(os.path.dirname(__file__), "..", "data")
    return "data"


ROOT = resolve_root()


def J(name):
    return json.load(io.open(os.path.join(ROOT, name), encoding="utf-8"))


def main():
    print("== data root: %s ==" % os.path.abspath(ROOT))

    # ---------- denominators and resolution ----------
    print("== table rows 1-8: denominators and resolution ==")
    L = J("lit_resolution_1g.json")
    s = L["summary"]
    chk("row 1: census records", s["n_total_records"], 405)
    chk("row 2: records citing any literature", s["n_total_records"] - s["n_no_reference"], 232)
    chk("row 3: resolvable denominator", s["n_denom_212_with_ref"], 212)
    chk("row 4: NO_REFERENCE", s["n_no_reference"], 173)
    chk("row 5: RESOLVED", s["n_resolved"], 145)
    chk("row 6: UNRESOLVED", s["n_unresolved"], 39)
    chk("row 7: NOT_A_WORK (task level)", s["n_not_a_work"], 28)
    chk("row 8: R/(R+U) resolution on subset",
        round(s["n_resolved"] / (s["n_resolved"] + s["n_unresolved"]), 3), 0.788, tol=0.001)

    # ---------- the arithmetic identity the README promises ----------
    print("== task-level identity: 145 + 39 + 28 = 212 ==")
    chk("145 + 39 + 28", s["n_resolved"] + s["n_unresolved"] + s["n_not_a_work"],
        s["n_denom_212_with_ref"])
    chk("R + U + N + NO_REF + EXCL = 405",
        s["n_resolved"] + s["n_unresolved"] + s["n_not_a_work"]
        + s["n_no_reference"] + s["n_excluded_1b"], s["n_total_records"])
    chk("R/212 = 68.4 %", round(s["n_resolved"] / s["n_denom_212_with_ref"], 3), 0.684, tol=0.001)
    chk("U/212 = 18.4 % (stop line <= 40 %)",
        round(s["n_unresolved"] / s["n_denom_212_with_ref"], 3), 0.184, tol=0.001)
    chk("U/212 below stop line", s["n_unresolved"] / s["n_denom_212_with_ref"] <= 0.40, True)

    # ---------- segment-level adjudication ----------
    print("== table row 10 and Finding 1: adjudication (71 segments) ==")
    A = J("adjudication_1g.json")
    from collections import Counter
    c = Counter(x.get("status") for x in A)
    chk("segments total", len(A), 71)
    chk("segments RESOLVED", c.get("RESOLVED"), 14)
    chk("segments UNRESOLVED", c.get("UNRESOLVED"), 44)
    chk("segments NOT_A_WORK", c.get("NOT_A_WORK"), 13)
    chk("14 + 44 + 13 = 71",
        c.get("RESOLVED", 0) + c.get("UNRESOLVED", 0) + c.get("NOT_A_WORK", 0), len(A))

    # ---------- knowledge branch ----------
    print("== table row 9 and Finding 3: knowledge branch ==")
    kb = Counter()
    for line in io.open(os.path.join(ROOT, "kb_branch", "dump.jsonl"), encoding="utf-8"):
        if line.strip():
            kb[json.loads(line).get("kind")] += 1
    chk("kb records total", sum(kb.values()), 79)
    chk("kb prior_art", kb.get("prior_art"), 25)
    chk("kb census_defect", kb.get("census_defect"), 45)
    chk("kb audit_finding", kb.get("audit_finding"), 9)

    # ---------- phase-1 NO-GO figures ----------
    print("== Rejected Metrics: phase-1 NO-GO ==")
    P = J("phase1_nogo_1g.json")
    chk("verdict", P["verdict"], "NO-GO")
    chk("CONFIRMED fired", P["instrument"]["confirmed_known_fired"], 0)
    chk("best score 0.7852", P["instrument"]["best_score"], 0.7852, tol=1e-9)
    chk("T_para 0.9798", P["thresholds"]["T_para"], 0.9798, tol=1e-9)
    chk("deficit 0.1946", P["instrument"]["deficit_to_threshold"], 0.1946, tol=1e-9)
    chk("concordance 10 / 16", (P["concordance"]["defined_classes_good"],
                                P["concordance"]["defined_classes_total"]), (10, 16))
    chk("concordance 62 %", round(P["concordance"]["pct"]), 62)
    chk("ECHO tasks", P["base"]["echo_tasks"], 6)
    chk("ECHO tasks without positive in base",
        P["base"]["echo_without_positive_in_base"], 4)
    chk("recall@1 3 of 3", (P["ranking"]["recall_at_1_hit"],
                            P["ranking"]["recall_at_1_n"]), (3, 3))
    chk("candidate pool 18", P["ranking"]["candidate_pool_size"], 18)
    chk("3/3 beats randomness (1/18)^3", 1 / 18 ** 3, 0.0001715, tol=1e-6)
    chk("deficit = T_para - best",
        round(P["thresholds"]["T_para"] - P["instrument"]["best_score"], 4),
        P["instrument"]["deficit_to_threshold"], tol=1e-3)

    # ---------- integrity ----------
    print("== MANIFEST integrity ==")
    mp = os.path.join(os.path.dirname(os.path.abspath(ROOT)), "MANIFEST_SHA256.txt")
    if not os.path.isfile(mp):
        mp = "MANIFEST_SHA256.txt"
    if os.path.isfile(mp):
        base = os.path.dirname(os.path.abspath(mp))
        bad = []
        n = 0
        for line in io.open(mp, encoding="utf-8"):
            if not line.strip():
                continue
            h, rel = line.rstrip("\n").split("  ", 1)
            p = os.path.join(base, *rel.split("/"))
            n += 1
            if not os.path.isfile(p):
                bad.append("MISSING " + rel)
            elif hashlib.sha256(open(p, "rb").read()).hexdigest() != h:
                bad.append("MISMATCH " + rel)
        chk("manifest: %d files, all hashes match" % n, bad[:3], [])

    total = len(CHECKS)
    failed = CHECKS.count(False)
    print("\n== RESULT: %d/%d PASS, %d FAIL ==" % (total - failed, total, failed))
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())