# Plan: kc.fraction_decimal_operations (Operations on fractions & decimals)

Status: DRAFT. Written 2026-12-15 by Claude (Opus 5.5) from PLAN_JOB.md, LESSON_FLOW_SPEC.md, AUTHORING_BRIEF.md, the gold lesson (linear inequalities), the accepted plan for kc.linear_equations_one_var, GLM Academy Teaching Philosophy v1.0 and inventory.json. Contract-neutral: the question formats and the fraction-bar visual used here are not in contract v1 yet (see "Contract needs"). Needs a human read before any status change.

## 1. KC record (from inventory.json)

| Field | Value |
|---|---|
| KC | kc.fraction_decimal_operations, "Operations on fractions & decimals", domain Number & Numeration |
| needs (inventory) | num |
| Prerequisites (AND) | kc.integer_arithmetic. external_prereqs: none |
| Misconceptions in CDG | none listed |
| Exam tags | inventory.json gives none. Left for the human. |
| Alignment | provisional_third_party. No primary syllabus document was read. |
| Downstream KCs (inventory) | kc.percentage_concept, kc.approximation_errors, kc.ratio_proportion_rate, kc.mensuration, kc.mean_ungrouped_data, kc.median_ungrouped, kc.theoretical_probability, kc.algebraic_fractions, kc.midpoint_formula, kc.negative_fractional_indices, kc.number_bases_fractions, kc.units_conversion, kc.recurring_decimals_fractions |

## 2. Scope of this lesson and what is left out

Taught: equivalent fractions and simplifying; adding and subtracting fractions with a common denominator; changing mixed numbers to improper fractions; multiplying fractions ("of" means ×); dividing by a fraction as multiplying by its reciprocal; adding and subtracting decimals by lining up the points; multiplying decimals by counting decimal places; dividing by a decimal by moving the point in both numbers. Signs on fractions follow the integer rules from the prerequisite KC.

Left out, recorded in qa.outstanding_issues (not dropped silently):
1. Converting between fractions and decimals (3/8 = 0.375, 0.45 = 9/20) as a skill in its own right. Only used where a scene needs it. Proposed: a second lesson for this KC, or a KC split.
2. Recurring decimals and complex fractions. These belong to kc.recurring_decimals_fractions.
3. Rounding answers (decimal places, significant figures). Belongs to kc.approximation_errors.
4. Percentages. Belongs to kc.percentage_concept.
5. Finding the lowest common multiple (LCM) as a method. The lesson finds a common denominator by listing multiples. The inventory has no KC for LCM and HCF; a human should decide where they live.
6. Long order-of-operations problems that mix fractions and decimals in one expression.

Session length: this KC holds two families of skill (fractions and decimals), so the lesson has 17 scenes, longer than the gold lesson (12). A human may prefer to split it into two lessons (see section 13).

## 3. Objectives

| Id | Objective | Bloom |
|---|---|---|
| O1 | Add and subtract fractions, including mixed numbers, by first writing them with a common denominator. | apply |
| O2 | Multiply and divide fractions and mixed numbers, and explain why dividing by a fraction is multiplying by its reciprocal. | understand |
| O3 | Add, subtract, multiply and divide decimals, placing the decimal point correctly. | apply |

## 4. Probe (prerequisite_check, 2 questions)

The CDG lists one prerequisite, kc.integer_arithmetic. Both probes isolate it: q_p1 tests adding signed numbers, q_p2 tests the sign rule for multiplying. Both: purpose prerequisite_check, dimension procedural.

| Id | Stage, bloom, format | Stem | Key | Distractors | Hints and walkthrough (one line) |
|---|---|---|---|---|---|
| q_p1 | 2, apply, numeric_choice | Work out −7 + 3. | `−4` | `4` Possible: right size, wrong sign. `−10` Possible: added the sizes and kept the minus sign. `10` Possible: added the sizes and ignored the signs. | Hints: start at −7 on the number line; adding 3 moves right; you stay below 0. Walkthrough: −7 + 3 = −4. |
| q_p2 | 2, apply, numeric_choice | Work out (−3) × (−5). | `15` | `−15` Possible: thinks two negatives give a negative answer. `−8` Possible: added instead of multiplying. `2` Possible: subtracted, −3 − (−5). | Hints: count the negative signs; two negatives give a positive; 3 × 5 = 15. Walkthrough: (−3) × (−5) = 15. |

