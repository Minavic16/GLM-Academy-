# Plan: kc.algebraic_expressions (Algebraic expressions & substitution)

Status: DRAFT, contract quira.lesson.v1.1. Rewritten 2026-12-16 from the 2026-12-15 contract-neutral plan (same numbers and distractors, now mapped to v1.1 formats). Every key and distractor is re-proved by `validate_lesson.py` (sympy for expressions and steps, exact arithmetic for values) and by asserts in `build_lesson.py`. A human must read this plan and the lesson before any status change.

Notation: x² means x × x. Bloom spelling follows the schema ("analyze").

## 1. KC record

| Field | Value |
|---|---|
| KC | kc.algebraic_expressions, "Algebraic expressions & subst.", Algebra |
| Prerequisite (AND) | kc.integer_arithmetic |
| CDG misconception | misc.binomial_expansion_freshman (accepted): (a + b)² written as a² + b² |
| Priority | medium (3.4), raised because 12 high-priority KCs depend on it |
| Coverage matrix | "Algebraic expressions & substitution", W, covered. JAMB evidence: 1 secondary item of 176 |
| Alignment | provisional_third_party. No JAMB or WAEC primary document read |

## 2. Scope

Taught: terms, coefficients, like terms; x² as x × x (x² and x are unlike); collecting like terms with signed coefficients; substituting values, including negative values; expanding a(b + c); expanding (x + p)(x + q); (a + b)² = a² + 2ab + b²; testing an expansion by substitution.

Left out (recorded in qa.outstanding_issues): factorisation (separate KCs); products like (2x + 3)(3x − 1) and (a + b)³ (proposed second lesson; cubes belong to kc.cubes_and_expansion_factorisation); multiplying terms with higher indices (needs kc.indices_laws, not a CDG prerequisite here); algebraic fractions and polynomial division (separate KCs); forming expressions from words (kc.formulating_equations).

## 3. Objectives

| Id | Objective | Bloom |
|---|---|---|
| O1 | Identify like terms and collect them, including negative coefficients. | apply |
| O2 | Substitute given values, including negative numbers, into an expression and evaluate it. | apply |
| O3 | Expand a single bracket and (x + p)(x + q), including (a + b)² = a² + 2ab + b². | apply |
| O4 | Find the first wrong line in an expansion and test a claimed result by substitution. | analyze |

## 4. Probe (prerequisite_check, choose_value, no units)

| Id | Stem | Key | Distractors (error_expression) |
|---|---|---|---|
| q_p1 | Work out −7 + 4. | −3 | −11 (a − b: added sizes, kept the minus); 3 (−(a + b): wrong sign); 11 (b − a: ignored both signs) |
| q_p2 | Work out (−3) × (−5). | 15 | −15 (−ab: product of two negatives taken as negative); −8 (a + b: added); 2 (a − b: subtracted) |

Any wrong answer → detour to kc.integer_arithmetic, return to sc_anchor.

## 5. Anchor and its limits

Anchor (sc_anchor): a shopping list at Ogbete market, Enugu. 3 yams + 2 yams = 5 yams; 3 yams + 2 tins stays as it is. Like things count together; unlike things stay separate.
De-anchor (sc_deanchor, after sc_terms, sc_collect, sc_xsquared, sc_substitute): a letter stands for a number, not a thing (3y is 3 × y, not "3 yams"); a letter can be negative or a fraction; the market has no picture for x × x. Keep the rule, drop the picture.

## 6. Scenes (14, four batches, one idea each)

| Batch | Scene | Kind | One idea | Visual |
|---|---|---|---|---|
| b1 | sc_probe | probe | two signed-number questions | text_card |
| b1 | sc_anchor | anchor | like things count together | comparison_pair |
| b1 | sc_terms | concept | term, coefficient, like terms | table |
| b1 | sc_collect | concept (predict 3x + 2x) | add coefficients of like terms, signs included | symbolic_steps |
| b2 | sc_xsquared | concept | x² = x × x; x² and x are unlike | symbolic_steps |
| b2 | sc_substitute | concept | value in brackets, then evaluate | symbolic_steps |
| b2 | sc_deanchor | deanchor | where the market picture stops | text_card |
| b2 | sc_bracket | concept | number outside multiplies every term inside | symbolic_steps |
| b3 | sc_two_brackets | concept | each term times each term (area grid) | table |
| b3 | sc_square | concept (predict) | (x + 4)² = x² + 8x + 16, not x² + 16 | symbolic_steps |
| b3 | sc_worked | worked | (x − 4)² = x² − 8x + 16, checked at x = 1; links to probe q_p2 | symbolic_steps |
| b3 | sc_faded | faded | learner picks the last line (q_f1, q_f2) | symbolic_steps |
| b4 | sc_check | check | four slots | text_card |
| b4 | sc_summary | summary | four retrieval lines | text_card |

