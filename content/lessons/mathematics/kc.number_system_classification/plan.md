# Plan: kc.number_system_classification (Types of numbers & classification)

Status: DRAFT. First written 2026-12-15 (contract-neutral). Revised 2026-12-16 for contract quira.lesson.v1.1 by Claude (authoring model). The lesson is built by `build_lesson.py` from this plan; `checks.py` recomputes every key and distractor written here. Needs a human read before any status change.

## 1. KC record

| Field | Value |
|---|---|
| KC | kc.number_system_classification, "Types of numbers & classification", domain Number & Numeration, task model tm.classify_numbers, method membership rules natural to real |
| needs | classify |
| Prerequisites | none (entry KC, leaf). Direct downstream: kc.integer_arithmetic (20 high-priority KCs depend on this KC through the CDG). |
| Misconceptions in CDG | none listed ("-"). Three author candidates in section 12. |
| Exam priority | medium (score 3.4, rank 73; JAMB 1 secondary item of 176, WAEC 0 of 32). Raised from low by rule D1. |
| Exam tags used | JAMB, WAEC (provisional; the CDG coverage matrix lists integers and rational numbers under WAEC). |
| Alignment | provisional_third_party. No primary syllabus document was read. |

## 2. Scope

Taught: natural (counting) numbers, whole numbers, integers, rational numbers, irrational numbers, real numbers; how they sit inside each other; rational and irrational share no member; decide the family from the value, not the look (√16 = 4, 22/7 is not π, a repeating decimal is rational); write a decimal that ends as a/b; list every family a number belongs to.

Convention: natural numbers = {1, 2, 3, …}, whole numbers = {0, 1, 2, …}. A human must confirm (sc_whole, q_b2, q_c4, q_r3 depend on it).

Left out, recorded in qa.outstanding_issues: repeating decimal to fraction (kc.recurring_decimals_fractions); primes, factors, multiples, HCF, LCM (no CDG KC); set notation (kc.sets_operations); proofs of irrationality; even and odd numbers; numbers that are not real.

## 3. Objectives

| Id | Objective | Bloom |
|---|---|---|
| O1 | Describe each family and explain how the families sit inside each other, with rational and irrational sharing no member. | understand |
| O2 | Decide rational or irrational by working out the value first; show a decimal that ends is rational by writing it as a/b. | apply |
| O3 | List every family that a given number belongs to. | apply |

## 4. Probe (prerequisite_check; entry KC, so pre-secondary number sense)

| Id | Stage, bloom, format | Stem | Key | Distractors | Hints and walkthrough |
|---|---|---|---|---|---|
| q_p1 | 1, remember, expression_equivalence | Write 3/4 as a decimal. | `0.75` | `0.34` Possible: wrote top and bottom side by side after the point. `3.4` Possible: read the fraction bar as a point. `0.25` Possible: found 1 − 3/4. | 3/4 = 3 ÷ 4; ₦1 in quarters; 25 kobo each. |
| q_p2 | 2, apply, order_steps (with options) | Put 0.3, 0.25 and 0.4 in order, from smallest to largest. | `0.25, 0.3, 0.4` | `0.3, 0.4, 0.25` Possible: compared digits after the point as whole numbers. `0.4, 0.3, 0.25` Possible: largest to smallest. `0.25, 0.4, 0.3` Possible: whole-number comparison, reversed. | two decimal places; 0.30, 0.25, 0.40. |

No prereq_detour (no CDG prerequisite). A wrong probe is logged and the lesson continues. Proposed: a pre-secondary refresher KC.

## 5. Hook (optional, predict only)

"One harmattan morning in Jos the thermometer reads −2 °C. Is −2 a whole number?" Reveal: no; explained in sc_whole (no negatives) and sc_integers (−2 is an integer).

## 6. Anchor and its limits

Anchor: places inside places (Nsukka in Enugu State in Nigeria; Enugu State and Anambra State share no town). Visual: process_flow with "is inside" edges (stand-in for a nested_regions template).
De-anchor (sc_deanchor): a map places a town by where it is drawn; a number is placed by its value, not its look (√9 = 3; 22/7 is close to π but rational). Keep the rule: value first, then test each family.

## 7. Scenes (4 batches of 4; one idea each)

