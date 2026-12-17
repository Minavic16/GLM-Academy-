# Plan: kc.integer_arithmetic (Signed-number arithmetic)

Status: DRAFT. Written 2026-12-15 by Claude (Opus 5.5); revised 2026-12-16 for contract quira.lesson.v1.1 (see "v1.1 format mapping" at the end) and built into lesson.json by build_lesson.py. Numbers in this plan are re-checked by checks.py; the lesson itself is re-checked by build_lesson.py and validate_lesson.py. Needs a human read before any status change.

## 1. KC record (from inventory.json)

| Field | Value |
|---|---|
| KC | kc.integer_arithmetic, "Signed-number arithmetic", domain Number & Numeration |
| needs (inventory) | num |
| Prerequisites (AND) | kc.number_system_classification. external_prereqs: none |
| Misconceptions in CDG | none listed |
| Exam tags | inventory.json gives none. Left for the human. |
| Alignment | provisional_third_party. No primary syllabus document was read. |
| Downstream KCs (inventory) | kc.fraction_decimal_operations, kc.indices_laws, kc.surds, kc.number_bases, kc.modular_arithmetic, kc.algebraic_expressions, kc.linear_equations_one_var, kc.binary_operations, kc.factorisation_patterns, kc.factorisation_quadratic_trinomial, kc.data_representation, kc.counting_principle, kc.sequences_series, kc.angle_facts_basic |

## 2. Scope of this lesson and what is left out

Taught: adding and subtracting integers as movement on a number line, including adding a negative and subtracting a negative; multiplying and dividing integers with the sign rules (one negative gives a negative answer, two negatives give a positive answer); the order of operations (brackets, then × and ÷ from left to right, then + and − from left to right) with negative numbers.

Left out, recorded in qa.outstanding_issues (not dropped silently):
1. Powers of negative numbers, such as (−3)² = 9 against −3² = −9. This belongs to kc.indices_laws.
2. Division that does not give an integer, such as −7 ÷ 2 = −3.5. The lesson uses only exact divisions; non-integer answers belong to kc.fraction_decimal_operations.
3. Comparing and ordering integers with < and > (for example −7 < −3). The number line shows it informally, but it is not checked here. A human should decide whether it belongs to this KC or to kc.number_system_classification.
4. Absolute value (modulus) notation |−5|. No KC in the inventory holds it.

## 3. Objectives

| Id | Objective | Bloom |
|---|---|---|
| O1 | Add and subtract integers, including adding a negative and subtracting a negative, by movement on a number line. | apply |
| O2 | Multiply and divide integers with the sign rules, and explain from a number pattern why a negative times a negative is positive. | understand |
| O3 | Work out expressions with several operations on integers in the correct order. | apply |

## 4. Probe (prerequisite_check, 1 question)

The CDG lists one prerequisite, kc.number_system_classification. One probe isolates it: recognising integers.

| Id | Stage, bloom, format | Stem | Key | Distractors | Hints and walkthrough (one line) |
|---|---|---|---|---|---|
| q_p1 | 1, remember, choose_option | Which list contains only integers? | `−4, 0, 9` | `−4, 0.5, 9` Possible: thinks a decimal between two integers is an integer. `√2, 0, 9` Possible: thinks a number with a root sign is an integer. `−1/2, 0, 9` Possible: thinks every negative number is an integer. | Hints: integers are whole numbers and their negatives; no parts; check every number in the list. Walkthrough: −4, 0 and 9 are integers; 0.5, √2 and −1/2 are not. |

Purpose prerequisite_check, dimension conceptual, objective: prerequisite (kc.number_system_classification).

Detour: kc.number_system_classification when q_p1 is wrong, then back to sc_anchor.

## 5. Hook (optional, predict only, no scored question)

"Obi owes ₦300, so his balance is −₦300. He borrows ₦500 more. Predict his new balance." The learner picks −₦800, −₦200, ₦200 or ₦800. Logged, not scored. Resolved in sc_move (the next batch): −300 − 500 = −800. Same hook_policy as the gold lesson.

## 6. Anchor and its limits

Anchor: a shop balance in naira. Money you have is positive. Money you owe is negative: owing ₦300 is −300, three hundred below zero. Getting money moves the balance up (right on the number line); spending or borrowing moves it down (left). Removing a debt moves the balance up.

Visual: number_line (v1), labelled in naira.