No separate hook scene: the "3x + 2x is 5x, 5x² or 6x?" prediction sits on sc_collect (prediction is allowed on concept scenes), which keeps the lesson at 14 scenes.

## 7. Faded (guided_practice, expression_equivalence)

| Id | Lines shown | Key | Distractors |
|---|---|---|---|
| q_f1 | 3(2x − 5) + 4x / = 6x − 15 + 4x / = ? | 10x − 15 | −5x (joined unlike terms); 6x − 11 (added 4x to −15); 10x + 15 (sign slip) |
| q_f2 | (x + 6)² / = (x + 6)(x + 6) / = x² + 6x + 6x + 36 / = ? | x² + 12x + 36 | x² + 36 (dropped middle terms); x² + 36x + 36 (multiplied 6 × 6 for the middle); 14x + 36 (took x² as 2x) |

## 8. Check slots (session_check, 4 variants each)

Slot A, collect like terms, stage 2, routine, expression_equivalence, O1. Distractor pattern: minus on the subtracted term dropped; unlike terms joined into one term; sign of the following term also changed.

| Id | Simplify | Key | Distractors |
|---|---|---|---|
| q_a1 | 5a + 3b − 2a + 4b | 3a + 7b | 7a + 7b; 10ab; 3a − b |
| q_a2 | 7x − 2y − 3x + 5y | 4x + 3y | 10x + 3y; 7xy; 4x − 7y |
| q_a3 | 4m + 6n − m − 2n | 3m + 4n | 5m + 4n; 7mn; 3m + 8n |
| q_a4 | 8p − 3q − 5p + 7q | 3p + 4q | 13p + 4q; 7pq; 3p − 10q |

Slot B, substitute and evaluate, stage 2, routine, choose_value (dimensionless), O2. Distractor pattern: (−k)² taken as −k²; squared the whole term (cx)²; read "dy" as a two-digit number.

| Id | Expression, values | Key | Distractors |
|---|---|---|---|
| q_b1 | 3x² − 2y, x = −2, y = 5 | 2 | −22; 26; −13 |
| q_b2 | 2a² − 3b, a = −3, b = 4 | 6 | −30; 24; −16 |
| q_b3 | 4p² − 5q, p = −1, q = 2 | −6 | −14; 6; −48 |
| q_b4 | 5m² − 2n, m = −2, n = 3 | 14 | −26; 94; −3 |

Slot C, expand two brackets, stage 5, routine, expression_equivalence, O3. Distractor pattern: first × first and last × last only; added the numbers for the last term; multiplied the numbers for the middle term.

| Id | Expand and simplify | Key | Distractors |
|---|---|---|---|
| q_c1 | (x + 3)(x + 5) | x² + 8x + 15 | x² + 15; x² + 8x + 8; x² + 15x + 15 |
| q_c2 | (x − 2)(x + 6) | x² + 4x − 12 | x² − 12; x² + 4x + 4; x² − 12x − 12 |
| q_c3 | (x + 4)(x − 7) | x² − 3x − 28 | x² − 28; x² − 3x − 3; x² − 28x − 28 |
| q_c4 | (x − 3)(x − 5) | x² − 8x + 15 | x² + 15; x² − 8x − 8; x² + 15x + 15 |

Slot D, first wrong line, stage 4, NON-ROUTINE, step_error_spotting (expression), bloom analyze, O4.