Detour: kc.integer_arithmetic when either probe is wrong, then back to sc_anchor.

## 5. Hook (optional, predict only, no scored question)

"Bola says 1/2 + 1/3 = 2/5. Predict first: is 2/5 bigger or smaller than 1/2?" Logged, not scored. Resolved in sc_common_den (the next batch): 2/5 is smaller than 1/2, yet adding 1/3 to 1/2 must give more than 1/2, so 2/5 cannot be right. The correct answer is 5/6. Same hook_policy as the gold lesson.

## 6. Anchor and its limits

Anchor: a loaf of bread from the bakery, cut into equal slices. Cut into 4 equal slices, each slice is 1/4 of the loaf, and 3 slices are 3/4. You can only add slices of the same size: halves and thirds must first be cut into sixths.

Visual: requested: fraction_bar (a bar split into equal parts, some shaded, with labels). Not in the v1 registry.

De-anchor (sc_deanchor, after the fraction scenes that use the loaf): bread shows parts of one loaf, between 0 and 1. Fractions can be bigger than 1 (7/3) and negative (−1/2), and dividing by a fraction can give a bigger answer than you started with. A fraction is a number on the number line. Signs on fractions follow the integer rules. Keep the rules (same-size parts to add; × tops and bottoms; ÷ means × the reciprocal), not the bread.

## 7. Scene sequence (one idea per scene, batches of at most 4)

| Batch | Scene | Kind | One idea | Caption (≤25 words) | Visual |
|---|---|---|---|---|---|
| b1 Warm-up and a picture | sc_probe | probe | two warm-up questions | Quick warm-up: two questions on signed numbers. | text_card |
| | sc_hook | hook (optional) | predict: is 2/5 bigger or smaller than 1/2? | Bola says 1/2 + 1/3 = 2/5. Predict first: is 2/5 bigger or smaller than 1/2? | comparison_pair |
| | sc_anchor | anchor | a fraction is equal slices of a loaf | Cut a loaf of bread into 4 equal slices. Each slice is 1/4 of the loaf. Three slices are 3/4. | requested: fraction_bar |
| b2 Fractions | sc_equivalent | concept | equivalent fractions and simplifying | Multiply or divide the top and bottom by the same number: the value stays the same. 1/2 = 2/4 = 3/6, and 6/8 = 3/4. | requested: fraction_bar |
| | sc_common_den | concept | add or subtract only same-size parts (resolves the hook) | Add or subtract only slices of the same size: 1/2 + 1/3 = 3/6 + 2/6 = 5/6. Never add the bottom numbers. | requested: fraction_bar |
| | sc_mixed | concept | mixed number to improper fraction | Change a mixed number to an improper fraction first: 2 1/3 = 6/3 + 1/3 = 7/3. | requested: fraction_bar |
| | sc_multiply | concept | multiply tops, multiply bottoms; "of" means × | Multiply the tops, then multiply the bottoms: 1/2 × 3/4 = 3/8. "Of" means ×, so half of 3/4 is 3/8. | requested: fraction_bar |
| b3 Dividing, then decimals | sc_divide | concept | ÷ a fraction = × its reciprocal | How many quarters are in 3? 3 ÷ 1/4 = 3 × 4 = 12. To divide by a fraction, multiply by its reciprocal. | requested: fraction_bar |
| | sc_deanchor | deanchor | where the bread picture stops being true | Bread shows parts of one loaf. Fractions can be bigger than 1, like 7/3, or negative, like −1/2. Signs follow integer rules. | number_line |
| | sc_dec_add | concept | line up the points to add or subtract | Line up the decimal points, then add or subtract: 4.5 + 0.38 = 4.50 + 0.38 = 4.88. | symbolic_steps |
| | sc_dec_multiply | concept | count decimal places to multiply | Multiply without the points, then count places: 3 × 4 = 12, and 1 + 2 = 3 places, so 0.3 × 0.04 = 0.012. | symbolic_steps |
| b4 Decimals and examples | sc_dec_divide | concept | move the point in both numbers to divide | Move the point equally in both numbers until you divide by a whole number: 1.2 ÷ 0.03 = 120 ÷ 3 = 40. | symbolic_steps |
| | sc_worked_a | worked | −1 1/3 ÷ 2/9 = −4/3 × 9/2 = −6 (links to probe q_p2: one negative sign gives a negative answer) | Work out −1 1/3 ÷ 2/9. Write −4/3, then multiply by the reciprocal: −4/3 × 9/2 = −36/6 = −6. | symbolic_steps |
| | sc_worked_b | worked | 0.24 ÷ 0.4 + 1.5 = 2.4 ÷ 4 + 1.5 = 0.6 + 1.5 = 2.1 | Work out 0.24 ÷ 0.4 + 1.5. First 0.24 ÷ 0.4 = 2.4 ÷ 4 = 0.6. Then 0.6 + 1.5 = 2.1. | symbolic_steps |
| | sc_faded | faded | learner chooses the last line (q_f1, q_f2) | Your turn: choose the last line. | symbolic_steps |
| b5 Check | sc_check | check | four slots, no hints for it to count | Four questions. The check counts if you use no hints. | text_card |
| | sc_summary | summary | five retrieval lines | Checked today. Remember: same-size parts to add, multiply by the reciprocal to divide, and watch the decimal point. | text_card |

