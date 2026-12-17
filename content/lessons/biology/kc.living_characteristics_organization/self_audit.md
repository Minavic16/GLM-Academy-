# Self-audit: lesson.living_characteristics_organization (v1.1, DRAFT)

Validator (OUT copy and repo copy): PASSED, 0 errors, 0 warnings, 23 REVIEW lines. `validate_all.py` also lists the repo copy as ok.

## AUTHORING_BRIEF section 6 checklist

1. **Re-solve every question from the stem.** Done for all 24 (keys below). Each choose_option has exactly one defensible answer; each order_steps has one order. q_r3 is recomputed by the script and the validator: 0.9 g − 0.6 g = 0.3 g; distractors 3.0 g (fresh mass 8.0 − 5.0), 1.5 g (0.6 + 0.9), 0.9 g (final dry mass), each proved by its `error_expression`.
   Keys: p1 mango tree; p2 cells; f1 shoot system; f2 organ; a1 excretion; a2 respiration; a3 growth; a4 nutrition; b1 to b4 cell, tissue, organ, system, organism chains; c1 heart; c2 xylem; c3 tissue; c4 organ; d1 to d4 the "is wrong, ... not living / fully living" reply; r1 cell, tissue, organ, system, organism; r2 leaf and kidney; r3 0.3 g; r4 took in food, grew, produced copies.
2. **Check every narration claim.** All are standard WAEC/JAMB textbook statements: seven characteristics (MR NIGER); growth = permanent increase in size and dry mass; excretion = removal of wastes made in the body (urea, carbon dioxide); respiration is energy release in cells, not breathing; cell is the basic unit of life; Amoeba is unicellular and feeds, moves and reproduces; tissue = similar cells, one job; organ = different tissues together (heart, leaf with epidermis, palisade, xylem, phloem); circulatory system = heart and blood vessels; plant root and shoot systems; plants move parts (shoots bend towards light), make their own food and lose waste gases through leaf pores. Simplifications are listed in `qa.outstanding_issues` (mule, xylem as a complex tissue, plant excretion).
3. **Each distractor is wrong and believable.** Each carries a "Possible:" hypothesis tied to a specific error (tissue/organ swap, one characteristic as proof, breathing for respiration, fresh mass for dry mass, etc.). Concern for checkers: in slot_d the keyed reply is the longest option in two variants (d2, d3); a test-wise learner could use length.
4. **One idea per scene.** sc_seven presents the list of seven as one idea (a checklist); definitions are short and tied to the goat table. Other scenes hold one idea each (all seven needed; plants differ; cell; tissue; organ; system; worked chain). No scene over 120 narration words; no segment over 45; captions at or under 25 words (all checked by the build script and validator).
5. **`speak` read aloud.** No digits or symbols (validator enforced). Numbers in q_r3 are spoken ("zero point six grams"). "MR NIGER" is spoken as letters then a word; flagged for a TTS lexicon entry. Arrows and "?" appear only in `display`.
6. **No mastery, alignment provisional.** No learner text contains "master" (validator). `alignment.level = provisional_third_party`; the note says no official document was read. Lesson ends in "checked_today".
7. **Output.** lesson.json written by `build_lesson.py`; plan.md, validator_output.txt and this audit alongside.

## Other rules from LESSON_JOB.md
- Formats: choose_option (18), order_steps (5: four in slot_b, one with sequence options for retention), choose_value (1). choose_option is used only for concept items no checkable format fits; there is no SVG asset, so no label_diagram.
- Contexts: goat in the compound, okada, generator, mango tree, maize, bean seedlings in Ibadan, stream near Enugu, carpenters in Aba, house in Enugu. No slang, neutral feedback.
- Fictional names (Ada, Emeka, Bola, Musa) are used without pronouns.
- Misconceptions: one accepted from the CDG; three candidates flagged for human review.
- Size: 14 scenes in 4 batches, 24 questions, 4 check slots of 4 variants (one non-routine), 8 repairs, 4 retention items.

## Every REVIEW line and what a human must check
- q_p1, q_p2 (choose_option): probe keys; confirm the flame and wooden table distractors are fair for JSS prior knowledge.
- q_f1, q_f2 (choose_option): leaf is an organ; the leaf's system is the shoot system.
- q_a1 to q_a4 (choose_option): urea removal = excretion; energy release from glucose in cells = respiration ("breathing" is a distractor); dry mass increase = growth; leaf making glucose = nutrition.
- q_b1 to q_b4 (order_steps): confirm the level names in each chain: nerve cell / nervous tissue / brain / nervous system / dog; stomach lining cell / lining tissue / stomach / digestive system / cow; root hair cell / root epidermis / root / root system / maize plant; air sac lining cell / air sac lining tissue / lung / respiratory system / goat.
- q_c1 to q_c4 (choose_option): heart is an organ; xylem is a tissue (complex tissue); similar contracting gut cells form a tissue; kidney is an organ.
- q_d1 to q_d4 (choose_option): the keyed replies are the scientifically correct judgements; check that no distractor is also defensible (d1 option c reaches the right conclusion by a wrong rule, and is keyed wrong for that reason).
- q_r1 (order_steps): order of levels.
- q_r2, q_r4 (choose_option): leaf and kidney are both organs; feeding, growing and reproducing is the strongest evidence of life.
- Not a REVIEW line but needs a human: all narration claims in scenes and repairs (biology facts cannot be machine-checked), the realism of the q_r3 seedling masses, and whether the goat and okada anchors suit the target learners.
