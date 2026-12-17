# Self-audit: lesson.measurement_units_dimensions (AUTHORING_BRIEF section 6)

Validator: 0 errors, 0 warnings, 10 REVIEW lines (see validator_output.txt; same result on the repo copy).

1. **Re-solve every question from the stem.** Done. Conversions re-solved by hand and asserted in `build_lesson.py` with exact fractions (3.6 km = 3600 m; 250 mg = 0.25 g; 45 cm = 0.45 m; 2.4 m = 2400 mm; 72 km/h = 20 m/s; 500 cm² = 0.05 m²; 2000 cm³ = 0.002 m³; 1.2 g/cm³ = 1200 kg/m³; 54 km/h = 15 m/s; 2500 g = 2.5 kg; 12.5 m/s = 45 km/h). The validator recomputed each with units. Dimension keys (pressure ML⁻¹T⁻², momentum MLT⁻¹, work ML²T⁻², power ML²T⁻³, density ML⁻³) and the consistent equation in q_d1 to q_d4 and q_r4 are asserted by an M, L, T calculator in the build script. Probe and faded algebra checked by the validator (sympy).
2. **Check every narration claim.** Checked: seven SI base quantities and units; kilogram is the only base unit with a prefix; SI units are defined by fixed constants of nature (true since 2019); N = kg m s⁻²; prefix powers G 10⁹ to n 10⁻⁹; 1 cm² = 10⁻⁴ m², 1 cm³ = 10⁻⁶ m³; v = u + at is homogeneous; pendulum t = k√(l/g) with k = 2π from experiment; pure numbers have no dimensions; Pa = kg m⁻¹ s⁻²; J = kg m² s⁻².
3. **Each distractor is wrong and a believable error.** Choose_value distractors are recomputed by error_expression (wrong direction, wrong power of ten). Dimension distractors come from named slips (forgot to divide, divided by L not L², used acceleration for velocity, inverted the fraction, left out the root). The calculator asserts each is different from the key and that exactly one equation per q_d item is consistent. Weakest: q_d1 option d (s = ut² + ½at) and q_p1 option d (100²); a checker should judge plausibility.
4. **No scene teaches two new ideas.** One idea each. sc_convert carries "replace the prefix" plus the reverse direction and a size check, which are one procedure. sc_worked has the longest narration (≈120 words, under the warning threshold).
5. **Speak strings aloud.** The v1.1 speak lint passes (no digits or symbols). Units spelled out ("kilograms per cubic metre", "square centimetres"); dimensions read as "M, L to the power minus one, T to the power minus two"; BRT spoken as "B R T"; μ spoken as "mu". A human should listen to the dimension readings once TTS runs.
6. **No mastery wording; alignment provisional.** No learner text contains "master". `alignment.level = provisional_third_party`, sources are third-party sites plus the CDG matrix.

## REVIEW lines (validator) and what a human must check
- REVIEW: q_c1 (choose_option). Pressure = force ÷ area → ML⁻¹T⁻². Check key and distractors.
- REVIEW: q_c2 (choose_option). Momentum = mass × velocity → MLT⁻¹.
- REVIEW: q_c3 (choose_option). Work = force × distance → ML²T⁻².
- REVIEW: q_c4 (choose_option). Power = work ÷ time → ML²T⁻³.
- REVIEW: q_d1 (choose_option). Only s = ut + ½at² is consistent.
- REVIEW: q_d2 (choose_option). Only t = 2π√(l/g) is consistent.
- REVIEW: q_d3 (choose_option). Only v = √(F/μ) is consistent (wave on a string).
- REVIEW: q_d4 (choose_option). Only E = mgh + ½mv² is consistent.
- REVIEW: q_r2 (choose_option). Density → ML⁻³.
- REVIEW: q_r4 (choose_option). Only d = v²/(2a) is consistent (okada braking).
All ten were checked by the build script's calculator, not by the validator. They are choose_option only because the contract has no dimension format.

## Other things a human must check
- The mudu anchor: familiar across regions? (Possible alternatives: paint bucket, derica.)
- Candidate misconceptions (3): not in the CDG; accept, edit or drop.
- v1 templates (text_card, symbolic_steps, comparison_pair): cue targets are not checked by the validator; the app must confirm them.
- The correct option is listed first in every multiple-choice item, as in the gold lessons; confirm the app shuffles options.
- Content left out and listed in `qa.outstanding_issues` (time interval measurement, instruments and errors, temperature scales, A/K/mol/cd in dimensions, other prefixes, dimensionless quantities).