Summary lines: same bottom number before adding or subtracting; mixed numbers become improper fractions first; × tops and × bottoms; ÷ a fraction means × its reciprocal; line up points to add, count places to multiply, make the divisor whole to divide.

## 8. Faded examples (guided_practice, hints allowed)

Both: stage 4, apply, format numeric_choice (proposed), dimension procedural. The learner sees the lines and chooses the last one.

| Id | Lines shown | Key | Distractors | Hints and walkthrough (one line) |
|---|---|---|---|---|
| q_f1 | Work out 3/4 − 1/6. Line 1: = 9/12 − 2/12. Line 2: ? (objective O1) | `7/12` | `11/12` Possible: added the tops instead of subtracting. `7/24` Possible: added the bottom numbers. `7/144` Possible: multiplied the bottom numbers. | Hints: the slices are now the same size; the bottom number stays 12; take 2 twelfths from 9 twelfths. Walkthrough: 9/12 − 2/12 = 7/12. |
| q_f2 | Work out 0.6 × 0.07. Line 1: 6 × 7 = 42. Line 2: 1 + 2 = 3 decimal places. Line 3: ? (objective O3) | `0.042` | `0.42` Possible: used 2 decimal places, from the longer number only. `4.2` Possible: used 1 decimal place, from the first number only. `0.0042` Possible: used one decimal place too many. | Hints: the answer needs 3 digits after the point; write 42 with 3 places; put a 0 in front. Walkthrough: 0.042. |

## 9. Check slots (session_check, 4 variants each, no hints for a pass)

Slot A, "Add or subtract fractions": stage 4, bloom apply, routine, format numeric_choice (proposed, fraction options), objective O1, dimension procedural.

| Id | Stem | Key | Distractors | Hints and walkthrough (one line) |
|---|---|---|---|---|
| q_a1 | Work out 2/3 + 1/4. | `11/12` | `3/7` Possible: added the tops and added the bottoms. `3/12` Possible: changed the bottoms to 12 but did not change the tops. `2/12` Possible: multiplied instead of adding. | Hints: find a bottom number that 3 and 4 both go into; 12; 2/3 = 8/12 and 1/4 = 3/12. Walkthrough: 8/12 + 3/12 = 11/12. |
| q_a2 | Work out 5/6 − 1/4. | `7/12` | `4/2` Possible: subtracted the tops and subtracted the bottoms. `4/12` Possible: changed the bottoms to 12 but did not change the tops. `13/12` Possible: added instead of subtracting. | Hints: 6 and 4 both go into 12; 5/6 = 10/12 and 1/4 = 3/12; subtract the tops. Walkthrough: 10/12 − 3/12 = 7/12. |
| q_a3 | Work out 3/5 + 1/3. | `14/15` | `4/8` Possible: added the tops and added the bottoms. `4/15` Possible: changed the bottoms to 15 but did not change the tops. `3/15` Possible: multiplied instead of adding. | Hints: 5 and 3 both go into 15; 3/5 = 9/15 and 1/3 = 5/15; add the tops. Walkthrough: 9/15 + 5/15 = 14/15. |
| q_a4 | Work out 7/8 − 1/2. | `3/8` | `6/6` Possible: subtracted the tops and subtracted the bottoms. `6/8` Possible: changed the bottom of 1/2 to 8 but did not change its top. `11/8` Possible: added instead of subtracting. | Hints: 2 goes into 8; 1/2 = 4/8; subtract the tops. Walkthrough: 7/8 − 4/8 = 3/8. |

