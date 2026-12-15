#!/usr/bin/env python3
"""Validate every lesson under content/lessons. Used by CI and before every commit.

Usage: python3 -I content/tools/validate_all.py [--report report.json]

Per lesson it runs validate_lesson.py with the schema named by the lesson's `contract`, and adds
repository rules:
  * the file lives at content/lessons/<subject>/<kc>/lesson.json and its kc matches the folder;
  * a v1.1 lesson's `subject` matches the folder;
  * lesson_id is unique across the repository;
  * APPROVED needs a passed review by a reviewer starting with "human:" (for v1 lessons too);
  * if content/curriculum/kcs.json exists, every kc and prerequisite must be listed there.
Exit code 0 = every lesson passed.
"""
import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.dirname(HERE)
SUBJECTS = ("mathematics", "physics", "chemistry", "biology", "english")
SCHEMAS = {
    "quira.lesson.v1": "quira.lesson.v1.schema.json",
    "quira.lesson.v1.1": "quira.lesson.v1.1.schema.json",
}


def load_validator():
    spec = importlib.util.spec_from_file_location("validate_lesson", os.path.join(HERE, "validate_lesson.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def read_json(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def find_lessons(root):
    out = []
    lessons_dir = os.path.join(root, "lessons")
    for dirpath, _dirs, files in os.walk(lessons_dir):
        for f in files:
            if f.endswith(".json"):
                out.append(os.path.join(dirpath, f))
    return sorted(out)


def validate_repo(root=CONTENT):
    vl = load_validator()
    schemas = {k: read_json(os.path.join(root, "contract", v)) for k, v in SCHEMAS.items()}
    kc_registry = None
    reg_path = os.path.join(root, "curriculum", "kcs.json")
    if os.path.exists(reg_path):
        kc_registry = {k["id"] for k in read_json(reg_path)["kcs"]}
    results, seen_ids = [], {}
    for path in find_lessons(root):
        rel = os.path.relpath(path, root)
        entry = {"path": rel, "errors": [], "warnings": [], "reviews": [], "report": []}
        results.append(entry)
        parts = rel.split(os.sep)
        if len(parts) != 4 or parts[0] != "lessons" or parts[3] != "lesson.json":
            entry["errors"].append("lessons must live at content/lessons/<subject>/<kc>/lesson.json")
            continue
        subject, kc_dir = parts[1], parts[2]
        if subject not in SUBJECTS:
            entry["errors"].append(f"unknown subject folder {subject!r}")
        try:
            lesson = read_json(path)
        except (ValueError, UnicodeDecodeError) as e:
            entry["errors"].append(f"not valid JSON: {e}")
            continue
        contract = lesson.get("contract")
        if contract not in schemas:
            entry["errors"].append(f"unknown contract {contract!r}; expected one of {sorted(schemas)}")
            continue
        res = vl.validate(lesson, schemas[contract], os.path.join(root, "assets"))
        entry.update(errors=list(res.errors), warnings=list(res.warnings), reviews=list(res.reviews),
                     report=list(res.report))
        if res.errors and any(e.startswith("schema:") for e in res.errors):
            continue
        entry.update(lesson_id=lesson["lesson_id"], kc=lesson["kc"], status=lesson["status"],
                     version=lesson["version"], contract=contract, subject=subject)
        if lesson["kc"] != kc_dir:
            entry["errors"].append(f"kc {lesson['kc']} does not match folder {kc_dir}")
        if contract == "quira.lesson.v1.1" and lesson["subject"] != subject:
            entry["errors"].append(f"subject {lesson['subject']} does not match folder {subject}")
        if lesson["lesson_id"] in seen_ids:
            entry["errors"].append(f"lesson_id {lesson['lesson_id']} also used by {seen_ids[lesson['lesson_id']]}")
        seen_ids[lesson["lesson_id"]] = rel
        if lesson["status"] == "APPROVED" and not any(
                r["reviewer"].startswith("human:") and r["result"] == "pass" for r in lesson["qa"]["reviews"]):
            entry["errors"].append("APPROVED needs a passed review by a reviewer starting with 'human:'")
        if kc_registry is not None:
            for kc in [lesson["kc"]] + lesson["prerequisite_kcs"]:
                if kc not in kc_registry:
                    entry["errors"].append(f"{kc} is not in content/curriculum/kcs.json")
    return results


def main(argv):
    results = validate_repo()
    failed = 0
    for r in results:
        status = "FAIL" if r["errors"] else "ok"
        failed += bool(r["errors"])
        print(f"[{status}] {r['path']} ({r.get('status', '?')}, {len(r['warnings'])} warnings, "
              f"{len(r['reviews'])} review items)")
        for e in r["errors"]:
            print(f"    ERROR: {e}")
        for w in r["warnings"]:
            print(f"    WARN: {w}")
    print(f"\n{len(results)} lessons, {failed} failed")
    if "--report" in argv:
        with open(argv[argv.index("--report") + 1], "w", encoding="utf-8") as fh:
            json.dump(results, fh, ensure_ascii=False, indent=2)
    if not results:
        print("no lessons found")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