De-anchor (sc_deanchor, after the add and subtract scenes, before multiplication): the money picture explains adding and subtracting, including taking away a debt. It cannot explain (−3) × (−4): there is no "debt times debt". For × and ÷ we use number patterns, not money. Keep the rule (move along the line for + and −), not the shop.

## 7. Scene sequence (one idea per scene, batches of at most 4)

| Batch | Scene | Kind | One idea | Caption (≤25 words) | Visual |
|---|---|---|---|---|---|
| b1 Warm-up and a picture | sc_probe | probe | one warm-up question | Quick warm-up: one question on integers. | text_card |
| | sc_hook | hook (optional) | predict Obi's balance | Predict first: Obi's balance is −₦300. He borrows ₦500 more. What is his balance now? | comparison_pair |
| | sc_anchor | anchor | owing money is a negative number | Money you have is positive. Money you owe is negative. Owing ₦300 is −300. | number_line |
| b2 Adding and subtracting | sc_move | concept | + a positive moves right, − a positive moves left (resolves the hook) | Adding a positive number moves right. Subtracting a positive number moves left: −300 − 500 = −800. | number_line |
| | sc_add_negative | concept | adding a negative moves left | Adding a negative number moves left, the same as subtracting: 7 + (−4) = 7 − 4 = 3. | number_line |
| | sc_sub_negative | concept | subtracting a negative moves right | Subtracting a negative number moves right, the same as adding: 5 − (−3) = 5 + 3 = 8. | number_line |
| | sc_deanchor | deanchor | where the money picture stops | Money explains adding and subtracting. It cannot explain (−3) × (−4). There is no debt times a debt. | text_card |
| b3 Multiplying, dividing and order | sc_mult_one | concept | one negative factor gives a negative answer | 3 × (−4) means three lots of −4: (−4) + (−4) + (−4) = −12. One negative sign gives a negative answer. | symbolic_steps |
| | sc_mult_two | concept | negative × negative is positive (pattern) | Pattern: 1 × (−4) = −4, 0 × (−4) = 0, (−1) × (−4) = 4. Each answer goes up by 4. | symbolic_steps |
| | sc_divide | concept | division follows the same sign rules | Division undoes multiplication, so the sign rules match: −12 ÷ 3 = −4 and −12 ÷ (−3) = 4. | symbolic_steps |
| | sc_order | concept | order of operations with negatives | Multiply and divide before adding and subtracting: −2 + 3 × (−4) = −2 + (−12) = −14. | symbolic_steps |
| b4 Example and check | sc_worked | worked | −5 − 4 × (−3) = −5 − (−12) = −5 + 12 = 7 (links to probe q_p1: every number and answer is an integer) | Multiply first: −5 − 4 × (−3) = −5 − (−12). Subtracting a negative is adding: −5 + 12 = 7. | symbolic_steps |
| | sc_faded | faded | learner chooses the last line (q_f1, q_f2) | Your turn: choose the last line. | symbolic_steps |
| | sc_check | check | three slots, no hints for it to count | Three questions. The check counts if you use no hints. | text_card |
| | sc_summary | summary | four retrieval lines | Remember these four rules. | text_card |

Summary lines: adding a negative is subtracting; subtracting a negative is adding; × or ÷ with one negative gives a negative answer, with two negatives a positive answer; × and ÷ before + and −.

## 8. Faded examples (guided_practice, hints allowed)

Both: stage 4, apply, format expression_equivalence (the stem shows line 1; the target is the expression on line 1), objective O3, dimension procedural. The learner sees the lines and chooses the last one.

| Id | Lines shown | Key | Distractors | Hints and walkthrough (one line) |
|---|---|---|---|---|
| q_f1 | Work out 6 + (−2) × 5. Line 1: = 6 + (−10). Line 2: ? | `−4` | `16` Possible: treated + (−10) as + 10. `4` Possible: worked out 10 − 6 and dropped the minus sign. `−16` Possible: added 6 and 10 and kept the minus sign. | Hints: adding a negative moves left; start at 6 and move 10 left; you pass 0. Walkthrough: 6 + (−10) = 6 − 10 = −4. |
| q_f2 | Work out (−24) ÷ (−4) − 9. Line 1: = 6 − 9. Line 2: ? | `−3` | `3` Possible: worked out 9 − 6 and kept a plus sign. `15` Possible: added instead of subtracting. `−15` Possible: added 6 and 9 and gave a minus sign. | Hints: start at 6 on the line; move 9 left; you pass 0 after 6 steps. Walkthrough: 6 − 9 = −3. |