Slot B, "Multiply or divide with mixed numbers": stage 5, bloom apply, routine, format numeric_choice (proposed), objective O2, dimension procedural.

| Id | Stem | Key | Distractors | Hints and walkthrough (one line) |
|---|---|---|---|---|
| q_b1 | Work out 1 1/2 ÷ 3/4. | `2` | `9/8` Possible: multiplied without turning 3/4 upside down. `1/2` Possible: turned the first fraction upside down instead of the second. `1 2/3` Possible: divided only the fraction part and kept the 1. | Hints: change 1 1/2 to an improper fraction; 3/2; multiply by 4/3. Walkthrough: 3/2 × 4/3 = 12/6 = 2. |
| q_b2 | Work out 2 1/3 × 3/7. | `1` | `2 1/7` Possible: multiplied only the fraction part and kept the 2. `49/9` Possible: turned 3/7 upside down as if dividing. `1/7` Possible: left out the whole number 2. | Hints: change 2 1/3 first; 7/3; multiply tops and bottoms. Walkthrough: 7/3 × 3/7 = 21/21 = 1. |
| q_b3 | Work out 3/5 ÷ 2 1/4. | `4/15` | `27/20` Possible: multiplied without turning 9/4 upside down. `15/4` Possible: turned the first fraction upside down instead of the second. `3/10` Possible: divided by 2 only and left out the 1/4. | Hints: change 2 1/4 first; 9/4; multiply by 4/9. Walkthrough: 3/5 × 4/9 = 12/45 = 4/15. |
| q_b4 | Work out 1 1/3 × 2 1/4. | `3` | `2 1/12` Possible: multiplied the whole numbers and the fraction parts separately. `16/27` Possible: turned 9/4 upside down as if dividing. `3 7/12` Possible: added instead of multiplying. | Hints: change both mixed numbers first; 4/3 and 9/4; multiply tops and bottoms. Walkthrough: 4/3 × 9/4 = 36/12 = 3. |

Slot C, "Decimal operations": stage 2, bloom apply, routine, format numeric_choice (proposed), objective O3, dimension procedural.

| Id | Stem | Key | Distractors | Hints and walkthrough (one line) |
|---|---|---|---|---|
| q_c1 | Work out 0.6 × 0.04. | `0.024` | `0.24` Possible: used 2 decimal places, from the longer number only. `2.4` Possible: used 1 decimal place, from the first number only. `0.0024` Possible: used one decimal place too many. | Hints: 6 × 4 = 24; count the places: 1 + 2; 3 places. Walkthrough: 0.024. |
| q_c2 | Work out 1.5 ÷ 0.05. | `30` | `3` Possible: moved the point two places in 0.05 but one place in 1.5. `0.3` Possible: changed 0.05 to 5 but left 1.5 as it was. `300` Possible: moved the point three places in 1.5. | Hints: make 0.05 a whole number; move both points two places; 150 ÷ 5. Walkthrough: 150 ÷ 5 = 30. |
| q_c3 | Work out 3.7 + 0.45. | `4.15` | `0.82` Possible: lined up the last digits instead of the points. `82` Possible: ignored the decimal points. `3.52` Possible: added the digits after the points as whole numbers, 7 + 45. | Hints: line up the points; write 3.70; add 3.70 + 0.45. Walkthrough: 3.70 + 0.45 = 4.15. |
| q_c4 | Work out 2.4 ÷ 0.6. | `4` | `0.4` Possible: changed 0.6 to 6 but left 2.4 as it was. `40` Possible: moved the point two places in 2.4 but one place in 0.6. `1.44` Possible: multiplied instead of dividing. | Hints: make 0.6 a whole number; move both points one place; 24 ÷ 6. Walkthrough: 24 ÷ 6 = 4. |

Slot D, "Find the first wrong line": stage 4, bloom analyze, non_routine, format error_spotting (needs a numeric-expression variant, see Contract needs), objectives O1, O2, O3, dimension conceptual. Stem pattern: "Chioma worked out the question below. Which line is the first wrong one?" Options: Line 1, Line 2, Line 3, No line is wrong.

