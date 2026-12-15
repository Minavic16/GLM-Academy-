# Quira lesson flow spec (general, v1)

Hand this file to the agent that builds lessons. It defines the flow every lesson follows, for any subject. The JSON contract (`quira.lesson.v1.schema.json`), the writing rules (`AUTHORING_BRIEF.md`) and the checker (`validate_lesson.py`) sit underneath it. The gold example is `lesson.kc.linear_inequalities_analytic.json`: when this spec and the example seem to disagree, ask; do not guess.

Source of truth for the learning principles: GLM Academy Teaching Philosophy v1.0. Section numbers below refer to it.

## 1. Principles that drive the flow

1. One lesson teaches one knowledge component (KC) from the Curriculum Dependency Graph (CDG).
2. Everything the learner sees or hears is written, checked and approved before release. Nothing in a lesson is generated when the learner taps.
3. The learner moves through small pages (scenes), one idea each, grouped in batches of at most four.
4. The lesson ends in **"Checked today"**. It never says "Mastered". Mastery needs delayed retention and transfer evidence, scheduled by the app.
5. A wrong answer is evidence to interpret, not a diagnosis (§13). Labels are hypotheses ("Possible: ...").
6. Support is faded, never removed silently: model it, share it, then the learner does it alone.
7. Repair changes the representation. It never repeats the same explanation.
8. Required curriculum content is never dropped because a learner struggles. Deferral is recorded with a reason (§24).

## 2. The flow

```
ENTRY
  │
  ▼
PROBE ── any answer wrong ──► DETOUR (prerequisite KC mini-lesson) ──► back to ANCHOR
  │ all correct
  ▼
HOOK (optional) ─► ANCHOR ─► CONCEPT (1..n scenes) ─► DE-ANCHOR
                                                          │
                                                          ▼
                              WORKED EXAMPLE ─► FADED EXAMPLE(S) ─► CHECK (one question per slot)
                                                                       │
                       ┌───────────────────────────────┬───────────────┴──────────────┐
                       ▼                               ▼                              ▼
                     PASS                          PARTIAL                          FAIL
              SUMMARY + schedule             targeted REPAIR then             different REPAIR(s) then
              retention items                RE-CHECK the missed slot         RE-CHECK the missed slots
                                             with unseen variants             with unseen variants
                                                          │
                                       after loop_cap (2) loops still not passed
                                                          ▼
                                   probe the prerequisite via the CDG
                                      gap found → DETOUR, then return
                                      no gap    → PARK the KC (record reason), revisit next session
```

### State table

| State | Scene kind | Purpose | Limits | Exit |
|---|---|---|---|---|
| Probe | `probe` | Check prerequisite knowledge (§16.3) | 1 to 2 questions, purpose `prerequisite_check` | All correct → continue. Any wrong → detour |
| Hook | `hook` | Productive friction (§9) | Optional. At most 1 question (3 absolute maximum). Prediction is logged, not scored | Always followed by explanation in the next scenes |
| Anchor | `anchor` | Connect to a familiar experience (§10.1) | 1 scene, familiar and culturally relevant | Continue |
| Concept | `concept` | Build the idea | One new idea per scene. As many scenes as the KC needs, in batches of ≤4 | Continue |
| De-anchor | `deanchor` | State where the familiar picture stops being true (§10.2) | 1 scene, placed after the concept scenes that use the anchor | Continue |
| Worked | `worked` | Fully modelled example | 1 to 2 scenes. Links to the probe or a prior idea where possible | Continue |
| Faded | `faded` | Learner completes the final step with the rest shown | 1 scene, 2 questions, hints allowed, logged as `guided_practice` | Continue regardless of result; results guide repair |
| Check | `check` | Independent evidence | One question per check slot, a fresh variant each time, no hints for it to count | Pass, partial or fail |
| Summary | `summary` | Retrieval prompts | 1 scene, 3 to 5 lines | Lesson ends: "Checked today" |
| Repair | `repair` | Re-teach in a new representation | 2 to 4 segments, one idea | Re-check |

### Check outcomes

| Outcome | Definition | Next |
|---|---|---|
| Pass (`checked_today`) | Every slot answered correctly, no hints used, at least one non-routine format, confidence captured | Summary, schedule retention |
| Supported | Correct but a hint was used | Not a pass. Re-check unaided with unseen variants |
| Partial | Exactly one slot wrong | One repair for the concept behind that slot, then re-check that slot |
| Fail | Two or more slots wrong | A repair in a different representation for each concept missed, then re-check |

Each repair followed by a re-check is one loop. `loop_cap` is 2. A representation already shown to this learner for a scene is not used again for that scene.

## 3. Pages and cognitive load

- A batch has 1 to 4 scenes. A scene has one idea and one visual.
- Caption (on-screen text): 25 words or fewer. Narration segment: 45 words or fewer. A scene is usually 10 to 40 seconds of audio.
- Every scene carries a caption so the lesson works without audio.
- Controls on every scene: Got it, Say more, Show another way. "Say more" and "Show another way" are answered from `repair_library`. Free-text questions are outside the lesson file and are handled by the live tutor.
- Prediction before reveal (`predict`) is allowed on hook and concept scenes. The learner commits to a guess first.

## 4. Audio and visual synchronisation

- Narration is split into segments. Cues name a segment, an `on_word` that appears in it, an `action` and a visual `target`.
- After text-to-speech, each `on_word` is resolved to a timestamp. The author never writes times.
- `speak` text is TTS-ready (symbols and numbers as words, no markup). `display` text is for the screen.
- Visuals are parametric templates from the app's registry. The author supplies parameters only. A template that is not in the registry must not be used. Ask for it to be built and added to the schema first.
- Voice is a lesson-level setting (`voice.profile`, currently `neutral`). Lessons never hard-code a voice.

