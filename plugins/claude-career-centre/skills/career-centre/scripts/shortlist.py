"""Deterministic, illustrative shortlist estimates. No outcome calibration."""
import json
import sys

MISSING_ESSENTIAL = 5

# One deduction per evidence class. Repetition and order do not change the result.
DEDUCTIONS = {
    "essential": {"direct": 0, "adjacent": 15},
    "important": {"direct": 0, "adjacent": 5, "gap": 15, "unknown": 5},
    "desirable": {"direct": 0, "adjacent": 5, "gap": 10, "unknown": 5},
}


def estimate(rows):
    """Use a classified requirement map. The caller validates evidence IDs."""
    worst = {}
    pending = failed = False
    for row in rows:
        level = row["importance"].strip().lower()
        status = row["assessment"].strip().lower()
        if level not in DEDUCTIONS or status not in ("direct", "adjacent", "gap", "unknown"):
            raise ValueError("Expected essential/important/desirable and direct/adjacent/gap/unknown.")
        if level == "essential":
            failed |= status == "gap"
            pending |= status == "unknown"
            if status in ("gap", "unknown"):
                continue
        worst[level] = max(worst.get(level, 0), DEDUCTIONS[level][status])
    if failed:
        return {"percent": MISSING_ESSENTIAL}
    supported = 70 - sum(worst.values())
    if pending:
        return {"percent": None, "if_met": supported, "if_missing": MISSING_ESSENTIAL}
    return {"percent": supported if "essential" in worst else None}


if __name__ == "__main__":
    try:
        print(json.dumps(estimate(json.load(sys.stdin))))
    except (ValueError, AttributeError, TypeError, KeyError):
        sys.exit("Supply a JSON array with importance (essential/important/desirable) and assessment (direct/adjacent/gap/unknown).")
