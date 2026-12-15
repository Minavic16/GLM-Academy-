#!/usr/bin/env python3
"""Build versioned content packs and channel manifests from content/lessons.

Usage:
    python3 -I content/tools/build_packs.py --out DIR --base-url URL --sequence N --commit SHA

Output in DIR:
    pack-<channel>-<subject>-<hash16>.json   one pack per channel and subject (content-addressed)
    manifest-stable.json, manifest-beta.json one manifest per channel

Channels:
    stable  APPROVED lessons only (what learners get by default)
    beta    APPROVED, UNDER_REVIEW and DRAFT lessons (for testers only)

Packs are deterministic: the same lessons give the same bytes and the same sha256, so the app only
downloads a pack again when its content really changed. The manifest lists every pack with its URL,
sha256 and size; the app refuses any pack whose sha256 does not match.

The build refuses to run if any lesson fails validation.
"""
import base64
import hashlib
import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.dirname(HERE)
PACK_FORMAT = "quira.pack.v1"
MANIFEST_FORMAT = "quira.content.manifest.v1"
CHANNELS = {
    "stable": ("APPROVED",),
    "beta": ("APPROVED", "UNDER_REVIEW", "DRAFT"),
}


def canonical(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def load_validate_all():
    spec = importlib.util.spec_from_file_location("validate_all", os.path.join(HERE, "validate_all.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def build(out_dir, base_url, sequence, commit, root=CONTENT):
    va = load_validate_all()
    results = va.validate_repo(root)
    bad = [r["path"] for r in results if r["errors"]]
    if bad:
        raise SystemExit(f"refusing to build: {len(bad)} lessons fail validation: {bad}")
    if not base_url.startswith("https://") or not base_url.endswith("/"):
        raise SystemExit("--base-url must start with https:// and end with /")
    os.makedirs(out_dir, exist_ok=True)
    lessons = []
    for r in results:
        lesson = va.read_json(os.path.join(root, r["path"]))
        lessons.append((r["subject"], lesson))
    manifests = {}
    for channel, statuses in CHANNELS.items():
        packs = []
        for subject in va.SUBJECTS:
            chosen = sorted((l for s, l in lessons if s == subject and l["status"] in statuses),
                            key=lambda l: l["lesson_id"])
            if not chosen:
                continue
            asset_ids = sorted({a["id"] for l in chosen for a in l.get("assets", [])})
            assets = []
            for aid in asset_ids:
                a = next(a for l in chosen for a in l.get("assets", []) if a["id"] == aid)
                with open(os.path.join(root, "assets", a["path"]), "rb") as fh:
                    data = fh.read()
                if sha256(data) != a["sha256"]:
                    raise SystemExit(f"asset {aid} changed after validation")
                assets.append({"id": aid, "path": a["path"], "media_type": a["media_type"], "sha256": a["sha256"],
                               "bytes": len(data), "encoding": "base64", "data": base64.b64encode(data).decode()})
            pack = {
                "format": PACK_FORMAT, "channel": channel, "subject": subject,
                "lessons": [{"lesson_id": l["lesson_id"], "kc": l["kc"], "version": l["version"],
                             "status": l["status"], "contract": l["contract"], "sha256": sha256(canonical(l)),
                             "lesson": l} for l in chosen],
                "assets": assets,
            }
            data = canonical(pack)
            digest = sha256(data)
            name = f"pack-{channel}-{subject}-{digest[:16]}.json"
            with open(os.path.join(out_dir, name), "wb") as fh:
                fh.write(data)
            packs.append({"subject": subject, "file": name, "url": base_url + name, "sha256": digest,
                          "bytes": len(data), "lesson_count": len(chosen),
                          "lessons": [{"lesson_id": l["lesson_id"], "kc": l["kc"], "version": l["version"],
                                       "status": l["status"]} for l in chosen]})
        manifest = {"format": MANIFEST_FORMAT, "channel": channel, "sequence": sequence,
                    "source_commit": commit, "pack_format": PACK_FORMAT, "packs": packs}
        with open(os.path.join(out_dir, f"manifest-{channel}.json"), "w", encoding="utf-8") as fh:
            json.dump(manifest, fh, ensure_ascii=False, indent=2, sort_keys=True)
            fh.write("\n")
        manifests[channel] = manifest
    return manifests


def main(argv):
    def arg(name, default=None):
        return argv[argv.index(name) + 1] if name in argv else default

    out, base = arg("--out"), arg("--base-url")
    seq, commit = arg("--sequence"), arg("--commit", "unknown")
    if not out or not base or not seq or not seq.isdigit():
        print(__doc__)
        return 2
    manifests = build(out, base, int(seq), commit)
    for ch, m in manifests.items():
        print(f"{ch}: {len(m['packs'])} packs, {sum(p['lesson_count'] for p in m['packs'])} lessons")
        for p in m["packs"]:
            print(f"  {p['subject']}: {p['lesson_count']} lessons, {p['bytes']} bytes, sha256 {p['sha256']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
