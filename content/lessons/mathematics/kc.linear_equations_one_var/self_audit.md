# Self-audit: lesson.kc.linear_equations_one_var (DRAFT 0.1.0)

Done by the author only. The two independent checker reviews (blind solve, then audit) have NOT been run. A human must review before any status change.

## Maths
- Every question solved again by a separate script (not the validator): all 20 correct answers check out, every wrong option is really wrong, and the first wrong line in all 4 error-spotting items is right (q_b1 line 2, q_b2 line 3, q_b3 line 4, q_b4 line 3).
- Every wrong option was traced back to the mistake its "Possible:" note names (e.g. q_a1: 17/5 comes from 5x = 21 − 4).
- Every number in the narration and repair scenes was checked by hand (scale 3 bags + 2 kg = 11 kg; Chidi 4·6 + 7 = 31; worked check 18 − 5 = 13 and 6 + 7 = 13; repair tests 39 = 39, 24 = 24, 54 ≠ 24, 23 = 23).
- validate_lesson.py: PASSED, 0 errors, 0 warnings (see validator_output.txt).

## Teaching
- One idea per scene. Anchor (scale) comes before the rule; de-anchor scene says where the scale stops working (no negative weights).
- Transposing is taught as a shortcut for the balance rule, with the wrong version struck out (CDG misconception misc.sign_error_transposition).
- Worked example links back to warm-up q_p2 (joining like terms).
- No word "master" in learner text. Summary says "I will bring this back later", no promise of a date.
- Nigerian contexts: Basic Science lab scale, garri, dispatch rider in naira, school hall chairs.

## Things a reviewer should look at
- sc_faded shows q_f1's lines on screen. q_f2 uses different lines, so the app must swap the visual per question.
- Three of four misconceptions are my guesses, not from the CDG. They are marked "candidate".
- Is the two-pan scale familiar enough to SS1-SS3 students? (Listed in qa.outstanding_issues.)
- Full list of open issues is in the JSON under qa.outstanding_issues.