| Id | Lines | First wrong |
|---|---|---|
| q_d1 | (x + 4)² + 2x / = (x + 4)(x + 4) + 2x / = x² + 16 + 2x / = x² + 2x + 16 | 3 (middle terms 8x missing) |
| q_d2 | (x − 3)² / = (x − 3)(x − 3) / = x² − 3x − 3x − 9 / = x² − 6x − 9 | 3 ((−3)(−3) taken as −9) |
| q_d3 | (x + 5)² − x² / = x² + 25 − x² / = x² − x² + 25 / = 25 | 2 (middle terms 10x missing) |
| q_d4 | 2(x + 1)² / = 2(x + 1)(x + 1) / = 2(x² + 2x + 1) / = 2x² + 2x + 1 | 4 (2 multiplied the first term only) |

step_error_spotting has no options, so line-choice hypotheses are kept in this plan only (see outstanding issues).

Pass: all four slots right, no hints, confidence captured. Partial: one repair for that slot's concept, then an unseen variant. Fail: a different-representation repair per missed concept, then re-check. loop_cap 2.

## 9. Repairs (10)

| Id | Representation | Targets | Idea |
|---|---|---|---|
| rp_numbers_terms | numbers_first | sc_terms | a = 2, b = 10: 5a + 3a = 16 = 8a; 5a + 3b = 40 but 8ab = 160 |
| rp_sub_collect | substitution_test | sc_collect | table at a = 1, b = 2: 17, 17, 21 |
| rp_numbers_xsquared | numbers_first | sc_xsquared | table x = 5, 3, 1: x² 25, 9, 1; 2x 10, 6, 2 |
| rp_concrete_substitute | concrete_case | sc_substitute | okada fare 100 + 50k naira; k = 3 gives 250, not "100 + 503" |
| rp_walk_substitute | symbolic_walkthrough | sc_substitute | empty brackets first: x² − 4x at x = −2 gives 4 + 8 = 12 |
| rp_numbers_bracket | numbers_first | sc_bracket | 3(10 − 2) = 24 = 30 − 6; 30 − 2 = 28 does not match |
| rp_numbers_two | numbers_first | sc_two_brackets | 12 × 13 = (10 + 2)(10 + 3) = 100 + 30 + 20 + 6 = 156 |
| rp_sub_square | substitution_test | sc_square | table x = 1, 2: (x + 4)² 25, 36; x² + 16 17, 20; x² + 8x + 16 25, 36 |
| rp_numbers_square | numbers_first | sc_square | 11² = 121; 10² + 1² = 101; missing 20 = 2 × 10 × 1 |
| rp_contrast_worked | contrast_examples | sc_worked | (x + 4)² and (x − 4)² side by side: only the middle sign changes; last term +16 both times |

## 10. Retention and transfer (no intervals; the app schedules)

| Id | Role | Stage | Format | Item | Key |
|---|---|---|---|---|---|
| q_r1 | retention_check | 2 | expression_equivalence | Simplify 6k − 4m − 2k + 9m | 4k + 5m (distractors 8k + 5m; 9km; 4k − 13m) |
| q_r2 | retention_check | 3 | choose_value | (a + b)² at a = −2, b = 5 | 9 (29 = a² + b²; 6 = 2(a + b); 49 = sign of a dropped) |
| q_r3 | transfer_check | 7 | numeric_answer | Bus fare (150 + 40k) naira, k = 12 km | 630 (typed; slips 2280, 190, 1840 named in hints and walkthrough) |
| q_r4 | transfer_check | 7 | expression_equivalence | Square plot, side (x + 5) m, area (x + 5)² | x² + 10x + 25 (x² + 25; x² + 5x + 25; 4x + 20 = perimeter) |

dependency_application: none yet (needs a linked downstream lesson).

## 11. Misconceptions

- misc.binomial_expansion_freshman (CDG, accepted).
- Author candidates, need human review: misc.join_unlike_terms; misc.negative_square_sign; misc.bracket_first_term_only; misc.substitution_concatenation (reads 2y with y = 5 as 25).

## 12. Outstanding issues (carried into qa.outstanding_issues)

Provisional alignment; content left out (section 2); candidate misconceptions need review; step_error_spotting cannot carry line-choice hypotheses; numeric_answer q_r3 has no distractor hypotheses; sc_two_brackets uses the table template as an area grid and cues can only target rows and columns, not single cells; prediction on sc_collect and sc_square has no evidence block; TTS lexicon needed for single letters (a, b, k, m, n, p, q, x, y) and "x squared"; no dependency_application item; checker reviews pending.