## 9. Check slots (session_check, 4 variants each, no hints for a pass)

Slot A, "Add and subtract integers": stage 2, bloom apply, routine, format choose_value (each distractor has a computed error_expression), objective O1, dimension procedural.

| Id | Stem | Key | Distractors | Hints and walkthrough (one line) |
|---|---|---|---|---|
| q_a1 | Work out −7 − (−12). | `5` | `−19` Possible: treated − (−12) as − 12. `−5` Possible: right size, wrong sign. `19` Possible: changed every minus sign to plus. | Hints: what does subtracting a negative do?; it moves right; start at −7 and move 12 right. Walkthrough: −7 − (−12) = −7 + 12 = 5. |
| q_a2 | Work out 8 + (−15). | `−7` | `23` Possible: treated + (−15) as + 15. `7` Possible: right size, wrong sign. `−23` Possible: added the sizes and kept the minus sign. | Hints: adding a negative moves left; start at 8; move 15 left. Walkthrough: 8 + (−15) = 8 − 15 = −7. |
| q_a3 | Work out −9 + 4. | `−5` | `13` Possible: added the sizes and ignored the signs. `5` Possible: right size, wrong sign. `−13` Possible: added the sizes and kept the minus sign. | Hints: start at −9; adding 4 moves right; you stay below 0. Walkthrough: −9 + 4 = −5. |
| q_a4 | Work out −6 − 8. | `−14` | `14` Possible: thought the two minus signs make a plus. `−2` Possible: worked out 8 − 6 and kept the minus sign. `2` Possible: worked out the gap between 6 and 8. | Hints: start at −6; subtracting 8 moves left; you move further below 0. Walkthrough: −6 − 8 = −14. |

Slot B, "Find the first wrong line": stage 4, bloom analyze, non_routine, format step_error_spotting (step_kind expression), objective O3, dimension conceptual. Stem: "Tunde worked out the expression in line 1. Which line has the first error?" In the lesson the question itself is line 1, so the lesson's line number is one more than the "Line" numbers below (q_b1 key = lesson line 3, q_b2 = line 4, q_b3 = line 2, q_b4 = line 3). step_error_spotting has no options, so "No line is wrong" and the per-option hypotheses below are kept here and in the walkthroughs only.

| Id | Stem (question and lines) | Key | Distractors | Hints and walkthrough (one line) |
|---|---|---|---|---|
| q_b1 | Work out −3 × (−5) − 4 × 5. Line 1: = 15 − 4 × 5 / Line 2: = 11 × 5 / Line 3: = 55 | `Line 2` | `Line 1` Possible: thinks (−3) × (−5) is negative. `Line 3` Possible: checked only the last step. `No line is wrong` Possible: did not notice that − was done before ×. | Hints: check the order of operations in each line; which comes first, − or ×?; 4 × 5 must be worked out before subtracting. Walkthrough: 15 − 20 = −5, so line 2 is wrong. |
| q_b2 | Work out 18 ÷ (−3) + 4 × (−2). Line 1: = −6 + 4 × (−2) / Line 2: = −6 + (−8) / Line 3: = 2 | `Line 3` | `Line 1` Possible: thinks 18 ÷ (−3) is positive. `Line 2` Possible: thinks 4 × (−2) is positive. `No line is wrong` Possible: treated + (−8) as + 8. | Hints: test each line; adding a negative moves left; start at −6 and move 8 left. Walkthrough: −6 + (−8) = −14, so line 3 is wrong. |
| q_b3 | Work out −4 − (−9) × 2 + 1. Line 1: = 5 × 2 + 1 / Line 2: = 10 + 1 / Line 3: = 11 | `Line 1` | `Line 2` Possible: checked the arithmetic of each line but not the order. `Line 3` Possible: checked only the last step. `No line is wrong` Possible: did not notice that − was done before ×. | Hints: what must be done before the subtraction?; (−9) × 2 comes first; −4 − (−18). Walkthrough: −4 − (−18) + 1 = −4 + 18 + 1 = 15, so line 1 is wrong. |
| q_b4 | Work out (−20) ÷ 5 − 3 × (−2). Line 1: = −4 − 3 × (−2) / Line 2: = −4 − 6 / Line 3: = −10 | `Line 2` | `Line 1` Possible: thinks (−20) ÷ 5 is positive. `Line 3` Possible: checked only the last step. `No line is wrong` Possible: treated − (−6) as − 6. | Hints: what is 3 × (−2)?; it is −6; subtracting −6 is adding 6. Walkthrough: −4 − (−6) = 2, so line 2 is wrong. |