| Batch | Scene | Kind | Caption | Visual |
|---|---|---|---|---|
| b1 | sc_probe | probe | Quick warm-up: two questions on fractions and decimals. | text_card |
| b1 | sc_hook | hook | Predict first: is −2 a whole number? | text_card |
| b1 | sc_anchor | anchor | Nsukka is in Enugu State, and Enugu State is in Nigeria. So anyone in Nsukka is in Nigeria. | process_flow |
| b1 | sc_whole | concept | Counting (natural) numbers: 1, 2, 3, … Whole numbers: 0, 1, 2, 3, … the counting numbers with 0 added. | number_line |
| b2 | sc_integers | concept | Integers: …, −2, −1, 0, 1, 2, … the whole numbers and their negatives. −2 is an integer. | number_line |
| b2 | sc_rational | concept | Rational number: can be written as a/b, with a and b integers and b ≠ 0. Examples: 3/4, and −5 = −5/1. | symbolic_steps |
| b2 | sc_decimals | concept | A decimal that ends, or repeats forever, is rational: 0.75 = 3/4 and 0.333… = 1/3. | symbolic_steps |
| b2 | sc_irrational | concept | Irrational number: cannot be written as a/b. Its decimal never ends and never repeats: √2 = 1.41421…, π = 3.14159… | text_card |
| b3 | sc_roots | concept | A root sign alone does not make a number irrational. √16 = 4, which is rational. √15 is irrational. | comparison_pair |
| b3 | sc_real | concept | Real numbers: all rational and all irrational numbers together. Every point on the number line is a real number. | process_flow |
| b3 | sc_deanchor | deanchor | A town is placed by a map. A number is placed by its value, not its look: √9 = 3, and 22/7 is not π. | text_card |
| b3 | sc_worked | worked | Classify 2.6. It equals 26/10 = 13/5, so it is rational and real, but not an integer. | symbolic_steps |
| b4 | sc_worked_b | worked | Classify −√49. Since √49 = 7, −√49 = −7. So it is an integer, rational and real. | symbolic_steps |
| b4 | sc_faded | faded | Your turn: choose the last line. | symbolic_steps |
| b4 | sc_check | check | Four questions. The check counts if you use no hints. | text_card |
| b4 | sc_summary | summary | Checked today. Remember: work out the value first, then test each family. | text_card |

Change from the 2026-12-15 plan: counting and whole numbers share one scene (the counting numbers are already known; the new idea is "whole numbers add 0"), so the lesson fits 4 batches. sc_worked links to probe q_p1 (fraction and decimal, the other way round).

## 8. Faded examples (guided_practice, choose_option)

| Id | Lines shown | Key | Distractors | Hints and walkthrough |
|---|---|---|---|---|
| q_f1 | √64 / 8 × 8 = 64, so √64 = 8 / 8 is a counting number / So √64 belongs to: ? | `natural, whole, integer, rational, real` | `irrational, real` Possible: decided from the root sign alone. `natural` Possible: thinks a number belongs to one family only. `natural, whole, integer` Possible: thinks rational and real do not include counting numbers. | a counting number is in every bigger family; 8 = 8/1. |
| q_f2 | −0.4 / −0.4 = −4/10 = −2/5 / −2 and 5 are integers and 5 ≠ 0 / So −0.4 belongs to: ? | `rational, real` | `integer, rational, real` Possible: treated every negative number as an integer. `rational` Possible: thinks rational numbers are not real. `irrational, real` Possible: thinks a negative decimal is irrational. | between −1 and 0; a/b; rational is real. |

## 9. Check slots (session_check, 4 variants each, no hints for a pass)

Slot A "Spot the irrational number": stage 1, remember, routine, choose_option, O2. In the lesson the options follow the order the numbers are listed in the stem.

| Id | Stem (options) | Key | Distractors | Hints and walkthrough |
|---|---|---|---|---|
| q_a1 | Which of these numbers is irrational? √7, √36, 0.777…, 3.142 | `√7` | `√36` Possible: root sign means irrational. `0.777…` Possible: never-ending means irrational, though it repeats. `3.142` Possible: rounded value taken as the number. | √36 = 6; 0.777… = 7/9; 3.142 ends. |
| q_a2 | Which of these numbers is irrational? √20, √81, 0.2323…, 22/7 | `√20` | `√81` Possible: root sign. `0.2323…` Possible: repeating taken as irrational. `22/7` Possible: took 22/7 to be π. | √81 = 9; 22/7 is a/b. |
| q_a3 | Which of these numbers is irrational? π, √100, 0.666…, 1.414 | `π` | `√100` Possible: root sign. `0.666…` Possible: repeating. `1.414` Possible: rounded value of √2. | √100 = 10; 0.666… = 2/3. |
| q_a4 | Which of these numbers is irrational? √30, √49, 0.1818…, 7/3 | `√30` | `√49` Possible: root sign. `0.1818…` Possible: repeating. `7/3` Possible: uneven fraction taken as irrational. | √49 = 7; 7/3 is a/b. |

