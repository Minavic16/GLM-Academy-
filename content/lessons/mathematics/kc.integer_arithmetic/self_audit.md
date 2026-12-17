# Self-audit: lesson.integer_arithmetic (kc.integer_arithmetic, contract quira.lesson.v1.1)

Author: Claude (authoring model), 2026-12-16. Status: DRAFT.
Files: `lesson.json` (built by `build_lesson.py`), `plan.md`, `checks.py`, `validator_output.txt`. Repo copy: `content/lessons/mathematics/kc.integer_arithmetic/lesson.json` (identical file; no assets).

Validator: 0 errors, 0 warnings, 1 REVIEW line (on this folder's copy and on the repo copy).

## AUTHORING_BRIEF section 6 checklist

1. **Re-solve every question from the stem.** Done three independent ways.
   - `build_lesson.py` computes every key from the stem's own expression (`ev` for expression items, the quantity expression for choose_value and numeric_answer) and stops if the stored key differs.
   - `checks.py` re-solves all 19 items from the stems written in `plan.md` (193 checks pass), and a separate script confirmed every key and distractor in `plan.md` matches `lesson.json` (0 mismatches).
   - `validate_lesson.py` re-derives them again (sympy for expression_equivalence and step_error_spotting, exact quantities for choose_value and numeric_answer). I also mutated the lesson on purpose (swapped a key, moved a first-wrong line, broke an error_expression, changed an answer, changed a display); the validator caught each one, so its checks are not empty.
   - Keys by hand: p1 `−4, 0, 9`; f1 −4; f2 −3; a1 5; a2 −7; a3 −5; a4 −14; b1 line 3; b2 line 4; b3 line 2; b4 line 3; c1 −14; c2 2; c3 −4; c4 5; r1 −7; r2 −8; r3 −9 °C; r4 150.

2. **Check every claim in the narration.** The 18 numeric claims made in scenes and repairs (for example −300 − 500 = −800, the pattern 2, 1, 0, −1, −2 times −4 gives −8, −4, 0, 4, 8, and (−2 + 3) × (−4) = −4 as the wrong-order result) are asserted in `build_lesson.py` (`CLAIMS`). Claims that only make sense as words, which a human should read:
   - sc_sub_negative: "taking away a debt makes you better off" as the meaning of subtracting a negative.
   - sc_deanchor: the money picture "cannot multiply a debt by a debt". This is about two negatives; rp_concrete_order still uses money for a count times a debt (3 × (−4)), which has only one negative. Human to confirm the two read as consistent.
   - rp_concrete_move: a lift with floors below ground. Floor 2 down 5 floors reaches floor −3, the third basement.
   - rp_concrete_mult_two: a leaking tank, rate −4 litres per hour, time measured from now, so (−3) × (−4) = 12 means "12 litres more, three hours ago". The table rows were computed (−4 × t for t = −3 to 1).

3. **Each distractor is wrong and a believable error.** For every choose_value item, each distractor carries an `error_expression` that the validator evaluates to the distractor's number (for example q_a1: `a + b` gives −19 for "treated − (−12) as − 12"). For the expression_equivalence items, each distractor value comes from a named slip in `checks.py` (left-to-right order, one sign slip, right size with wrong sign). The validator confirms none equals the key and no two are the same. Step_error_spotting items have exactly one error each; the lines after it follow correctly from the wrong line (checked in `build_lesson.py`).

4. **No scene teaches two new ideas.** Probe, hook, anchor (owing is negative), move (adding or subtracting a positive), add a negative, subtract a negative, de-anchor, one negative factor, two negative factors (pattern), division sign rules, order of operations, one worked example, faded, check, summary. sc_mult_one also shows (−4) × 3 = −12 as the same idea (order does not change the product). sc_order shows the wrong-order result only as a contrast.

5. **Every speak string read aloud.** v1.1 lint passes (no digits or symbols). Speak for maths text is produced by one converter (`sp` in `build_lesson.py`) and I read every display and speak pair. Points for a human:
   - Spoken mixed expressions do not show grouping, for example "negative four minus negative nine times two plus one". The display is on screen at the same time.
   - The probe says "nought point five" (British usage) and "the square root of two".
   - Temperatures are said as "degrees Celsius"; amounts as "naira".

6. **No mastery claim; alignment provisional.** No learner-facing text contains "master" (the validator checks this). The session ends on `checked_today`. `alignment.level` is `provisional_third_party` with the CDG v0.6 coverage matrix as the only source.

7. **Output only the JSON.** The job asked for a package (plan, build script, lesson, validator output, this audit), so this item does not apply as written.

## REVIEW lines from the validator (1)

- `q_p1 (choose_option): the key and distractors are judgement calls, not computed.` A human must confirm that `−4, 0, 9` is the only list of integers, and that 0.5, √2 and −1/2 are each not integers. (√2 is irrational; 0.5 and −1/2 are not whole numbers.)

## What a human must check

1. The four misconceptions are author candidates (status `candidate`). The CDG lists none for this KC.
2. Exam tag is WAEC only (the CDG matrix marks this topic W; JAMB count is 0 of 176). Decide whether JAMB should be added.
3. Scope deferrals in `qa.outstanding_issues`: powers of negatives, non-exact division, ordering with < and >, absolute value.
4. The four text-only stories in item 2 above.
5. 15 main scenes, slightly above the suggested 10 to 14 (the hook is optional).
6. Contract workarounds: expression_equivalence and step_error_spotting items declare the variable x because the schema needs a non-empty list, but no expression uses x. Slot B has no "No line is wrong" choice. Number-line moves are shown as start and end points because the registry has no jump arrow. q_r3 has no unit because °C is refused; °C is in the display only.
7. Visual parameters for v1 templates (number_line, symbolic_steps, comparison_pair, text_card) are not checked by the validator. The table in rp_concrete_mult_two is checked.
8. Two independent checker reviews (blind solve, then audit) are still `pending`.