Slot C, "Mixed operations": stage 5, bloom apply, routine, format expression_equivalence, objective O3 (evidence also bears on O2), dimension procedural.

| Id | Stem | Key | Distractors | Hints and walkthrough (one line) |
|---|---|---|---|---|
| q_c1 | Work out −2 + 3 × (−4). | `−14` | `−4` Possible: worked from left to right, (−2 + 3) × (−4). `10` Possible: took 3 × (−4) as +12. `14` Possible: right size, wrong sign. | Hints: which operation comes first?; 3 × (−4) = −12; then −2 + (−12). Walkthrough: −2 + (−12) = −14. |
| q_c2 | Work out 20 ÷ (−5) − (−6). | `2` | `10` Possible: took 20 ÷ (−5) as +4. `−10` Possible: treated − (−6) as − 6. `−2` Possible: made both sign slips, 4 − 6. | Hints: divide first; 20 ÷ (−5) = −4; then −4 − (−6). Walkthrough: −4 + 6 = 2. |
| q_c3 | Work out (−3) × (−2) − 2 × 5. | `−4` | `20` Possible: worked from left to right, (6 − 2) × 5. `−16` Possible: took (−3) × (−2) as −6. `4` Possible: right size, wrong sign. | Hints: do both multiplications first; (−3) × (−2) = 6; 2 × 5 = 10. Walkthrough: 6 − 10 = −4. |
| q_c4 | Work out −18 ÷ (−3) × 2 + (−7). | `5` | `−4` Possible: multiplied before dividing, −18 ÷ (−6). `−19` Possible: took −18 ÷ (−3) as −6. `19` Possible: treated + (−7) as + 7. | Hints: × and ÷ go from left to right; −18 ÷ (−3) = 6, then 6 × 2 = 12; then 12 + (−7). Walkthrough: 12 − 7 = 5. |

Pass = all three slots right, no hints, confidence captured. Partial (one slot wrong) = one repair for that slot's concept, then an unseen variant. Fail = a different-representation repair per missed concept. loop_cap 2, then probe kc.number_system_classification again: gap found → detour; no gap → park with a reason.

## 10. Repairs (each in a different representation from the scene it repairs)

| Id | Representation | Targets | Idea |
|---|---|---|---|
| rp_concrete_move | concrete_case | sc_move | a lift in a Lagos office block: ground floor is 0; from floor 2, going down 5 floors reaches floor −3 (third basement) |
| rp_numbers_add_neg | numbers_first | sc_add_negative | pattern 7 + 2 = 9, 7 + 1 = 8, 7 + 0 = 7, 7 + (−1) = 6, …, 7 + (−4) = 3; each answer goes down 1 |
| rp_numbers_sub_neg | numbers_first | sc_sub_negative | pattern 5 − 2 = 3, 5 − 1 = 4, 5 − 0 = 5, 5 − (−1) = 6, …, 5 − (−3) = 8; each answer goes up 1 |
| rp_line_mult_one | number_line | sc_mult_one | three jumps of −4 from 0 land on −12 |
| rp_concrete_mult_two | concrete_case | sc_mult_two | a school water tank loses 4 litres each hour (change −4). Three hours ago (time −3) it held 12 litres more: (−3) × (−4) = 12 |
| rp_sub_divide | substitution_test | sc_divide | test −12 ÷ (−3): try 4, since 4 × (−3) = −12 it works; try −4, since (−4) × (−3) = 12 it fails |
| rp_concrete_order | concrete_case | sc_order | you owe ₦2, then take 3 more loans of ₦4: debt is 2 + 12 = ₦14, so −14; doing −2 + 3 first gives "1 lot of −4", which is not what happened |
| rp_walk_worked | symbolic_walkthrough | sc_worked_a | write each step of −5 − 4 × (−3) with its reason: multiply, change − (−12) to + 12, add |

## 11. Retention and transfer (no intervals written; the app schedules them)

