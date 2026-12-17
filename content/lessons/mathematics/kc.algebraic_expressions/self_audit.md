# Self-audit: lesson.algebraic_expressions (quira.lesson.v1.1, DRAFT)

Date 2026-12-16. Author: Claude (authoring model). Checklist from AUTHORING_BRIEF.md section 6.

Validator (final run, both the shared-folder copy and the repo copy): PASSED, 0 errors, 0 warnings, 0 REVIEW lines. Full output in validator_output.txt.

## 1. Re-solve every question from the stem

Done twice, apart from the key:
- validate_lesson.py re-derives every key, distractor, step and value (sympy equivalence for expression_equivalence and step_error_spotting; exact arithmetic for choose_value, numeric_answer and every error_expression).
- A separate script parsed only the displayed stem and option text (not the stored expressions) and re-solved all 24 questions: 24 of 24 agree with the key, and every step_error_spotting item has its first non-equal line where `first_wrong_step` says.
- Spot answers: q_p1 −3, q_p2 15, q_f1 10x − 15, q_f2 x² + 12x + 36, q_a1..a4 3a + 7b, 4x + 3y, 3m + 4n, 3p + 4q; q_b1..b4 2, 6, −6, 14; q_c1..c4 x² + 8x + 15, x² + 4x − 12, x² − 3x − 28, x² − 8x + 15; q_d1..d4 lines 3, 3, 2, 4; q_r1 4k + 5m, q_r2 9, q_r3 630, q_r4 x² + 10x + 25.

## 2. Every claim in the narration

Checked by hand, and numeric claims are asserted in build_lesson.py before they are written:
- sc_collect: 3x + 2x = 5x; 5a − 2a + 3b + 4b = 3a + 7b. True.
- sc_xsquared: 3x² + 5x² = 8x²; 3x² + 2x does not combine. True.
- sc_substitute: (−3)² = 9, 2(−3) = −6, 9 − 6 = 3. True.
- sc_bracket: 3(2x − 5) = 6x − 15. True.
- sc_two_brackets: (x + 2)(x + 3) = x² + 5x + 6. True (sympy assert).
- sc_square: (x + 4)² = x² + 8x + 16; at x = 1: 25, 17, 25. True.
- sc_worked: (x − 4)² = x² − 8x + 16; at x = 1 both 9. True.
- Repairs: 5a + 3a = 16 = 8a and 8ab = 160 at a = 2, b = 10; table 17, 17, 21; x² vs 2x at 5, 3, 1; okada 100 + 50 × 3 = 250; (−2)² − 4(−2) = 12; 3(10 − 2) = 24, 30 − 2 = 28; 12 × 13 = 156 = 100 + 30 + 20 + 6; (x + 4)² table at x = 1, 2; 11² = 121, 10² + 1² = 101, 20 = 2 × 10 × 1; (x ± 4)² middle terms ±8x, last +16. All asserted.
- sc_deanchor: "a letter can be negative or a fraction, which no tuber of yam can be". True as stated (a count of tubers is a whole number).

## 3. Each distractor is wrong and believable

Wrong: proved by the validator (no distractor is equivalent to the key; error_expression reproduces every choose_value distractor).
Believable: each names one specific error, written as "Possible: ...":
- Like terms: minus sign dropped on the subtracted term; unlike terms joined (10ab); sign of the following term also changed.
- Substitution: (−k)² taken as negative; (cx)² instead of c·x²; "2y" read as a two-digit number after substituting (candidate misconception, needs human review for how common it is).
- Two brackets: first × first and last × last only (the CDG freshman error in bracket form); numbers added for the last term; numbers multiplied for the middle term.
- Retention: a² + b² for (a + b)² (CDG misconception); 2(a + b) instead of the square; sign of a dropped; perimeter 4x + 20 instead of area (transfer item).
Concern for the human: q_c distractor "x² + 15x + 15" style (multiplying the numbers for the middle term) is less common than the others; kept because it gives a fourth option tied to a real rule confusion.

## 4. No scene teaches two new ideas

One idea per scene, with one borderline case for the human reviewer:
- sc_terms names three related words at once (term, coefficient, like terms). They describe one idea (what can be grouped), but a reviewer may prefer to split it.
- sc_square holds the prediction, the expansion and the x = 1 test, all on the single idea "(a + b)² has a middle term". 4 segments, under 120 words.

## 5. Every speak string read aloud

- v1.1 words-only rule enforced by the validator: no digits or symbols anywhere in speak.
- Brackets are spoken as "x plus four, all squared" and "x minus two, times x plus six".
- Options and steps are produced by one helper (`say`) that writes "minus" between terms and "negative" at the start, so "−5x" is "negative five x" and "x² − 12" is "x squared minus twelve".
- Risk for the TTS listening check: single letters (a, b, k, m, n, p, q). "two a b" and "five a" could be read as the article "a". Recorded in qa.outstanding_issues.

## 6. No mastery claims; alignment provisional

- No learner-facing string contains "master" (validator check plus own grep). The words "easy", "obviously", "just", "simply" do not appear in learner text.
- alignment.level = provisional_third_party; sources are the CDG coverage matrix and exam-frequency data only, and the note says no primary JAMB or WAEC document was read.
- status DRAFT; the two checker reviews are "pending"; only the validator review is "pass".

## 7. Output

lesson.json is written only by build_lesson.py (run with `python3 -I build_lesson.py`). Copied unchanged to the repo at content/lessons/mathematics/kc.algebraic_expressions/lesson.json (byte-identical, checked with cmp). No asset was needed.

Note on checks.py (written 2026-12-15 for the contract-neutral plan): it reads the old plan.md table wording, so it now stops at its first text-match check against the rewritten plan. The numbers it checked are unchanged and are now proved by validate_lesson.py and the asserts in build_lesson.py. checks.py is superseded and can be archived.

## REVIEW lines from the validator

None (0). The lesson uses no format that the validator cannot prove (no choose_option, no order_steps, no diagrams with SVG assets), and every choose_value distractor has an error_expression.

## What a human must check

1. The four candidate misconceptions (misc.join_unlike_terms, misc.negative_square_sign, misc.bracket_first_term_only, misc.substitution_concatenation): keep, rename or drop.
2. Scope cuts listed in qa.outstanding_issues (factorisation, harder products, index laws, algebraic fractions, forming expressions): confirm they belong to other KCs or a second lesson.
3. Exams field lists WAEC and JAMB although the coverage matrix tags the topic W only; the alignment note explains why. Confirm or drop JAMB.
4. sc_terms: is "term, coefficient, like terms" one idea or two?
5. sc_two_brackets: the table template is used as an area grid; confirm the app renders it as a 2 × 2 grid with header row and column.
6. Context check: Ogbete market (Enugu), okada fare, Lagos bus fare formula, farmland plot. The fare formulas are illustrative, not real prices.
7. TTS listening pass for letter names and "all squared".
8. Run the two independent checker reviews (blind solve, then audit) before status moves to UNDER_REVIEW.
