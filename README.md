# Ad Claim Audit

Check AI or UGC ad copy against an explicit list of approved claim wording.

## Run locally

Requires Python 3.10 or newer. No external packages or accounts are required.

```sh
python3 scripts/run.py example.json
python3 check.py
```

The command prints JSON to standard output. Use `example.json` as an input template and compare
its results with `expected.json`. Invalid input exits with code 2.

## Input and interpretation

Provide all ad claim strings in spoken and on-screen copy. Approvals map exact wording (case and whitespace are normalized) to a nonempty evidence reference. The program does not extract implicit claims or determine legality. Review claims and supporting evidence manually before production.

## Use in Claude

Upload the matching ZIP as a custom skill, then enable it. Use the prompt in SKILL.md.

## Example result

Run `python3 scripts/run.py example.json` from the repository root. The included sample produces this output.

```json
{
  "claims": [
    {
      "claim": "Fragrance   free",
      "evidence": "Approved product label v2",
      "needs_review": false
    },
    {
      "claim": "Works overnight",
      "evidence": null,
      "needs_review": true
    }
  ],
  "review_count": 1
}
```

[Report a problem or propose a change](CONTRIBUTING.md)
