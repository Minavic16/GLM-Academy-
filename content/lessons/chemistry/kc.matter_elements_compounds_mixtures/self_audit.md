# Self-audit: lesson.matter_elements_compounds_mixtures (quira.lesson.v1.1, DRAFT)

Validator: `PASSED: 0 errors, 0 warnings, 19 items for human review` on both `<OUT>/lesson.json` and the repo copy (`validator_output.txt`). `test_validator.py`: 35 tests OK.
Size: 14 main scenes in 4 batches, 8 repair scenes, 25 questions, 4 check slots × 4 variants, 5 retention items.
Formats: choose_option (16), choose_value (4), numeric_answer (3), label_diagram (1), order_steps (1).

## AUTHORING_BRIEF section 6 checklist

1. **Re-solve every question from the stem.** Done.
   - q_p1 light; q_p2 same substance in three states; q_f1 chemical (black solid not sweet); q_f2 21 ÷ 7 = 3, 3 × 4 = 12 g.
   - Slot A: salt (NaCl) compound; copper element; air mixture; CO₂ compound. Slot B: kerosene chemical; dissolving salt physical; rusting chemical; drying physical. Slot C: c1 mixture, c2 compound, c3 compound, c4 mixture: the keyed reply in each is the only one with the right type and a true reason.
   - Slot D (recomputed by the validator): 5 × 16/2 = 40; 9 × 8/3 = 24; 12 × 2/3 = 8; 18 × 8/9 = 16 g. Each ratio is asserted in `build_lesson.py` against H 1, C 12, O 16, Mg 24, Al 27 (2:16, 12:32, 24:16, 54:48).
   - q_r1 A element, B compound, C mixture of two elements, D mixture of an element and a compound (geometry checked: only the intended circles touch). q_r2 20 ÷ 5 × 2 = 8 g. q_r3 rotting yam. q_r4 dissolve, filter, evaporate, collect. q_r5 50 − 18 = 32 g.
2. **Check every narration claim.** All are standard WAEC/JAMB textbook statements. Claims that are simplifications or depend on conditions are listed under REVIEW below: FeS not attracted by a magnet (true at about 7:4 by mass, which the lesson states), "mixtures usually form with little or no heat change" (worded "usually"), "about one hundred and eighteen elements are known" (true as of 2026), water "puts out fire" (everyday sense).
3. **Each distractor is wrong and believable.** Slot D distractors each carry an `error_expression` that the validator recomputes (inverted ratio, whole-compound mass, same difference). Concept distractors each name a specific error in `possible_interpretations` ("Possible: ..."), tied to the four candidate misconceptions where relevant. No option is a joke option. Slot B and C distractors that state a true fact (for example "water can be split into hydrogen and oxygen") draw the wrong conclusion from it, so they stay wrong.
4. **No scene teaches two new ideas.** Element, compound, fixed ratio, mixture, comparison, change are separate scenes. sc_compare gathers ideas already taught (no new idea, except the heat-change row, which is one extra feature). rp_element_particles adds the side note that oxygen's atoms come in pairs; it clarifies the element idea and is not a new concept.
5. **Speak strings read aloud.** The validator enforces words only (no digits or symbols). Iron(II) is spoken "iron two"; decimals "zero point six two five grams". First letters capitalised. Quoted claims in slot C use curly quotes on screen and no quotes in speak.
6. **No mastery claims; alignment provisional.** No learner text contains "master" (validator check). `alignment.level = provisional_third_party`; the note states third-party syllabus copies only and that the Chemistry CDG v0.1 is PROPOSED and not yet approved by the owner.
7. **Output.** lesson.json built by `build_lesson.py` (not hand-typed).

## REVIEW lines from the validator (19) and what a human must check

| REVIEW item | What to check |
|---|---|
| asset chem.particle_boxes | The four particle boxes show what the labels say: A one kind of atom, unjoined; B identical joined pairs; C two kinds unjoined; D unjoined light atoms plus joined pairs. Dark and light circles must be easy to tell apart on a phone. |
| q_p1 | Light as "not matter" (Basic Science convention). Air, steam, sand are matter. |
| q_p2 | Ice, water, steam are one substance in three states; the "mixture of states" distractor is wrong in chemistry's sense. |
| q_f1 | Heating sugar (charring) is a chemical change; black solid and steam are new substances. |
| q_a1 | Common salt is a compound; sea water and air mixtures; sodium an element. |
| q_a2 | Copper element; brass an alloy (mixture); kerosene a mixture of hydrocarbons; CO₂ compound. |
| q_a3 | Air a mixture; oxygen and sulphur elements; CO₂ compound. |
| q_a4 | CO₂ compound; carbon and oxygen elements; air mixture. |
| q_b1 | Burning kerosene gives CO₂ and water (chemical). |
| q_b2 | Dissolving salt is physical; evaporation recovers it. |
| q_b3 | Rusting is chemical; it is slow and needs no flame. |
| q_b4 | Drying clothes (evaporation) is physical. |
| q_c1 | Salt water a mixture (any amount; salt recovered by evaporation). |
| q_c2 | Water a compound (fixed ratio, new properties). |
| q_c3 | Heated iron + sulphur gives iron(II) sulphide, not attracted by a magnet when the masses are about 7:4. |
| q_c4 | Air a mixture; liquid air separated by fractional distillation. |
| q_r1 (label_diagram) | Labels match boxes A to D. Note: "mixture of an element and a compound" is reached by the definition of a mixture but is not shown in a main scene; confirm it is fair for a retention item. |
| q_r3 | Rotting yam chemical; melting shea butter, oil setting in harmattan cold, grinding pepper physical. |
| q_r4 (order_steps) | Salt from sand: dissolve, filter, evaporate filtrate, collect salt. |

## Warnings
None.

## Other notes for the reviewer
- The project-files folder adds a C2PA provenance manifest to SVG files saved there, so `<OUT>/assets/particle_boxes.svg` (sha256 a1c2365f...) differs from the repo copy. The lesson's declared hash (f6c6bf31...) matches the repo copy at `content/assets/chemistry/kc.matter_elements_compounds_mixtures/particle_boxes.svg`, which the validator checked. `build_lesson.py` writes both from the same source.
- No hook question; the hook uses `predict` only (as in the gold lesson).
- Slot D variant d4 was changed from iron(II) sulphide (earlier plan) to aluminium oxide, so it does not repeat the faded item.
- All `qa.outstanding_issues` (16 lines) are in lesson.json.
