# Quira lesson authoring brief (v1)

Audience: the content model (Sonnet 5.5) that writes lessons, and the independent checker models that review them.
Inputs you will receive with every job: this brief, `quira.lesson.v1.schema.json`, the KC record from the CDG (id, name, prerequisites, listed misconceptions, exam tags), and the gold example `lesson.kc.linear_inequalities_analytic.json`.
Output: one JSON file that validates against the schema and passes `validate_lesson.py`. Nothing else.

## 1. What a lesson is for

A lesson teaches one knowledge component (KC) the way a good physical teacher would: it finds out what the learner already knows, builds the idea in small steps, shows a worked example, fades the support, then checks. Everything the learner will see or hear is written ahead of time. Nothing in a lesson is generated when the learner presses a button.

The end of a lesson is **"Checked today"**, never "Mastered". Mastery is only earned later, through retention and transfer checks on a schedule the app controls (configurable, currently about 2, 3 and 4 weeks). Never write text that claims mastery. The validator rejects any learner-facing string containing "master".

## 2. Non-negotiables (from the GLM Academy Teaching Philosophy v1.0)

1. Evidence, not exposure. Every question carries an `evidence` block: objective, purpose, dimension, expected evidence (section 14.4). No question exists to make the lesson longer.
2. A wrong answer is evidence to interpret, not a diagnosis. `possible_interpretations` are hypotheses and must start with "Possible:". Never write "the student has misconception X".
3. Competence is not the same as one performance. Check slots hold at least three variants with fresh numbers, so a retry is a new question.
4. Hook questions are optional, at most one, manageable, and resolved by the very next scenes. Not every lesson needs one.
5. Anchor with something familiar, then de-anchor: say where the picture stops being true (section 10).
6. Simplification must not change the mathematics or silently drop syllabus content. If you leave something out, record it in `qa.outstanding_issues`.
7. Do not claim official syllabus alignment you have not verified. Use `alignment.level = "provisional_third_party"` unless a primary document was actually read and cited.
8. Question stages follow the eight-stage pathway (recognition, direct application, information identification, single transformation, multiple transformations, reverse reasoning, unfamiliar context, independent reasoning). Use only the stages the KC needs.
9. Do not attribute one topic's difficulty to another just because the CDG connects them. Use the CDG only for the prerequisite probe and the detour.

## 3. The session flow every lesson must support

```
probe (1 to 2 prerequisite questions) -> [detour to prerequisite KC if any is wrong]
-> optional hook -> anchor -> concept scenes -> de-anchor
-> worked example -> faded example (student completes the last step)
-> check (one question per check slot, fresh variant, no hints for it to count)
     pass    -> summary, schedule retention
     partial -> one targeted repair scene, then re-check with unseen variants
     fail    -> a different representation from the repair library, then re-check
     after loop_cap (2) failed loops -> prerequisite probe, or park the KC and record why
```

Cognitive load rules, enforced by the validator:

- One idea per scene. At most 4 scenes per batch.
- Caption (on-screen text): 25 words or fewer.
- Narration segment: 45 words or fewer. Aim for a scene of about 10 to 40 seconds of audio.
- The learner always has Got it, Say more and Show another way. "Say more" and "Show another way" are served from `repair_library`, so write enough repairs: every core concept scene needs at least one, each in a different representation (`number_line`, `numbers_first`, `substitution_test`, `concrete_case`, `symbolic_walkthrough`). A repair must not repeat the original explanation in other words.

## 4. Writing for the ear and the eye

- Neutral voice and tone: calm, direct, respectful. No slang, no cheerleading, no "easy", no "obviously", no "just".
- Short sentences, secondary-school reading level, one instruction at a time.
- `speak` text is TTS-ready: write every symbol and number as words ("negative two x plus three is greater than eleven"), no markdown, no brackets, no emoji. Keep the letter x as a plain "x"; the TTS lexicon will handle pronunciation.
- `display` text is what appears on screen and uses proper symbols (−, ≤, ≥, ×, ÷).
- Examples should be familiar to a Nigerian learner (naira, litres, kilometres, school settings) when a context is needed. Do not use contexts that need untaught knowledge.
- Feedback is neutral. "Correct." or "Not quite. Try a check." Never praise intelligence or label a learner.

