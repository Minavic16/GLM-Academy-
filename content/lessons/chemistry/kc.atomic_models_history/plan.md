# Plan: kc.atomic_models_history (chemistry, contract quira.lesson.v1.1)

KC: Atomic models: Dalton, Thomson, Rutherford, Bohr, Millikan & Moseley. Prereq: kc.matter_elements_compounds_mixtures. Downstream: kc.atomic_number_isotopes. CDG lists no misconceptions for this KC, so the three below are `candidate` (need human review). Chemistry CDG v0.1 is PROPOSED, not yet approved by the owner. Alignment: provisional_third_party.

Core idea of the lesson (method.experiment_to_model_mapping): each experiment gave a clue; each model is the best picture that fits all the clues so far; a new clue changes the model.

## Objectives
- O1 (understand): State the main ideas of Dalton's atomic theory and say which were later changed, and by what evidence.
- O2 (remember/apply, coded `apply`): Match each scientist's experiment or idea to what it showed (Thomson: electron, plum-pudding model; Millikan: charge of the electron; Rutherford: nucleus; Bohr: energy levels; Moseley: atomic number).
- O3 (analyze): Reason from the gold-foil observations to the nuclear model, both ways (observation to conclusion, conclusion to supporting observation).
- O4 (apply): Use Millikan's result that charge comes in whole-number multiples of e = 1.6 × 10⁻¹⁹ C.

## Probe (prerequisite_check, kc.matter_elements_compounds_mixtures)
- q_p1 choose_option: which is an element (oxygen | water: compound | air: mixture | salt solution: mixture).
- q_p2 choose_option: why water is a compound (H and O chemically joined in a fixed ratio | mixed in any ratio | one kind of atom | can be separated by filtering).
Any wrong: detour to kc.matter_elements_compounds_mixtures, return to sc_anchor.

## Anchor and its limits
- Anchor: a sealed tin at the market you are not allowed to open. You shake it, weigh it, tap it: each test is a clue; you build a picture of what is inside and change it when a new clue disagrees.
- De-anchor: nobody ever opens an atom to check; models are not thrown away wholesale (each keeps what still fits: Bohr keeps Rutherford's nucleus); Bohr's model is not the final one (orbitals come in kc.atomic_structure_orbitals).

## Concept scenes (one idea each)
1. sc_dalton: Dalton (early 1800s): elements are made of tiny indivisible atoms; atoms of one element identical; atoms not created or destroyed; atoms join in simple whole-number ratios.
2. sc_dalton_mod: three Dalton ideas later changed: atoms are divisible (electron etc.); atoms of one element can differ in mass (isotopes, next KC); atoms can change in nuclear reactions. Still kept: chemical reactions rearrange atoms.
3. sc_thomson: cathode rays bent towards the positive plate, same from every metal, so negative particles in all atoms: the electron (1897); measured charge-to-mass ratio; plum-pudding model.
4. sc_millikan: oil drops; every charge a whole-number multiple of 1.6 × 10⁻¹⁹ C, the charge of one electron (example 4.8 ÷ 1.6 = 3).
5. sc_rutherford (predict on scene): gold foil with SVG; three observations; nucleus small, dense, positive, electrons outside.
6. sc_bohr: Rutherford's model could not explain why electrons do not fall in; Bohr: fixed energy levels, energy given out or taken in only on a jump, explains hydrogen's line spectrum.
7. sc_moseley: X-ray frequencies rise in steps from element to element: atomic number (charge on the nucleus) is the true identity number; periodic table ordered by atomic number.

## Worked and faded
- sc_worked (table): observation to conclusion for the three gold-foil results; links back to anchor (clues).
- sc_faded: q_f1 choose_option (bounced back: which conclusion), q_f2 numeric_answer (6.4 ÷ 1.6 = 4). guided_practice.

## Check slots (one question per slot)
- slot_a (O2, stage 2, routine, choose_option): a1 nucleus: Rutherford; a2 Millikan measured: charge of electron; a3 electron discovered: Thomson; a4 Moseley: arrange by atomic number.
- slot_b (O3, stage 6, non_routine, choose_option): b1 most passed through: mostly empty space; b2 few bounced back: tiny dense centre; b3 which observation supports "nucleus is tiny": very few turned back; b4 which result plum pudding cannot explain: some bounced back.
- slot_c (O4, stage 2, routine, numeric_answer): 8.0/1.6 = 5; 9.6/1.6 = 6; 11.2/1.6 = 7; 3.2/1.6 = 2. Checked by code (calculation Q/e).
- slot_d (O1, stage 3, routine, choose_option): d1 electron discovery changes "indivisible"; d2 same-element different masses changes "identical atoms"; d3 still accepted: reactions rearrange atoms; d4 nuclear change goes against "atoms cannot be changed".

## Repairs (different representation from the scene)
- rp_particle_dalton (particle_view) -> sc_dalton
- rp_contrast_dalton (contrast_examples, table) -> sc_dalton_mod
- rp_analogy_thomson (analogy: watermelon) -> sc_thomson
- rp_numbers_millikan (numbers_first, table) -> sc_millikan
- rp_concrete_rutherford (concrete_case: stadium and seed) -> sc_rutherford
- rp_analogy_bohr (analogy: staircase) -> sc_bohr
- rp_contrast_moseley (contrast_examples: argon and potassium) -> sc_moseley
- rp_flow_worked (process_flow) -> sc_worked

## Retention and transfer
- q_r1 retention_check order_steps: Dalton, Thomson, Rutherford, Bohr models by description.
- q_r2 retention_check numeric_answer: two drops differ by one electron: 8.0 − 6.4 = 1.6.
- q_r3 transfer_check choose_option: marbles rolled at a hidden object in the dark; a very few bounce straight back: small, hard object.
- q_r4 transfer_check choose_option: argon (40) before potassium (39): ordered by atomic number.

## Misconceptions (candidate)
- misc.atom_solid_sphere: picturing the atom as a solid ball, so expecting no alpha particle to pass through, or none to bounce.
- misc.model_attribution_swap: swapping Thomson's e/m measurement with Millikan's charge measurement, or Rutherford's nucleus with Bohr's energy levels.
- misc.old_models_wrong_discarded: treating an older model as simply wrong and thrown away, instead of improved by new evidence.

## Outstanding issues
- Chemistry CDG v0.1 PROPOSED; alignment provisional third-party.
- Contract cannot hold powers of ten in quantity values: Millikan charges entered as the coefficient of 10⁻¹⁹ C (dimensionless ratio, factor cancels).
- Not taught here (follow-up): Chadwick and the neutron; proton discovery (Goldstein canal rays, Rutherford); e/m value and electron mass calculation; the modern orbital (wave-mechanical) model; Dalton's laws of chemical combination.
- Candidate misconceptions need human review.
- SVG needs a renderer and human diagram review.
