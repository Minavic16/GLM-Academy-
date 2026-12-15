#!/usr/bin/env python3
"""Print a Markdown summary of a validation report and the built manifests (for the CI job summary)."""
import json
import sys


def main(report_path, dist):
    with open(report_path, encoding="utf-8") as fh:
        r = json.load(fh)
    print("### Content check")
    print(f"{len(r)} lessons checked, {sum(1 for x in r if x['errors'])} failed.")
    for x in r:
        print(f"- `{x['path']}`: {x.get('status', '?')}, {len(x['reviews'])} items need a human reviewer")
    for ch in ("stable", "beta"):
        with open(f"{dist}/manifest-{ch}.json", encoding="utf-8") as fh:
            m = json.load(fh)
        print(f"- {ch} channel: {sum(p['lesson_count'] for p in m['packs'])} lessons in {len(m['packs'])} packs")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