| Id | Stem (question and lines) | Key | Distractors | Hints and walkthrough (one line) |
|---|---|---|---|---|
| q_d1 | Work out 1 1/4 ÷ 5/8. Line 1: = 5/4 ÷ 5/8 / Line 2: = 4/5 × 5/8 / Line 3: = 1/2 | `Line 2` | `Line 1` Possible: thinks 1 1/4 is not 5/4. `Line 3` Possible: checked only the last step. `No line is wrong` Possible: did not notice which fraction was turned upside down. | Hints: which fraction should be turned upside down?; the one you divide by; 5/8 becomes 8/5. Walkthrough: 5/4 × 8/5 = 2, so line 2 is wrong. |
| q_d2 | Work out 1 1/2 + 2/3. Line 1: = 3/2 + 2/3 / Line 2: = 9/6 + 4/6 / Line 3: = 13/12 | `Line 3` | `Line 1` Possible: thinks 1 1/2 is not 3/2. `Line 2` Possible: thinks the tops should not change. `No line is wrong` Possible: added the bottom numbers too. | Hints: check each line; when the bottoms match, which numbers are added?; the bottom stays 6. Walkthrough: 9/6 + 4/6 = 13/6, so line 3 is wrong. |
| q_d3 | Work out 0.4 × 0.06 + 1.2. Line 1: = 0.24 + 1.2 / Line 2: = 0.24 + 1.20 / Line 3: = 1.44 | `Line 1` | `Line 2` Possible: thinks writing 1.2 as 1.20 changes its value. `Line 3` Possible: checked only the last step. `No line is wrong` Possible: used 2 decimal places, from the longer number only. | Hints: count the decimal places in 0.4 × 0.06; 1 + 2 = 3; 4 × 6 = 24 with 3 places. Walkthrough: 0.024 + 1.2 = 1.224, so line 1 is wrong. |
| q_d4 | Work out 2/3 × 1 1/2 + 1/4. Line 1: = 2/3 × 3/2 + 1/4 / Line 2: = 1 + 1/4 / Line 3: = 2/5 | `Line 3` | `Line 1` Possible: thinks 1 1/2 is not 3/2. `Line 2` Possible: thinks 2/3 × 3/2 is not 1. `No line is wrong` Possible: wrote 1 as 1/1, then added the tops and added the bottoms. | Hints: what is 1 + 1/4?; one whole and one quarter; 5/4. Walkthrough: 1 + 1/4 = 5/4, so line 3 is wrong. |

Pass = all four slots right, no hints, confidence captured. Partial (one slot wrong) = one repair for that slot's concept, then an unseen variant. Fail = a different-representation repair per missed concept. loop_cap 2, then probe kc.integer_arithmetic again: gap found → detour; no gap → park with a reason.

## 10. Repairs (each in a different representation from the scene it repairs)

| Id | Representation | Targets | Idea |
|---|---|---|---|
| rp_line_equivalent | number_line | sc_equivalent | split 0 to 1 into halves, quarters and sixths; 1/2, 2/4 and 3/6 land on the same point |
| rp_concrete_common_den | concrete_case | sc_common_den | of ₦600: 1/2 is ₦300 and 1/3 is ₦200, together ₦500, which is 5/6 of ₦600; 2/5 of ₦600 is only ₦240 |
| rp_walk_mixed | symbolic_walkthrough | sc_mixed | 2 1/3 = 2 + 1/3 = 6/3 + 1/3 = 7/3, and back again: 7 ÷ 3 = 2 remainder 1 |
| rp_concrete_multiply | concrete_case | sc_multiply | 3/4 of ₦800 is ₦600; half of that is ₦300; and 3/8 of ₦800 is also ₦300 |
| rp_numbers_divide | numbers_first | sc_divide | 6 ÷ 2 = 3 and 6 × 1/2 = 3; 6 ÷ 3 = 2 and 6 × 1/3 = 2; so dividing by 1/4 is multiplying by 4 |
| rp_sub_divide | substitution_test | sc_divide | check 3 ÷ 1/4 = 12 by multiplying back: 12 × 1/4 = 3 |
| rp_concrete_dec_add | concrete_case | sc_dec_add | ₦4.50 + ₦0.38: naira with naira (4 + 0), kobo with kobo (50 + 38), so ₦4.88 |
| rp_walk_dec_mult | symbolic_walkthrough | sc_dec_multiply | 0.3 × 0.04 = 3/10 × 4/100 = 12/1000 = 0.012 |
| rp_concrete_dec_div | concrete_case | sc_dec_divide | ₦1.20 is 120 kobo and ₦0.03 is 3 kobo; how many 3-kobo lots are in 120 kobo? 40 |