Slot B "Every family it belongs to": stage 2, apply, routine, choose_option, O3.

| Id | Stem | Key | Distractors | Hints and walkthrough |
|---|---|---|---|---|
| q_b1 | Which list gives every family that −4 belongs to? | `integer, rational, real` | `integer` Possible: one family only. `natural, whole, integer, rational, real` Possible: ignored the minus sign. `integer, irrational, real` Possible: took irrational to mean negative. | whole numbers stop at 0; −4 = −4/1. |
| q_b2 | Which list gives every family that 0 belongs to? | `whole, integer, rational, real` | `natural, whole, integer, rational, real` Possible: counting starts at 0. `whole` Possible: one family only. `integer, rational, real` Possible: 0 is not whole. | counting starts at 1; 0 = 0/1. |
| q_b3 | Which list gives every family that 5/8 belongs to? | `rational, real` | `rational` Possible: rational is not real. `irrational, real` Possible: a non-whole fraction is irrational. `integer, rational, real` Possible: a/b with integers is an integer. | 5/8 = 0.625. |
| q_b4 | Which list gives every family that √11 belongs to? | `irrational, real` | `irrational` Possible: irrational is not real. `rational, real` Possible: took 3.3166 to be √11 exactly. `rational, irrational, real` Possible: both at once. | 9 < 11 < 16. |

Slot C "Which statement is false": stage 3, analyze, non_routine, choose_option, O1. Stem: "Amaka wrote four statements. Exactly one is false. Which one?" Options Statement 1 to 4 in order. Key positions vary (4, 2, 3, 1).

| Id | Stem (statements) | Key | Distractors | Hints and walkthrough |
|---|---|---|---|---|
| q_c1 | 1) 9 is a natural number. 2) 0 is a whole number. 3) −6 is an integer. 4) √49 is irrational. | `Statement 4` | `Statement 1` Possible: unsure natural means counting. `Statement 2` Possible: 0 not whole. `Statement 3` Possible: negatives not integers. | √49 = 7, rational. |
| q_c2 | 1) −3 is an integer. 2) 22/7 is irrational. 3) 0.5 is rational. 4) √3 is real. | `Statement 2` | `Statement 1` Possible: negatives not integers. `Statement 3` Possible: a decimal cannot be rational. `Statement 4` Possible: irrational not real. | 22/7 is a/b. |
| q_c3 | 1) 1.25 is rational. 2) √5 is irrational. 3) −8 is a whole number. 4) 0 is an integer. | `Statement 3` | `Statement 1` Possible: a decimal cannot be rational. `Statement 2` Possible: any root is rational. `Statement 4` Possible: 0 is not an integer. | whole numbers have no negatives. |
| q_c4 | 1) 0 is a natural number. 2) 0.444… is rational. 3) √2 is real. 4) 7 is an integer. | `Statement 1` | `Statement 2` Possible: repeating taken as irrational. `Statement 3` Possible: irrational not real. `Statement 4` Possible: integers must be negative. | counting starts at 1. |

Slot D "Show a decimal is rational" (new for v1.1): stage 4, apply, routine, expression_equivalence (the validator proves the value), O2. build_lesson.py checks lowest terms.

| Id | Stem | Key | Distractors | Hints and walkthrough |
|---|---|---|---|---|
| q_d1 | Write 0.35 as a fraction in its lowest terms. | `7/20` | `35/10` Possible: used 10 for two decimal places. `20/7` Possible: upside down. `3/5` Possible: first digit over second digit. | 35/100, ÷ 5. |
| q_d2 | Write −1.25 as a fraction in its lowest terms. | `−5/4` | `5/4` Possible: dropped the minus sign. `−1/25` Possible: digits before the point over digits after. `−125/10` Possible: used 10 for two decimal places. | −125/100, ÷ 25. |
| q_d3 | Write 0.08 as a fraction in its lowest terms. | `2/25` | `8/10` Possible: ignored the zero, used tenths. `8/1000` Possible: used 1000 for two places. `25/2` Possible: upside down. | 8/100, ÷ 4. |
| q_d4 | Write −0.45 as a fraction in its lowest terms. | `−9/20` | `−45/10` Possible: used 10 for two places. `9/20` Possible: dropped the minus sign. `−4/5` Possible: first digit over second digit. | −45/100, ÷ 5. |