| Id | Role, stage, format | Stem | Key | Distractors | Hints and walkthrough (one line) |
|---|---|---|---|---|---|
| q_r1 | retention_check, 2, numeric_answer (typed; options below kept as likely errors) | Work out −11 − (−4). | `−7` | `−15` Possible: treated − (−4) as − 4. `7` Possible: right size, wrong sign. `15` Possible: changed every minus sign to plus. | Hints: subtracting a negative moves right; start at −11; move 4 right. Walkthrough: −11 + 4 = −7. |
| q_r2 | retention_check (new representation: number line), 2, choose_value | On a number line, start at −2 and move 6 steps to the left. Where do you land? | `−8` | `4` Possible: moved right instead of left. `8` Possible: dropped the minus sign of the answer. `−7` Possible: counted the starting mark as the first step. | Hints: left means smaller; this is −2 − 6; count 6 jumps, not 6 marks. Walkthrough: −2 − 6 = −8. |
| q_r3 | transfer_check, 7, choose_value | Frozen fish in a market freezer in Port Harcourt is at −18 °C. It is taken out and warms up by 9 degrees. What is its temperature now? | `−9 °C` | `−27 °C` Possible: subtracted the rise instead of adding it. `27 °C` Possible: ignored the minus sign of the starting temperature. `9 °C` Possible: right size, wrong sign. | Hints: warming up means adding; this is −18 + 9; start at −18 and move 9 right, still below 0. Walkthrough: −18 + 9 = −9. (Changed from Jos at −2 °C, which is not a realistic Jos temperature.) |
| q_r4 | transfer_check, 7, choose_value | A poultry farmer in Enugu writes each day's profit in naira. A loss is written as a negative number. Monday: −200. Tuesday: −150. Wednesday: 500. What is the total for the three days, in naira? | `150` | `−850` Possible: treated every figure as a loss. `850` Possible: ignored all the minus signs. `−150` Possible: right size, wrong sign. | Hints: add the three numbers; −200 + (−150) = −350; then −350 + 500. Walkthrough: total = 150, a profit of ₦150. (Numbers changed so no option needs a thousands comma, which choose_value cannot match.) |

dependency_application: not added; listed as outstanding until a downstream lesson (for example kc.fraction_decimal_operations or the accepted kc.linear_equations_one_var lesson) is linked.

## 12. Misconceptions recorded (all status candidate)

CDG lists none. Author candidates, not in CDG, need human review:

- misc.two_negatives_rule_overused (author candidate, not in CDG, needs human review): applies "two negatives make a positive" to adding, for example −3 + (−5) = 8.
- misc.subtract_negative_as_subtract (author candidate, not in CDG, needs human review): treats − (−b) as − b, for example −7 − (−12) = −19.
- misc.negative_times_negative_negative (author candidate, not in CDG, needs human review): gives a negative answer for a negative times a negative.
- misc.order_left_to_right (author candidate, not in CDG, needs human review): works a mixed expression strictly from left to right.

## 13. Things a human should decide

1. Is the naira balance anchor better than the thermometer for this KC? The gold lesson already uses the thermometer, so money was chosen here for variety.
2. Should comparing and ordering integers be checked in this KC or in kc.number_system_classification?
3. Should powers of negative numbers be added here as a short scene, since learners meet (−3)² early, or stay in kc.indices_laws?

## v1.1 format mapping (replaces the earlier "Contract needs")

| Item | Format | What the validator proves |
|---|---|---|
| q_p1 | choose_option | one key, hypotheses present; the key is a REVIEW item |
| q_f1, q_f2 | expression_equivalence | target shown in stem; key equal to target, distractors not (sympy) |
| q_a1 to q_a4 | choose_value (no unit) | quantities printed in the stem; key equals the calculation; each distractor's error_expression gives its number |
| q_b1 to q_b4 | step_error_spotting (expression) | each line's text matches its expression; the first non-equivalent line is the keyed one |
| q_c1 to q_c4 | expression_equivalence | as for the faded items |
| q_r1 | numeric_answer (typed, tolerance 0) | answer equals the calculation |
| q_r2, q_r3, q_r4 | choose_value (no unit) | as for slot A; q_r2 also carries a number_line visual |

Contract gaps still open: expression_equivalence and step_error_spotting need a non-empty variables list, so these plain-number items declare x though no expression uses it; number_line has no jump-arrow element; step_error_spotting has no "No line is wrong" option and no per-line misconception tag; temperatures in °C cannot be a unit, so q_r3 is unitless with °C in the display only.