## 11. Retention and transfer (no intervals written; the app schedules them)

| Id | Role, stage, format | Stem | Key | Distractors | Hints and walkthrough (one line) |
|---|---|---|---|---|---|
| q_r1 | retention_check, 4, numeric_choice | Work out 3/4 + 2/5. | `23/20` | `5/9` Possible: added the tops and added the bottoms. `5/20` Possible: changed the bottoms to 20 but did not change the tops. `6/20` Possible: multiplied instead of adding. | Hints: 4 and 5 both go into 20; 15/20 and 8/20; add the tops. Walkthrough: 15/20 + 8/20 = 23/20 = 1 3/20. |
| q_r2 | retention_check (new representation: fraction bar), 4, numeric_choice | A bar is split into 4 equal parts and 3 parts are shaded. Half of the shaded part is coloured red. What fraction of the whole bar is red? | `3/8` | `1/4` Possible: took 1/2 away from 3/4. `6/4` Possible: doubled instead of halving. `4/6` Possible: added the tops and added the bottoms of 1/2 and 3/4. | Hints: "half of" means × 1/2; 1/2 × 3/4; multiply tops and bottoms. Walkthrough: 1/2 × 3/4 = 3/8. |
| q_r3 | transfer_check, 7, numeric_choice | Mama Tolu has 7 1/2 kg of garri. She packs it into bags of 3/4 kg each. How many bags does she fill? | `10` | `45/8` Possible: multiplied without turning 3/4 upside down. `7 2/3` Possible: divided only the fraction part and kept the 7. `1/10` Possible: turned the first fraction upside down instead of the second. | Hints: how many 3/4 are in 7 1/2? This is a division; 15/2 ÷ 3/4. Walkthrough: 15/2 × 4/3 = 60/6 = 10 bags. |
| q_r4 | transfer_check, 7, numeric_choice | Petrol costs ₦950.50 per litre. Emeka buys 2.4 litres. How much does he pay? | `₦2,281.20` | `₦22,812.00` Possible: counted one decimal place too few. `₦228.12` Possible: counted one decimal place too many. `₦952.90` Possible: added instead of multiplying. | Hints: this is a multiplication; 95050 × 24 = 2281200; count 2 + 1 = 3 places. Walkthrough: 950.50 × 2.4 = 2281.200, so ₦2,281.20. |

dependency_application: not added; listed as outstanding until a downstream lesson (for example kc.percentage_concept) exists.

## 12. Misconceptions recorded (all status candidate)

CDG lists none. Author candidates, not in CDG, need human review:

- misc.add_tops_and_bottoms (author candidate, not in CDG, needs human review): adds the numerators and adds the denominators, for example 1/2 + 1/3 = 2/5.
- misc.decimal_places_from_one_factor (author candidate, not in CDG, needs human review): places the decimal point in a product using the places of one number only, for example 0.6 × 0.04 = 0.24.
- misc.reciprocal_of_wrong_fraction (author candidate, not in CDG, needs human review): turns the first fraction upside down, or neither, when dividing.

## 13. Things a human should decide

1. Should this KC be one lesson (17 scenes, as planned) or two (fractions; decimals)? Two would keep each session near the gold lesson's length.
2. Where do LCM and HCF live in the CDG? This lesson needs a common denominator but no KC teaches LCM.
3. Should fraction ↔ decimal conversion get its own lesson inside this KC?
4. Is the loaf of bread a good anchor, or is a tuber of yam or a bag of rice more familiar for the target learners?

## Contract needs

- Question format numeric_choice with exact fraction, mixed-number and decimal options (and money options such as ₦2,281.20). Not in v1; v1 choose_solution needs a linear relation with x.
- error_spotting for lines of arithmetic with fractions and decimals, with a "No line is wrong" option. v1 error_spotting is built for linear-equation lines.
- Visual: requested: fraction_bar (bar split into equal parts, shaded parts, labels, regrouping halves and thirds into sixths).
- symbolic_steps must be able to show column layout with aligned decimal points (sc_dec_add). If it cannot: requested: column_arithmetic.
- number_line must accept fraction points with labels (rp_line_equivalent, sc_deanchor).