## 5. Questions

Every question has: an objective, a purpose, a dimension, and the evidence it is expected to produce (§14.4). No question exists to fill space.

- Purposes: `prerequisite_check`, `productive_challenge`, `guided_practice`, `session_check`, `retention_check`, `transfer_check`, `dependency_application`.
- Stage (1 to 8): recognition, direct application, information identification, single transformation, multiple transformations, reverse reasoning, unfamiliar context, independent reasoning. Use only stages the KC needs (§8).
- Each slot in the check holds at least 3 variants with the same stage and format family and fresh content. The retry is always a new question.
- At least one check slot is non-routine (for example error-spotting, explain-why, interpret a diagram).
- Options: exactly one correct. Each distractor is a specific, believable error with a hypothesis in `possible_interpretations`.
- Hints: exactly three, escalating (nudge, narrow, near-reveal). Feedback is neutral. Every question has a walkthrough.
- Retention items: same skill in new numbers or a new representation (`retention_check`), and new context (`transfer_check`). `dependency_application` items are added only when the downstream KC lesson exists. Intervals are never written into the lesson. The app sets them (currently about 2, 3 and 4 weeks, configurable).

## 6. Evidence the app logs

Per learner, per event, append-only:

`lesson_id, scene_id, question_id, objective_id, purpose, dimension, stage, response, correct, hints_used, time_taken, confidence, representation_shown, repair_attempt_number, loop_number, outcome, timestamp`

Taps on Got it, Say more and Show another way are events too. Profile states are `demonstrated`, `identified_gap`, `insufficient_evidence` (§5.3). A single session never moves a learner to `mastered`.

## 7. Adapting the flow by subject

The flow is the same. What changes is the question formats and visual templates. None of these exist until the app implements them and the schema lists them.

| Subject | Typical formats | Typical visuals to request |
|---|---|---|
| Mathematics | solve, error-spotting, fill-step, number-line match, word problem | number line, symbolic steps, coordinate grid, geometric figure |
| Physics | numeric answer with units, formula selection, graph reading, unit conversion | graph (v–t, s–t), ray diagram, circuit, vector diagram, labelled apparatus |
| Chemistry | balance an equation, identify a species, calculation with moles, interpret a table | particle diagram, apparatus, periodic-table highlight, energy profile |
| Biology | label a diagram, order a process, explain-why, interpret data | labelled organism or organ, process flow, graph |
| English | passage-based comprehension, error correction, vocabulary in context | text with highlight spans |
| Economics | calculation, graph shift, short explanation | supply and demand curves, tables |

Rules for new subjects:

1. The KC record must exist in the CDG with prerequisites and listed misconceptions. If it does not, stop and report it.
2. Any maths or science claim must be checkable by code where possible (units, balancing, arithmetic), as the validator does for algebra. Where it cannot be machine-checked, flag it for the human reviewer.
3. Diagram accuracy is reviewed (§26): labels, units and proportions.

## 8. Agent procedure for one lesson

1. **Inputs.** KC record and CDG edges, prerequisite KCs, listed misconceptions, syllabus notes with their alignment level, the schema, the brief, this spec and the gold example. If any is missing, stop and ask.
2. **Plan first.** Write `plan.md` before any JSON: objectives (with Bloom level), probe questions, anchor and its limits, the concept sequence with one idea per scene, the worked example and its link to the probe, faded examples, check slots with four variants each, repairs per concept (each in a different representation), retention and transfer items. Stop here for the human only if something is unclear.
3. **Write the lesson JSON** to the schema. Status stays `DRAFT`.
4. **Run the validator** until there are no errors and no warnings you cannot justify.
5. **Self-audit** with the brief's checklist (section 6).
6. **Independent review.** Opus 5.5 and Gemini 4 Neon each follow the checker protocol (blind solve first, then audit). Any `fail` goes back to step 3 with the evidence. Maximum 3 rounds, then escalate to the human.
7. **Deliver** a package: `lesson.<kc>.json`, `plan.md`, validator output, both checker reports and the list of `qa.outstanding_issues`. Set `UNDER_REVIEW`. Only a human sets `APPROVED`.

## 9. The agent must not

- Claim mastery, claim verified syllabus alignment without a cited primary source, or state a definitive diagnosis from a wrong answer.
- Use a visual template, question format or field that is not in the schema.
- Put two new ideas in one scene, or exceed the word limits.
- Reuse the same explanation in a repair scene.
- Hard-code retention intervals, voices or learner-specific content.
- Rewrite or weaken the validator or schema to make a lesson pass. Report the problem instead.
- Silently drop syllabus content. Record it in `qa.outstanding_issues`.

## 10. Definition of done

- Validator: 0 errors.
- Every answer, claim and distractor independently verified by both checkers.
- 3 or more check slots with 3 or more variants each, at least one non-routine.
- Every core concept scene has at least one repair scene in a different representation.
- Retention and transfer items present. Downstream-dependent items listed as outstanding.
- Alignment level stated honestly. Outstanding issues listed.
- A human has read `plan.md` and the lesson before status changes to `APPROVED`.

## 11. Known gaps in the contract (report them, do not work around them)

1. A question is not linked directly to the scene to repair. The app currently uses the question's `objective_id`. A `repair_targets` field would be more precise.
2. The schema's maths fields (`math_spec`, `solution`, `relation`) are specific to linear relations. Other subjects need their own question types added before they can be validated.
3. The visual template registry is defined by the app, not by the schema. Keep the two in step.
4. The hook's prediction has no evidence block. The app logs it as `productive_challenge` against the scene's objectives.
