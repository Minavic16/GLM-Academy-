# Plan: kc.linear_equations_one_var (Linear equations in one variable)

Status: DRAFT. Written 2026-12-15 by Claude (Opus 5.5) from LESSON_FLOW_SPEC.md, AUTHORING_BRIEF.md, quira.lesson.v1.schema.json, the gold example lesson.kc.linear_inequalities_analytic.json, GLM Academy Teaching Philosophy v1.0 and GLM_Math_CDG_v0.6. Needs a human read before any status change.

## 1. KC record (from GLM_Math_CDG_v0.6)

| Field | Value |
|---|---|
| KC | kc.linear_equations_one_var, "Linear equations (1 var)", domain Algebra, ACCEPTED |
| TaskModel / method | tm.solve_linear_equations_one_var / method.balance_transposition |
| Prerequisites (AND) | kc.integer_arithmetic, kc.algebraic_expressions |
| Misconception in CDG | misc.sign_error_transposition: "Forgetting to flip sign when moving terms across '='." |
| Exam tags | J, W ("Linear & simultaneous linear equations", Covered). Third-party sources only (jambsyllabus.com, waecsyllabus.com); no primary document read. |
| Downstream KCs | linear_inequalities_analytic (gold lesson exists), change_of_subject, simultaneous_linear_equations, quadratic_by_factorisation, and 11 more |

Why this KC first: it is the only Math KC besides the gold one whose answers are single-variable linear relations, which is all the current validator and schema can check. It is also the prerequisite of the gold lesson, so a learner who fails the gold probe has somewhere to go.

Alignment: provisional_third_party.

## 2. Scope of this lesson and what is left out

Taught: equations of the form ax + b = c and ax + b = cx + d with integer coefficients (positive and negative), answers that may be negative or fractions, checking by substitution, and the transposition shortcut (moving a term across changes its sign).

Left out, recorded in qa.outstanding_issues (not dropped silently):
1. Equations with brackets such as 3(x − 2) = 12. The validator's text parser cannot read a number directly before a bracket (it crashes with a TypeError rather than reporting an error), so these cannot be checked yet.
2. Equations with fractional coefficients such as x/3 + 2 = 5 or (x + 1)/2 = 4. The parser can read these, but they are a separate idea (clearing denominators) and would break the one-idea-per-scene limit in this lesson. Proposed: a second lesson for this KC, or a KC split in the CDG.
3. Simultaneous linear equations are a separate KC (simultaneous_linear_equations).

## 3. Objectives

| Id | Objective | Bloom |
|---|---|---|
| O1 | Explain that an equation stays true when the same operation is done to both sides, and that moving a term across the equals sign is a shortcut for this, so the term changes sign. | understand |
| O2 | Solve linear equations of the form ax + b = c, including negative coefficients and answers, and check the answer by substitution. | apply |
| O3 | Solve linear equations with the variable on both sides, ax + b = cx + d. | apply |

## 4. Probe (prerequisite_check, 2 questions)

The CDG prerequisites are signed-number arithmetic and algebraic expressions. The contract has no question format for plain arithmetic or for simplifying an expression (all four formats need a linear relation with options like "x = 5"), so both probes are the simplest possible equations, each built to isolate one prerequisite. Recorded as an outstanding contract gap.

| Id | Stem | Key | Distractors (each a "Possible:" hypothesis) | Tests |
|---|---|---|---|---|
| q_p1 | Solve x + 9 = 4. | x = −5 | 13 (added 9), 5 (sign slip taking 9 from 4), −13 (sign slips on both numbers) | kc.integer_arithmetic |
| q_p2 | Solve 3x + 2x = 20. | x = 4 | 10/3 (multiplied coefficients to 6x), 15 (took 3 and 2 away from 20), 100 (multiplied by 5 instead of dividing) | kc.algebraic_expressions (like terms) |

Detour: the schema allows one prereq_detour. It is set to kc.integer_arithmetic when q_p1 is wrong, returning to sc_anchor. A wrong q_p2 should detour to kc.algebraic_expressions, but the schema cannot express a second detour. Outstanding issue.

## 5. Hook (optional, predict only, no scored question)

