# Plan: kc.scalar_vector_quantities (Physics, contract quira.lesson.v1.1)

KC: Scalars & vector resolution (CDG v0.5.1, tm.resolve_vectors; methods: component_trig_resolution, parallelogram_scale_drawing as entry). Priority high (JAMB rank 8, WAEC rank 29).
Prerequisites: kc.measurement_units_dimensions (physics); cross: kc.pythagoras_theorem, kc.trig_ratios_acute, kc.algebraic_expressions (maths).
CDG misconceptions for this KC: none. Borrowed accepted misc.mass_equals_weight (target kc.mass_and_weight) for the mass/weight classification; 3 candidates written (human review).

## Objectives
- O1 (understand): tell scalars (magnitude only) from vectors (magnitude and direction) and classify common quantities.
- O2 (apply): find the resultant of two vectors along one line (add/subtract) or at right angles (Pythagoras for size, tan for direction).
- O3 (apply): resolve a vector into perpendicular components; the component next to the given angle uses cos, the other uses sin, whether the angle is from the horizontal or the vertical.

## Probe (prerequisite_check, choose_value)
- q_p1 Pythagoras: legs 6 m and 8 m -> 10 m. Distractors 14 m (a+b), 100 m (a^2+b^2, no root), 2 m (b-a).
- q_p2 trig: hypotenuse 10 m, 30 deg, opposite side -> 5 m. Distractors 8.66 (cos), 20 (divide by sin), 5.77 (tan).
- Detour: q_p2 wrong -> kc.trig_ratios_acute (schema allows one). q_p1 -> pythagoras gap recorded.

## Hook (optional): Tolu walks 3 m east then 4 m north; predict distance from start (7 m?). Reveal 5 m; resolved in sc_right_angle.

## Anchor: a visitor at the school gate: "200 m" is not enough, "200 m towards the market" is. Size + direction.
Limits (de-anchor, after sc_same_line): physics direction is an exact angle from a fixed line; vectors do not add like numbers (200 m east + 200 m west: distance 400 m, displacement 0).

## Concept scenes (one idea each)
1. sc_scalar: scalar = magnitude + unit (mass, time, distance, speed, temperature). table.
2. sc_vector: vector = magnitude + direction, drawn as arrow; speed vs velocity, distance vs displacement, mass vs weight. vector_diagram.
3. sc_same_line: resultant defined; same direction add, opposite subtract (tug of war 300 N E, 200 N W -> 100 N E). vector_diagram.
4. sc_deanchor.
5. sc_right_angle: head to tail, resultant = hypotenuse, sqrt(3^2+4^2) = 5 m (resolves hook).
6. sc_direction: tan theta = 4/3, theta = 53.1 deg north of east.
7. sc_resolve: components, angle from horizontal: 50 N at 60 deg -> 25 N, 43.3 N.
8. sc_which_angle: angle from vertical: same rope as 50 N at 30 deg to vertical -> vertical 50 cos 30 = 43.3 N, horizontal 25 N. Rule: next to angle -> cos.

## Worked + faded
- sc_worked: cart rope 80 N at 30 deg above horizontal: Fx = 69.3 N, Fy = 40 N; check sqrt(69.3^2 + 40^2) ~ 80 N (links to both probes).
- sc_faded: q_f1 numeric_answer R^2 = 5^2 + 12^2 = 169, R = 13 N; q_f2 choose_value 30 N at 60 deg, Fx = 30 x 0.5 = 15 N (distractors 26.0 sin, 60 divide, 52.0 tan).

## Check slots (one per slot, 4 variants)
- slot_a classify (choose_option, stage 1, routine): vector? weight / scalar? speed / all-vector list / vector? acceleration.
- slot_b right-angle resultant (numeric_answer, stage 2, routine): 6 & 8 N -> 10 N; okada 4 km E, 7 km N -> 8.06 km (3 s.f.); plane 120 m/s N, wind 50 m/s E -> 130 m/s; student 9 m N, 12 m W -> 15 m.
- slot_c components (choose_value, stage 3, routine; reference line varies): 120 N at 60 deg to horizontal, Fx = 60 N (104, 208, 240); 30 N at 30 deg to vertical, Fx = 15 N (26.0, 17.3, 60); 60 N at 40 deg to horizontal, Fy = 38.6 N (46.0, 50.3, 60); 80 N at 20 deg to vertical, Fy = 75.2 N (27.4, 29.1, 85.1).
- slot_d first wrong line (step_error_spotting, stage 4, NON-ROUTINE): 6,8 sum of roots at line 3; 5,12 squares doubled at line 2; 12,9 squares subtracted at line 2; 15,20 root dropped at line 4.

## Repairs (different representation per core scene)
sc_scalar: "which way?" test table (contrast_examples). sc_vector: two walkers, same distance different displacement (diagram). sc_same_line: signs + and - (numbers_first). sc_right_angle: squared paper 3-4-5 (concrete_case, geometric_figure). sc_direction: angle in the triangle (diagram, geometric_figure). sc_resolve: shadow of the rope (analogy). sc_which_angle: zero-angle test (substitution_test). sc_worked: arrows sense-check (diagram).

## Retention / transfer
- q_r1 retention numeric_answer: 90 N at 25 deg above horizontal, Fy = 38.0 N.
- q_r2 retention choose_option: direction of resultant of 8 N E and 6 N N: 36.9 deg north of east (53.1 swapped, 45 equal split, 48.6 used sin).
- q_r3 transfer numeric_answer: canoe 1.2 m/s across, current 0.5 m/s -> 1.3 m/s.
- q_r4 transfer choose_value: rice bag rope 200 N at 60 deg to vertical, horizontal 173 N (100, 346, 200).

## Outstanding (also in qa.outstanding_issues)
General-angle resultant (parallelogram/cosine rule) and scale drawing, equilibrant, 3+ vectors by components, bearings: follow-up lesson. No inverse trig in the validator (direction keyed by choose_option + build-script asserts). vector_diagram lacks placement/angle-convention params. Error-spotting lines must be unit-free numbers. One detour only.
