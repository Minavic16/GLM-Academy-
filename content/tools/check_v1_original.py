#!/usr/bin/env python3
"""Run the ORIGINAL, unmodified v1 validator on every quira.lesson.v1 lesson.

This proves the new validator did not loosen anything for v1: each v1 lesson must pass both.
Usage: python3 -I content/tools/check_v1_original.py
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.dirname(HERE)


def main():
    bad = 0
    for dirpath, _dirs, files in sorted(os.walk(os.path.join(CONTENT, "lessons"))):
        if "lesson.json" not in files:
            continue
        path = os.path.join(dirpath, "lesson.json")
        with open(path, encoding="utf-8") as fh:
            if json.load(fh).get("contract") != "quira.lesson.v1":
                continue
        r = subprocess.run([sys.executable, "-I", os.path.join(HERE, "validate_lesson_v1_original.py"), path,
                            os.path.join(CONTENT, "contract", "quira.lesson.v1.schema.json")],
                           capture_output=True, text=True)
        print(os.path.relpath(path, CONTENT), "ok" if r.returncode == 0 else "FAILED")
        if r.returncode:
            print(r.stdout[-2000:])
            bad += 1
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
