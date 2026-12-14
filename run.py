"""Check AI or UGC ad copy against an explicit list of approved claim wording."""
import argparse
import json
from pathlib import Path

def normalize(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("claim and evidence text must be nonblank")
    return " ".join(value.casefold().split())


def run(data):
    approvals = {}
    for claim, evidence in data["approvals"].items():
        key = normalize(claim)
        normalize(evidence)
        if key in approvals and approvals[key] != evidence:
            raise ValueError("ambiguous approved wording")
        approvals[key] = evidence
    rows = []
    for claim in data["claims"]:
        evidence = approvals.get(normalize(claim))
        rows.append({"claim": claim, "evidence": evidence, "needs_review": evidence is None})
    return {"claims": rows, "review_count": sum(row["needs_review"] for row in rows)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="UTF-8 JSON input")
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        if not isinstance(payload, dict):
            raise ValueError("input must be a JSON object")
        result = run(payload)
        print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
    except (OSError, ValueError, KeyError, TypeError, ArithmeticError) as error:
        parser.exit(2, f"Invalid input: {error}\n")


if __name__ == "__main__":
    main()