Pass = all four slots right, no hints, confidence captured; slot C is the non-routine slot. Partial = one repair for that slot's concept, then an unseen variant. Fail = a different-representation repair per missed concept. loop_cap 2, then park with a reason (no CDG prerequisite to probe).

## 10. Repairs (each a different representation from its scene)

| Id | Representation | Targets | Visual | Idea |
|---|---|---|---|---|
| rp_concrete_whole | concrete_case | sc_whole | text_card | counting mangoes; an empty basket holds 0, a whole number but not a counting number |
| rp_numbers_integers | numbers_first | sc_integers | symbolic_steps | 3 − 5 has no whole-number answer; −2 is needed |
| rp_line_rational | number_line | sc_rational | number_line | quarters between 0 and 1; −5 = −5/1 on the line |
| rp_numbers_decimals | numbers_first | sc_decimals | table | long division: 1 ÷ 3 remainder 1 returns, so 3s repeat; 3 ÷ 4 stops |
| rp_sub_irrational | substitution_test | sc_irrational | symbolic_steps | (7/5)² = 1.96, (141/100)² = 1.9881, (3/2)² = 2.25; none is 2 |
| rp_sub_roots | substitution_test | sc_roots | table | perfect squares 1 to 36; 16 is one, 15 is not |
| rp_line_real | number_line | sc_real | number_line | −2, 3/4, √2, π all points on one line |
| rp_contrast_worked | contrast_examples | sc_worked | table | 2.6 against 26 and −2.6 |
| rp_walk_worked | symbolic_walkthrough | sc_worked_b | table | −7 tested against each family in turn |

## 11. Retention and transfer (the app schedules them)

| Id | Role, stage, format | Stem | Key | Distractors | Hints and walkthrough |
|---|---|---|---|---|---|
| q_r1 | retention_check, 1, choose_option | Which of these numbers is irrational? √45, √121, 0.0909…, 2.236 | `√45` | `√121` Possible: root sign. `0.0909…` Possible: repeating. `2.236` Possible: rounded value of √5. | √121 = 11. |
| q_r2 | retention_check (reverse question), 6, choose_option | Which number is rational but not an integer? | `−1.5` | `−9` Possible: negatives not integers. `√25` Possible: did not work out √25 = 5. `√6` Possible: a calculator decimal taken as rational. | −1.5 = −3/2. |
| q_r3 | transfer_check, 7, choose_option | A danfo bus in Lagos stops at a bus stop. Which is the smallest family that holds every possible number of passengers on the bus? | `whole numbers` | `natural numbers` Possible: forgot an empty bus. `integers` Possible: allowed negative counts. `rational numbers` Possible: allowed part of a person. | counts 0, 1, 2, … |
| q_r4 | transfer_check, 7, choose_option | A trader's notebook shows a balance of −₦2,500, because the trader owes ₦2,500. Which list gives every family that −2,500 belongs to? | `integer, rational, real` | `natural, whole, integer, rational, real` Possible: ignored the minus sign. `integer` Possible: one family only. `whole, integer, rational, real` Possible: no decimal part taken as whole. | −2,500 = −2,500/1. |

No dependency_application item until the kc.integer_arithmetic lesson exists.

## 12. Misconceptions (all candidate; CDG lists none)

- misc.root_sign_means_irrational: any number with a root sign is irrational, even √36 = 6.
- misc.endless_decimal_means_irrational: a repeating decimal such as 0.777… is irrational because it never ends.
- misc.one_family_only: each number belongs to one family only.

## 13. Outstanding issues and human decisions

1. Natural-number convention ({1, 2, 3, …} used here).
2. Where primes, factors, multiples, HCF and LCM live in the CDG.
3. Is the Nsukka / Enugu State anchor familiar enough outside the South East?
4. A pre-secondary refresher KC for the probe detour.
5. 22/7 versus π wording against calculation lessons that say "take π = 22/7".
6. Exam tags and alignment are provisional.

## Contract needs (v1.1)

- No classify format: 18 of 24 questions are choose_option (REVIEW lines). A membership format (a number plus a family list, checked by an exact-number model) would let the validator prove them.
- expression_equivalence cannot require lowest terms for numbers (only `require_form: factorised`).
- Visual: a nested_regions template; process_flow is a stand-in.
- number_line points at irrational values need an approximate position with an exact label.
- prereq_detour cannot point to a non-CDG refresher for entry KCs.
