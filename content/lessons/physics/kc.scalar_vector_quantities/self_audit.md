# Self-audit: lesson.scalar_vector_quantities (v1.1, DRAFT)

Validator (OUT copy and repo copy): PASSED, 0 errors, 0 warnings, 5 REVIEW lines. Mutation checks were also run (wrong first_wrong_step, wrong answers, wrong error_expression, wrong labelled angle): each one was caught.

## AUTHORING_BRIEF section 6 checklist

1. **Re-solve every question from the stem.** Done without the key.
   - Probe: q_p1 √(6²+8²) = 10 m; q_p2 10 sin 30° = 5 m.
   - Faded: q_f1 √169 = 13 N; q_f2 30 × 0.5 = 15 N.
   - Slot A: weight; speed; displacement, velocity, force; acceleration.
   - Slot B: 10 N; √65 = 8.062 → 8.06 km; √16900 = 130 m/s; √225 = 15 m.
   - Slot C: 120 cos 60° = 60 N; 30 sin 30° = 15 N (angle from vertical); 60 sin 40° = 38.57 → 38.6 N; 80 cos 20° = 75.18 → 75.2 N (angle from vertical).
   - Slot D: first wrong lines 3 (√ split over the sum), 2 (squares doubled), 2 (squares subtracted), 4 (root dropped).
   - Retention/transfer: 90 sin 25° = 38.04 → 38.0 N; tan⁻¹(6/8) = 36.87 → 36.9° north of east; √(1.44+0.25) = 1.3 m/s; 200 sin 60° = 173.2 → 173 N.
   All agree with the keys. The validator recomputed every numeric key and every error-spotting line. q_r2's angles are asserted in build_lesson.py.
2. **Check every narration claim.** Checked: 3-4-5 resultant; tan⁻¹(4/3) = 53.13°; 50 N at 60° gives 25 N and 43.30 N; the same rope at 30° to the vertical gives the same parts; 80 N at 30° gives 69.28 N and 40 N, and √(69.3² + 40²) = 80.02, so "about eighty"; 200 m east then 200 m west gives distance 400 m and displacement 0; the shadow under an overhead sun has length L cos θ; at 0° cos = 1 and sin = 0. Scalar and vector lists are standard textbook facts: mass, time, distance, speed and temperature are scalars; displacement, velocity, acceleration, force and weight are vectors.
3. **Each distractor is wrong and believable.** The validator recomputed every choose_value distractor from its error_expression: sum of sides, squares without root, difference, cos/sin swap, tan, dividing by the ratio, whole force. choose_option distractors are standard confusions (mass/weight, speed/velocity, distance/displacement, temperature can be negative). In q_r2 the distractors are the swapped ratio (53.1°), "halfway" (45°) and sin used for tan (48.6°). None of these equals the key's direction.
4. **No scene teaches two new ideas.** Each concept scene has one idea: scalar; vector (examples are pairs of the same idea); one-line resultant; right-angle size; direction; resolving from the horizontal; resolving from the vertical. sc_same_line defines "resultant" and uses it in the same scene. The checker should confirm this is one idea.
5. **Speak read aloud.** v1.1 lint passed: there are no digits or symbols in speak text. Numbers are spoken as words ("fifty three point one", "nought point five"). Symbols such as θ, ², √ and ⁻¹ appear only in display text. TTS lexicon needed for cos, sin, tan, theta, okada and the names (in outstanding issues).
6. **No mastery claims; alignment provisional.** No learner text contains "master". alignment.level = provisional_third_party, with the CDG's third-party sources named.
7. **Output.** lesson.json was built by build_lesson.py. plan.md, validator_output.txt and this audit are in OUT. The repo copy is identical (cmp).

Other brief rules: captions ≤ 25 words and segments ≤ 45 words (validator). Hints are three and escalate. Feedback is neutral. Every question has a walkthrough. Contexts are Nigerian (okada, school gate, market, trader, rice, canoe). No slang, "easy" or "just". Characters are referred to by name only (no pronouns).

## REVIEW lines and what a human must check
- `q_a1 (choose_option)`: weight is the only vector among mass, time, weight and energy.
- `q_a2 (choose_option)`: speed is the only scalar among velocity, speed, force and displacement.
- `q_a3 (choose_option)`: only "displacement, velocity, force" is all vectors. Each other list has a scalar (distance/speed/time; mass; temperature).
- `q_a4 (choose_option)`: acceleration is the only vector among temperature, distance, speed and acceleration.
- `q_r2 (choose_option)`: the direction of 8 N east + 6 N north is 36.9° north of east. Check that 53.1°, 45° and 48.6° north of east are all wrong and that the visual does not label the angle.

## Not machine-checked, for the human and the checker models
- Diagram drawings: vector_diagram angle convention and arrow placement (assumed anticlockwise from east, head to tail for resultants, common tail for components); table, text_card, symbolic_steps and comparison_pair rendering.
- Physical plausibility of contexts: a plane at 120 m/s with a 50 m/s wind, a canoe at 1.2 m/s, a 200 N pull on a rice bag.
- 15 main scenes (guide: about 10 to 14). Justified in qa.outstanding_issues.
- Candidate misconceptions (3) and the borrowed accepted misc.mass_equals_weight.
- Scope deferred to a follow-up lesson (general-angle resultant, scale drawing, equilibrant, 3+ vectors, bearings). Listed in qa.outstanding_issues.