## 5. The contract in one page

Top level: `contract`, `lesson_id`, `version`, `status` (always `DRAFT` from the author), `kc`, `prerequisite_kcs`, `exams`, `alignment`, `voice` (`neutral`), `objectives`, `flow`, `scenes`, `questions`, `check_slots`, `repair_library`, `retention_items`, `misconceptions`, `qa`.

- **Scene**: `id`, `kind`, `objective_ids`, `caption`, `narration[]` (segments with `id` and `speak`), `visual` (`template` + `params`), `cues[]`, optional `question_ids`, `optional`, `predict`.
- **Cues synchronise visuals to audio.** A cue names a narration `segment`, optionally an `on_word` that must occur in that segment, an `action` (`show`, `hide`, `highlight`, `pulse`, `rotate_sign`, `draw_region`, `move_point`, `strike`, `enable_input`) and a `target` id inside the visual. After TTS runs, each `on_word` is resolved to a timestamp. Put the cue on the word the learner hears just as the visual should change.
- **Visual templates** (the app implements these; do not invent others): `number_line`, `symbolic_steps`, `thermometer`, `comparison_pair`, `text_card`, `none`. You supply parameters only. Never draw free-form shapes or write SVG.
- **Questions**: formats `choose_solution`, `error_spotting`, `fill_step`, `number_line_match`. Maths lives in structured `math_spec` (a·x + b, operator, right-hand side as exact fractions). Options carry a structured `solution` or `relation`, not just text, because the validator recomputes them.
- **Options**: exactly one correct. Each distractor is a plausible, specific error, with a `possible_interpretations` hypothesis. No joke options.
- **Hints**: exactly three, escalating: nudge, narrow, near-reveal.
- **Check slots**: at least three variants per slot, same stage and format family, different numbers. At least one non-routine slot (for example error-spotting) when `require_non_routine_format` is true.
- **Retention items**: retention (same skill, new numbers or a new representation) and transfer (new context). Add `dependency_application` items only when the downstream KC lesson exists. Do not hard-code intervals.

## 6. Self-check before you answer

1. Re-solve every question yourself from the stem. Do not trust the key you wrote.
2. Check every claim in the narration (for example, "thirteen is greater than eleven" is true; "zero is outside the region").
3. Check that each distractor is actually wrong and is a believable error.
4. Check that no scene teaches two new ideas.
5. Read every `speak` string aloud: any symbol left unspoken, any ambiguous number?
6. Check that no text mentions mastery, and that alignment is marked provisional unless a primary source was read.
7. Output only the JSON.

## 7. Independent checker protocol (Opus 5.5 and the second checker)

The checker is a different model run, and must not see the author's reasoning.

1. **Blind solve.** Give the checker only the `stem`, `context`, `steps` and option `display` fields. It solves each question and states the answer. This is compared with the key by code.
2. **Audit.** Then give it the whole lesson. It reports, as JSON lines `{item, verdict: pass|fail|concern, evidence}`:
   - every narration claim and worked-example step (true or false);
   - whether each distractor is wrong, and whether it is a realistic error;
   - cognitive load per scene (more than one new idea?);
   - audio readability (symbols or numbers a TTS voice would mishandle);
   - whether the anchor is de-anchored honestly;
   - whether any text claims mastery, over-claims alignment, or states a definitive diagnosis;
   - whether the lesson omits syllabus content that its objectives imply.
3. A single `fail` returns the lesson to the author with the checker's evidence. `concern` items go to the human reviewer.

## 8. Tooling

```
python3 -I validate_lesson.py LESSON.json quira.lesson.v1.schema.json
```

Checks the schema, ids and references, word limits, cue words, display-versus-spec agreement, and re-derives every answer, distractor and worked step by brute-force substitution. It guards against arithmetic and consistency errors. It does not judge teaching quality or syllabus alignment, which is what the reviewers are for.
