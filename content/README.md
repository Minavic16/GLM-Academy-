# GLM Academy lesson content

The lessons the Quira app teaches. This repository is public on purpose: the
app downloads lessons straight from its GitHub Releases without any login.

Lessons live here as JSON, are checked by CI on every push and pull request,
and are published as hashed packs on GitHub Releases. The app downloads a
subject's pack when the student asks for it, checks its hash and keeps it for
offline use.

## Layout

| Path | What it is |
| --- | --- |
| `content/contract/LESSON_FLOW_SPEC.md`, `content/contract/AUTHORING_BRIEF.md` | The authoring rules (unchanged). |
| `content/contract/quira.lesson.v1.schema.json` | The original lesson contract (unchanged). |
| `content/contract/quira.lesson.v1.1.schema.json` | Additive v1.1 contract for all five subjects. |
| `content/contract/CONTRACT_V1_1.md` | What v1.1 adds, with an example of every new question type. |
| `content/lessons/<subject>/<kc>/lesson.json` | One lesson. Folder names must match `subject` and `kc`. |
| `content/tools/validate_lesson.py` | Checks one lesson (v1 and v1.1). |
| `content/tools/validate_lesson_v1_original.py` | The original validator, kept so CI proves v1 lessons still pass it. |
| `content/tools/validate_all.py` | Checks every lesson in the repo. |
| `content/tools/build_packs.py` | Builds packs and channel manifests. |
| `content/tools/test_validator.py` | Tests for the validator (each new format passes, and breaks when it should). |

## Checking lessons locally

```sh
python3 -m pip install --require-hashes "--only-binary=:all:" -r content/tools/requirements.txt   # Python 3.12
python3 -I content/tools/validate_lesson.py content/lessons/mathematics/kc.linear_equations_one_var/lesson.json content/contract/quira.lesson.v1.schema.json
python3 -I content/tools/validate_all.py
python3 -I content/tools/test_validator.py
```

`REVIEW:` lines are items the validator cannot judge (wording, diagrams,
passages). They do not fail CI, but a lesson can only be `APPROVED` once a
review with a reviewer starting `human:` is recorded.

## What CI does (`.github/workflows/content.yml`)

1. Runs the validator tests.
2. Runs the original v1 validator over every v1 lesson.
3. Validates every lesson (`validate_all.py`). Any error fails the build.
4. Builds packs. Output is byte-for-byte reproducible from the same lessons.
5. On a push to `main` only: uploads the packs to a new release
   `content-build-<run number>` (never changed afterwards), then replaces
   `manifest.json` on the `content-stable` and `content-beta` releases.
   The manifest goes last, so it never points at packs that aren't uploaded.

Pull requests only check and build; nothing is published from a branch.

## Channels

- **stable**: only `APPROVED` lessons. This is what students get.
- **beta**: `APPROVED`, `UNDER_REVIEW` and `DRAFT` lessons, for testers.

Every lesson today is `DRAFT`, so the stable channel is empty until lessons
are reviewed and approved.

## How the app gets content

Build the app with the manifest address:

```sh
flutter build apk \
  --dart-define=QUIRA_CONTENT_MANIFEST_URL=https://github.com/<owner>/<this-repo>/releases/download/content-stable/manifest.json \
  --dart-define=QUIRA_CONTENT_CHANNEL=stable
```

The download code is in the Quira app repository, under
`apps/mobile/lib/features/content_packs/`. The app:

- reads the manifest (≤ 256 KB) and refuses one with a lower `sequence` than
  it already has, or one for another channel;
- downloads a subject's pack only when asked (≤ 20 MB), checks its size and
  sha256 against the manifest, then stores it with an atomic write;
- checks the hash again every time it reads a pack back, so lessons work
  offline and a corrupted file is never used;
- talks only to `github.com` and GitHub's release-asset hosts over https,
  checks every redirect, and sends no token or credential of any kind.

**The content must stay public.** The app downloads without a password or
token, so anyone can download the packs. A token in the app would be found
and abused. If content must be private later, it needs a server that checks
the student's login and hands out short-lived links.

Not built yet: the screen that plays a `quira.lesson.v1` lesson, and the
download button that calls `ContentPackRepository`. Diagrams in lessons are
SVG, and showing them in the app needs an SVG package (for example
`flutter_svg`), which isn't in the app's dependencies yet.

## How this relates to the Content Engine

The Rust Content Engine in the Quira repository
(`docs/content/CONTENT_ENGINE.md`) stays as it is.
GitHub packs are the delivery path for authored lessons today, because the
API has no learner delivery endpoint yet. Recommended next step: have the
Content Engine import each published build's record (release tag, commit,
lesson ids and hashes) for its audit and approval history, rather than
replacing either one.

## What is deliberately not in this repo

The curriculum design guides, teaching philosophy, topic notes and the
business plan were not copied here, because this repository is public and
those documents may be licensed or confidential.