Chidi thinks of a number, multiplies it by 4, adds 7 and gets 31. The learner predicts the number before the reveal (6). Resolved two scenes later in sc_undo, which uses the same numbers. Same hook_policy as the gold lesson (show only when both probes are correct and there is no earlier evidence).

## 6. Anchor and its limits

Anchor: the two-pan scale from the JSS Basic Science lab. Left pan: three identical bags of garri and two 1 kg weights. Right pan: eleven 1 kg weights. The scale is level. Take 2 kg off each pan: still level, so 3 bags = 9 kg and one bag = 3 kg.

Visual: comparison_pair (left, operation, right, reveal), the closest template in the registry. A proper balance_scale template would be better; requested as an outstanding issue, not used.

De-anchor (sc_deanchor, after the three scenes that use the scale): a real pan cannot hold a negative weight, and x need not be a weight; in an equation x can be negative or a fraction. Keep the rule (same operation on both sides), not the picture.

## 7. Scene sequence (one idea per scene, batches of at most 4)

| Batch | Scene | Kind | One idea | Visual |
|---|---|---|---|---|
| b1 Warm-up and a picture | sc_probe | probe | two warm-up questions | text_card |
| | sc_hook | hook (optional) | predict Chidi's number | text_card |
| | sc_anchor | anchor | a level scale stays level if both pans change the same way | comparison_pair |
| b2 Keep it balanced | sc_balance | concept | do the same operation to both sides (3x + 2 = 11 → x = 3) | symbolic_steps |
| | sc_undo | concept | undo the steps in reverse order (Chidi: 4x + 7 = 31 → x = 6) | symbolic_steps |
| | sc_both_sides | concept | x on both sides: first gather the x terms (5x + 3 = 2x + 15 → x = 4) | symbolic_steps |
| | sc_deanchor | deanchor | where the scale picture stops being true | text_card |
| b3 The shortcut and an example | sc_transpose | concept | moving a term across changes its sign (7x + 4 = 3x + 24; wrong line 7x + 3x + 4 = 24 struck) | symbolic_steps |
| | sc_worked | worked | 6x − 5 = 2x + 7 → 4x − 5 = 7 → 4x = 12 → x = 3, then check 13 = 13. Links to probe q_p2 (joining x terms). | symbolic_steps |
| | sc_faded | faded | learner chooses the last line (q_f1, q_f2) | symbolic_steps |
| b4 Check | sc_check | check | three slots, no hints for it to count | text_card |
| | sc_summary | summary | four retrieval lines | text_card |

## 8. Faded examples (guided_practice, hints allowed)

| Id | Lines shown | Key | Distractors |
|---|---|---|---|
| q_f1 | 9x + 2 = 4x + 17 / 5x = 15 / ? | x = 3 | 10 (took 5 away instead of dividing), 75 (multiplied by 5), 1/3 (divided the wrong way round) |
| q_f2 | 2x − 9 = 5x + 3 / −3x = 12 / ? | x = −4 | 4 (sign slip dividing by −3), 15 (added 3 instead of dividing), −1/4 (divided the wrong way round) |

## 9. Check slots (session_check, 4 variants each, no hints for a pass)

Slot A, "Two-step equation", stage 2, routine, choose_solution, objective O2:

| Id | Stem | Key | Distractors |
|---|---|---|---|
| q_a1 | 5x − 4 = 21 | 5 | 17/5 (moved −4 without changing sign), 25 (did not divide), 20 (took 5 away instead of dividing) |
| q_a2 | −3x + 8 = 20 | −4 | −28/3 (moved 8 without changing sign), 12 (did not divide), 4 (sign slip dividing by −3) |
| q_a3 | 7x + 9 = −5 | −2 | 4/7 (moved 9 without changing sign), −14 (did not divide), 2 (sign slip on the answer) |
| q_a4 | 11 − 2x = 3 | 4 | −7 (moved 11 without changing sign), −8 (did not divide), −4 (sign slip dividing by −2) |

Slot B, "Find the first wrong line", stage 4, non_routine, error_spotting, objective O1:

