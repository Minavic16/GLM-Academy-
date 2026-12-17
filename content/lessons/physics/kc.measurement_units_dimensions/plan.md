# Plan: kc.measurement_units_dimensions (SI units & dimensions)

Subject: physics. Contract quira.lesson.v1.1. CDG v0.5.1 methods: `method.si_prefix_conversion` (standard_form, indices_laws, units_conversion) and `method.dimensional_homogeneity` (indices_laws). Exam priority: medium (rank 21). The CDG lists no misconception for this KC, so three candidate misconceptions are below for human review. Every number and dimension key below is asserted in `build_lesson.py`.

## Objectives (Bloom)
- O1 (understand): Name the fundamental quantities and their SI base units; tell a base unit from a derived unit.
- O2 (apply): Convert with the prefixes G, M, k, c, m, μ, n using powers of ten, including compound units (km/h to m/s) and squared or cubed units (cm² to m², cm³ to m³).
- O3 (apply): Write the dimensions of a derived quantity in M, L, T from its defining relation.
- O4 (analyze): Use dimensional homogeneity to reject an inconsistent equation and to find unknown powers.

## Probe (prerequisite_check)
- q_p1 (kc.indices_laws, expression_equivalence): 10⁴ × 10⁻² = 10². Distractors 10⁻⁸ (multiplied powers), 10⁶ (subtracted powers), 100² (multiplied bases).
- q_p2 (kc.standard_form, expression_equivalence): 0.00045 = 4.5 × 10⁻⁴. Distractors 10⁴ (sign), 10⁻³ (counted zeros only), 10⁻⁵ (counted every zero).
- Detour: the schema allows one, kc.indices_laws on q_p1, return to sc_anchor (gap recorded).

## Anchor and its limits
- Anchor: two traders both sell rice "by the mudu", but one mudu is bigger. Same name, different size; science needs one agreed system, SI.
- De-anchor: a mudu is set by a trader; SI units are fixed by international agreement using constants of nature. A mudu stands alone; SI derived units are built from base units.

## Concept scenes (one idea each)
1. sc_base: seven fundamental quantities and base units (table); kg, not g, is the base unit of mass.
2. sc_derived: derived units built from base units (m/s, m², kg m s⁻² = N).
3. sc_prefix: a prefix is a power of ten (table G to n).
4. sc_convert: replace the prefix by its power of ten (2.5 km = 2500 m; 450 mg = 0.45 g); going back, divide; size check.
5. sc_area_volume: square or cube the prefix (1 cm² = 10⁻⁴ m²; 1 cm³ = 10⁻⁶ m³).
6. sc_dimensions: M, L, T; speed LT⁻¹, acceleration LT⁻², force MLT⁻²; pure numbers have no dimensions.
7. sc_homogeneity: every term in a correct equation has the same dimensions (v = u + at).

## Worked and faded
- sc_worked: pendulum t = k lˣ gʸ. L: x + y = 0; T: −2y = 1 → y = −1/2, x = 1/2, t = k√(l/g). Dimensions cannot give k (experiment: 2π). Links to probe q_p1 (powers add).
- sc_faded: q_f1 solve_equation (v = k hˣ gʸ; x + y = 1, −2y = −1 → x = y = 1/2; distractors sign slip, multiplied instead of divided, forgot to subtract y). q_f2 numeric_answer (54 km/h = 15 m/s).

## Check slots (4 variants each)
- slot_a, stage 2, routine, choose_value: 3.6 km → 3600 m; 250 mg → 0.25 g; 45 cm → 0.45 m; 2.4 m → 2400 mm. Every distractor has an error_expression (wrong direction, wrong power of ten).
- slot_b, stage 4, routine, numeric_answer: 72 km/h → 20 m/s; 500 cm² → 0.05 m²; 2000 cm³ → 0.002 m³; 1.2 g/cm³ → 1200 kg/m³.
- slot_c, stage 4, routine, choose_option: pressure ML⁻¹T⁻²; momentum MLT⁻¹; work ML²T⁻²; power ML²T⁻³ (checked by the M, L, T calculator in the build script; no contract format for dimensions).
- slot_d, stage 6, non_routine, choose_option: one consistent equation of four: s = ut + ½at²; t = 2π√(l/g); v = √(F/μ); E = mgh + ½mv² (same calculator).

## Repairs (9; every core scene has one in a different representation)
- sc_base: contrast_examples (base vs derived table).
- sc_derived: unit_analysis (pascal = N/m² = kg m⁻¹ s⁻²).
- sc_prefix: concrete_case (₦1000 note and kilo; milli as one thousandth).
- sc_convert: process_flow (km → m → cm → mm ladder) and numbers_first (size check).
- sc_area_volume: diagram (geometric_figure, 1 m square = 100 × 100 cm squares, to scale).
- sc_dimensions: unit_analysis (swap kg → M, m → L, s → T).
- sc_homogeneity: analogy (5 yams + ₦300 cannot be added).
- sc_worked: symbolic_walkthrough (table of powers of L and T).

## Retention and transfer
- q_r1 retention, numeric_answer: 2500 g → 2.5 kg.
- q_r2 retention, choose_option: density ML⁻³.
- q_r3 transfer, numeric_answer: BRT bus 12.5 m/s → 45 km/h (reverse direction, new context).
- q_r4 transfer, choose_option: okada braking, only d = v²/(2a) is consistent.

## Candidate misconceptions (not in CDG; need human review)
- misc.prefix_wrong_direction; misc.area_volume_linear_factor; misc.homogeneity_proves_correct.

## Outstanding
See `qa.outstanding_issues` in lesson.json: provisional alignment; no dimension format (10 REVIEW items); one detour only; candidate misconceptions; content left out (time interval measurement, instruments and errors, temperature scales, A/K/mol/cd in dimensions, other prefixes, dimensionless quantities); mudu familiarity; v1 template cue targets unchecked; q_f1 shows the equations; no dependency_application items yet.
