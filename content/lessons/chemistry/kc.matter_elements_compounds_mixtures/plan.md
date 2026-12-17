# Plan: kc.matter_elements_compounds_mixtures (Chemistry, v1.1)

Elements, compounds, mixtures; physical vs chemical change. Chemistry CDG v0.1 node is PROPOSED (third-party syllabus copies; JAMB 1, WAEC A2), not yet approved by the owner. The CDG lists no prerequisite KC and no misconception for this KC (four candidates below). This plan replaces the earlier, cut-off draft; its numbers were re-checked in `build_lesson.py`.

## Objectives (Bloom)
- O1 (understand): state what an element, a compound and a mixture are; classify common substances.
- O2 (analyze): tell a compound from a mixture by evidence: fixed vs any proportion, new vs kept properties, chemical vs physical separation, heat change on forming.
- O3 (apply): use a compound's fixed composition by mass to find one element's mass from the other's.
- O4 (analyze): classify a change as physical or chemical by "has a new substance formed?"; heat, light, gas, colour change and reversibility are clues only.

## Probe (Basic Science background; no prerequisite KC, so no detour)
- q_p1 choose_option: which is NOT matter? Light (key); air, steam, sand.
- q_p2 choose_option: ice, liquid water and steam are the same substance in three states (key).

## Hook (optional, predict)
7 g iron filings + 4 g sulphur: magnet pulls out iron. Heat till it glows, cool: does the magnet still pull out iron? Reveal: no. Resolved in sc_worked.

## Anchor and limits
Kitchen: garri + sugar + groundnuts in a bowl (any amounts, parts keep their taste, can be picked out) vs firewood burning (ash and smoke, never back to wood).
De-anchor (sc_deanchor): (1) you cannot always see a mixture's parts (salt water); (2) "hard to undo" is a clue, not the rule (broken glass is physical). Keep the test: has a new substance formed?

## Concept scenes (one idea each)
sc_element (definition) · sc_compound (chemically joined, new properties; H, O, water table) · sc_fixed (fixed ratio by mass: water 1 g : 8 g, 3 g → 24 g) · sc_mixture (not joined, any amounts, parts keep properties, physical separation) · sc_compare (table: amounts, properties, separation, heat) · sc_changes (physical vs chemical, clues only).

## Worked + faded
- sc_worked: iron + sulphur (links to hook): mixture → heat, glow spreads (heat given out) → black solid, magnet pulls no iron → iron(II) sulphide, compound, chemical change.
- sc_faded: q_f1 choose_option sugar heated (chemical); q_f2 numeric_answer FeS 7 g : 4 g, 21 g Fe → 12 g S.

## Check slots (4; one question each; no hints to count)
- slot_a, choose_option, stage 2, routine: a1 compound = common salt; a2 element = copper; a3 mixture = air; a4 compound = carbon dioxide.
- slot_b, choose_option, stage 2, routine (type + reason): b1 burning kerosene (chemical); b2 dissolving salt (physical); b3 rusting nail (chemical); b4 drying clothes (physical).
- slot_c, choose_option, stage 4, NON-ROUTINE (judge a claim): c1 salt water is a compound (wrong: mixture); c2 water is a mixture (wrong: compound); c3 heated iron + sulphur is still a mixture (wrong: compound); c4 air is a compound (wrong: mixture, fractional distillation).
- slot_d, choose_value, stage 3, routine, computed, error_expression on every distractor:
  - d1 water 2 g H : 16 g O, 5 g H → 40 g O
  - d2 carbon dioxide 3 g C : 8 g O, 9 g C → 24 g O
  - d3 magnesium oxide 3 g Mg : 2 g O, 12 g Mg → 8 g O
  - d4 aluminium oxide 9 g Al : 8 g O, 18 g Al → 16 g O (changed from FeS so it does not repeat q_f2)
  - Distractors: inverted ratio m·a/b; whole compound m + m·b/a; same difference m + b − a. Ratios asserted against H 1, C 12, O 16, Mg 24, Al 27, S 32, Ca 40, Fe 56.

## Repairs (8; each differs in representation from its target scene)
rp_element_particles (particle_view, original SVG) → sc_element · rp_compound_contrast (contrast_examples, sodium + chlorine → salt) → sc_compound · rp_fixed_numbers (numbers_first, three water samples, ratio always 8) → sc_fixed · rp_mixture_separate (concrete_case flow: magnet, evaporation) → sc_mixture · rp_classify_flow (process_flow decision path) → sc_compare · rp_candle (concrete_case) → sc_changes · rp_changes_particles (particle_view) → sc_changes · rp_worked_questions (symbolic_walkthrough, burning magnesium) → sc_worked.

## Retention + transfer
- q_r1 retention, label_diagram on the particle boxes (element, compound, mixture of two elements, mixture of an element and a compound).
- q_r2 retention, numeric_answer: calcium oxide 5 g : 2 g, 20 g Ca → 8 g O.
- q_r3 transfer, choose_option: rotting yam (chemical) vs melting shea butter, setting groundnut oil, grinding pepper.
- q_r4 transfer, order_steps: get salt back from sand (dissolve, filter, evaporate, collect).
- q_r5 transfer, numeric_answer: 50 g sand + salt, 18 g dry sand → 32 g salt.

## Misconceptions (candidate; need human review)
misc.dissolving_is_new_substance · misc.heat_means_chemical_change · misc.two_elements_means_mixture · misc.irreversible_means_chemical.

## Outstanding
See `qa.outstanding_issues` in lesson.json. Key ones: CDG v0.1 PROPOSED; no prerequisite KC for a detour; candidate misconceptions; chemistry facts are REVIEW items (FeS magnetism depends on 7:4 proportions; "mixtures: little or no heat change" is a generalisation); separation techniques, purity tests, kinetic theory, solutions/colloids, symbols/formulae and the law of definite proportions left to their own KCs; SVG rendering not yet in the app.