| Id | Lines | First wrong line | Error |
|---|---|---|---|
| q_b1 | 6x + 5 = 2x + 21 / 6x + 2x + 5 = 21 / 8x = 16 / x = 2 | 2 | +2x moved left without changing sign |
| q_b2 | 4x − 7 = 2x + 9 / 2x − 7 = 9 / 2x = 2 / x = 1 | 3 | −7 moved right without changing sign |
| q_b3 | 3x + 4 = 5x − 8 / 3x − 5x + 4 = −8 / −2x = −12 / x = −6 | 4 | sign slip dividing by −2 |
| q_b4 | 10 − 3x = 2x + 25 / 10 = 5x + 25 / 5x = 35 / x = 7 | 3 | +25 moved left without changing sign |

Slot C, "x on both sides", stage 5, routine, choose_solution, objective O3:

| Id | Stem | Key | Distractors |
|---|---|---|---|
| q_c1 | 8x + 3 = 5x + 18 | 5 | 15/13 (added 5x instead of subtracting), 7 (moved 3 without changing sign), 15 (did not divide) |
| q_c2 | 2x − 5 = 6x + 11 | −4 | 4 (sign slip dividing by −4), 2 (added 6x instead of subtracting), −3/2 (moved −5 without changing sign) |
| q_c3 | 9x − 2 = 4x + 13 | 3 | 15/13 (added 4x), 11/5 (moved −2 without changing sign), 15 (did not divide) |
| q_c4 | 3x + 10 = 7x − 6 | 4 | −4 (sign slip dividing by −4), −8/5 (added 7x), −1 (moved 10 without changing sign) |

Pass = all three slots right, no hints, confidence captured. Partial (one slot wrong) = one repair for that slot's concept, then an unseen variant. Fail = a different-representation repair per missed concept. loop_cap 2.

## 10. Repairs (each in a different representation from the scene it repairs)

| Id | Representation | Targets | Idea |
|---|---|---|---|
| rp_numbers_balance | numbers_first | sc_balance | 10 = 10; add 3 to both sides, still true; add 3 to one side only, false |
| rp_concrete_undo | concrete_case | sc_undo | socks then shoes: you take the shoes off first |
| rp_sub_both | substitution_test | sc_both_sides | try x = 3 and x = 4 in 5x + 3 = 2x + 15; only 4 balances, and still balances after subtracting 2x |
| rp_walk_transpose | symbolic_walkthrough | sc_transpose | write the long form 7x + 4 − 3x = 3x + 24 − 3x, then tidy it |
| rp_sub_transpose | substitution_test | sc_transpose | x = 5 works in the original (39 = 39) but not in the wrong line (54 ≠ 24) |
| rp_sub_worked | substitution_test | sc_worked | test x = 3 in every line of the worked example |

## 11. Retention and transfer (no intervals written; the app schedules them)

| Id | Role | Item | Key |
|---|---|---|---|
| q_r1 | retention_check | Solve 6x − 7 = 29 (new numbers) | x = 6 |
| q_r2 | retention_check | fill_step: 8x + 1 = 3x + 21 / 5x = 20 / ? (new representation) | x = 4 |
| q_r3 | transfer_check | Dispatch rider: ₦200 pick-up fee plus ₦150 per km, 200 + 150x naira; Ada paid ₦1,100. How many km? | x = 6 |
| q_r4 | transfer_check | School hall: 450 chairs, rows of 25, 450 − 25r left; 75 left. How many rows? | r = 15 |

dependency_application: not added; listed as outstanding until a downstream lesson (for example the gold inequalities lesson) is linked.

## 12. Misconceptions recorded (all status candidate)

- misc.sign_error_transposition (CDG v0.6).
- misc.inverse_operation_choice: takes the coefficient away instead of dividing by it (authoring hypothesis).
- misc.gather_by_adding: adds an x term to the other side instead of subtracting it (authoring hypothesis).
- misc.divide_negative_sign_slip: sign slip when dividing by a negative coefficient (authoring hypothesis).

## 13. Things a human should decide

1. Is the two-pan Basic Science scale familiar enough for the target learners, or is another anchor better?
2. Should brackets and fractional coefficients be a second lesson for this KC, or should the CDG split the KC?
3. Should the contract gain arithmetic and expression formats so probes can test the real prerequisites?
