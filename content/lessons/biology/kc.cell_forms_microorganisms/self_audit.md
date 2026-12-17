# Self-audit: kc.cell_forms_microorganisms (lesson.cell_forms_microorganisms, DRAFT)

Validator (final run, both the <OUT> file and the repo copy): PASSED, 0 errors, 0 warnings, 31 REVIEW items. Full output in validator_output.txt.
Size: 15 main scenes in 4 batches, 9 repair scenes, 24 questions, 4 check slots of 4 variants, 4 retention items, 7 original SVG assets.

## AUTHORING_BRIEF section 6 checklist

1. **Re-solve every question from the stem.** Done for all 24. Each key follows from the stem alone: q_p1 cell < tissue < organ < organ system < organism; q_p2 cell; q_f1 colony (hollow ball, alike cells); q_f2 filament (one cell wide, end to end); slot a: Volvox colony, Spirogyra filament, Amoeba unicellular, cheek cell part of a multicellular organism; slot b: each panel labelled from the drawing (single cell, ball of alike cells, row of alike cells, layers of different cells), walkthrough letters computed from the layout in build_lesson.py; slot c: 16 alike cells in jelly = colony, single row of alike cells = filament, ciliate that splits and swims apart = unicellular, leaf skin with guard cells = multicellular; slot d: virus, bacteria, fungi (yeast), protozoa (Amoeba); q_r1 shapes; q_r2 unicellular; q_r3 the "mostly alike, no tissues, colony" statement; q_r4 unicellular fungus.
2. **Check every narration claim.** Checked against standard WAEC/JAMB textbook content: Amoeba (pseudopodia), Paramecium (cilia), Euglena (one flagellum), Chlamydomonas (two flagella) are unicellular and mostly freshwater; Volvox is a hollow ball of hundreds to thousands of Chlamydomonas-like cells joined by cytoplasmic strands, moving as one unit, without tissues; Spirogyra is an unbranched filament, each cell with a nucleus and spiral ribbon chloroplasts; cheek and onion-skin cells exist as part of a multicellular organism; Hydra has stinging, nerve and digestive cells in two layers; bacteria have no true nucleus; viruses are not cells, are DNA or RNA in a protein coat and multiply only inside living cells; measles and polio are viral; yeast is a unicellular fungus that buds; coccus, bacillus, spirillum, vibrio. Two wordings changed during the audit: yoghurt now "some rod-shaped bacteria" (yoghurt also uses round bacteria); "most viruses are much smaller than bacteria" (giant viruses exist). Debatable points are in qa.outstanding_issues (Volvox specialisation, virus envelope and living status, five-group list, Euglena).
3. **Each distractor is wrong and believable.** Yes. Form distractors use the same four options with a question-specific hypothesis (one cell of a colony taken for the organism, colony and filament swapped, cell number alone taken as multicellular, a single specialised cell taken as free-living). Group distractors are specific links (food microbes = bacteria, pond = algae, disease = protozoa). The slot b distractor label was changed from "Organ" to "Virus" because the leaf-tissue panel could be argued to be part of an organ; "Virus" fits no panel because every panel shows cells.
4. **No scene teaches two new ideas.** Checked: each concept scene has one idea (unicellular, colony, filament, multicellular, sorting method, what microbes are, virus not a cell, bacterial shapes). sc_microbes names five groups in one table; it is one idea (the grouping) and the group details are only what the check needs.
5. **Read every speak string aloud.** Done (the validator also enforces words only). Numbers are spelled ("sixteen"); brackets become commas; quote marks dropped; "Q1" is spoken as "Question one". Organism names need TTS lexicon entries (listed in qa).
6. **No mastery text; alignment provisional.** No learner text contains "master". alignment.level is provisional_third_party; sources are the internal CDG coverage matrix only, and the note says official syllabuses were not read.
7. **Output.** Lesson written by build_lesson.py (not hand-typed JSON), copied to content/lessons/biology/kc.cell_forms_microorganisms/lesson.json; SVGs written by the same script to <OUT>/assets/ and content/assets/biology/kc.cell_forms_microorganisms/.

## Other checks against the job brief
- speak words only: enforced by the validator and by asserts in build_lesson.py.
- Contexts: market beads, akara seller, hospital, Enugu gutter, Lagos bakery, garden egg leaf, yoghurt, bread. No slang, neutral feedback. The fictional speaker in q_r3 is given no pronoun.
- Misconceptions: CDG lists none for this KC, so three candidates with status "candidate" (flagged in qa).
- Formats: choose_option (slots a, c, d; faded; probe 2; retention 2 to 4), label_diagram (slot b, q_r1), order_steps (probe 1). Biology classification has no machine-checkable format, so choose_option is used with a rationale; the gap is recorded.
- Warnings: none.

## Asset note (shared folder)
The shared project folder stamps a C2PA provenance block into SVG files after they are saved, so the copies in <OUT>/assets/ no longer match the sha256 in lesson.json. The repo copies in content/assets/biology/kc.cell_forms_microorganisms/ are written straight from build_lesson.py's bytes and do match (the validator checks them). To rebuild: `python3 -I build_lesson.py <repo>/content/assets/biology/kc.cell_forms_microorganisms`.

## Every REVIEW line and what a human must check
- `REVIEW: asset bio.forms_teach: diagram accuracy (labels, units, proportions) needs a human reviewer`
  - Human check: Panel A should read as Chlamydomonas (two flagella, cup-shaped chloroplast), B as a Volvox-like hollow ball, C as Spirogyra (spiral ribbon chloroplasts), D as a leaf-like tissue (flat skin cells over tall cells). Not rendered by the author (no SVG renderer available); geometry checked by coordinates only.
- `REVIEW: asset bio.forms_v1: diagram accuracy (labels, units, proportions) needs a human reviewer`
  - Human check: Amoeba-like single cell (A=filament, B=single cell, C=tissue, D=small colony); filament rotated 12 degrees. Not rendered by the author (no SVG renderer available); geometry checked by coordinates only.
- `REVIEW: asset bio.forms_v2: diagram accuracy (labels, units, proportions) needs a human reviewer`
  - Human check: Paramecium-like single cell (A=tissue, B=colony, C=single cell, D=filament). Not rendered by the author (no SVG renderer available); geometry checked by coordinates only.
- `REVIEW: asset bio.forms_v3: diagram accuracy (labels, units, proportions) needs a human reviewer`
  - Human check: Euglena-like single cell with eyespot and one flagellum (A=colony, B=filament, C=single cell, D=tissue). Not rendered by the author (no SVG renderer available); geometry checked by coordinates only.
- `REVIEW: asset bio.forms_v4: diagram accuracy (labels, units, proportions) needs a human reviewer`
  - Human check: Chlamydomonas-like single cell (A=tissue, B=filament, C=colony, D=single cell). Not rendered by the author (no SVG renderer available); geometry checked by coordinates only.
- `REVIEW: asset bio.bacteria_teach: diagram accuracy (labels, units, proportions) needs a human reviewer`
  - Human check: Coccus, bacillus, spirillum, vibrio in panels A to D; shapes must be recognisable. Not rendered by the author (no SVG renderer available); geometry checked by coordinates only.
- `REVIEW: asset bio.bacteria_ret: diagram accuracy (labels, units, proportions) needs a human reviewer`
  - Human check: Same shapes in a new layout (A=vibrio, B=coccus, C=bacillus, D=spirillum). Not rendered by the author (no SVG renderer available); geometry checked by coordinates only.
- `REVIEW: q_p1 (order_steps): the correct order of a process is a fact for a subject expert to confirm`
  - Human check: Confirm the order cell, tissue, organ, organ system, organism.
- `REVIEW: q_p2 (choose_option): the key and distractors are judgement calls, not computed`
  - Human check: Confirm the key "Cell" is the only defensible answer and each distractor is wrong; check the stem's biology facts.
- `REVIEW: q_f1 (choose_option): the key and distractors are judgement calls, not computed`
  - Human check: Confirm the key "Colonial: a colony of similar cells" is the only defensible answer and each distractor is wrong; check the stem's biology facts.
- `REVIEW: q_f2 (choose_option): the key and distractors are judgement calls, not computed`
  - Human check: Confirm the key "Filamentous: similar cells joined end to end in a thread" is the only defensible answer and each distractor is wrong; check the stem's biology facts.
- `REVIEW: q_a1 (choose_option): the key and distractors are judgement calls, not computed`
  - Human check: Confirm the key "Colonial: a colony of similar cells" is the only defensible answer and each distractor is wrong; check the stem's biology facts.
- `REVIEW: q_a2 (choose_option): the key and distractors are judgement calls, not computed`
  - Human check: Confirm the key "Filamentous: similar cells joined end to end in a thread" is the only defensible answer and each distractor is wrong; check the stem's biology facts.
- `REVIEW: q_a3 (choose_option): the key and distractors are judgement calls, not computed`
  - Human check: Confirm the key "Unicellular: a single, free-living cell" is the only defensible answer and each distractor is wrong; check the stem's biology facts.
- `REVIEW: q_a4 (choose_option): the key and distractors are judgement calls, not computed`
  - Human check: Confirm the key "Part of a multicellular organism" is the only defensible answer and each distractor is wrong; check the stem's biology facts.
- `REVIEW: q_b1 (label_diagram): which label belongs on which part is a fact for a subject expert to confirm`
  - Human check: Render the SVG; confirm each label fits its panel and the distractor label fits none.
- `REVIEW: q_b2 (label_diagram): which label belongs on which part is a fact for a subject expert to confirm`
  - Human check: Render the SVG; confirm each label fits its panel and the distractor label fits none.
- `REVIEW: q_b3 (label_diagram): which label belongs on which part is a fact for a subject expert to confirm`
  - Human check: Render the SVG; confirm each label fits its panel and the distractor label fits none.
- `REVIEW: q_b4 (label_diagram): which label belongs on which part is a fact for a subject expert to confirm`
  - Human check: Render the SVG; confirm each label fits its panel and the distractor label fits none.
- `REVIEW: q_c1 (choose_option): the key and distractors are judgement calls, not computed`
  - Human check: Confirm the key "Colonial: a colony of similar cells" is the only defensible answer and each distractor is wrong; check the stem's biology facts.
- `REVIEW: q_c2 (choose_option): the key and distractors are judgement calls, not computed`
  - Human check: Confirm the key "Filamentous: similar cells joined end to end in a thread" is the only defensible answer and each distractor is wrong; check the stem's biology facts.
- `REVIEW: q_c3 (choose_option): the key and distractors are judgement calls, not computed`
  - Human check: Confirm the key "Unicellular: a single, free-living cell" is the only defensible answer and each distractor is wrong; check the stem's biology facts.
- `REVIEW: q_c4 (choose_option): the key and distractors are judgement calls, not computed`
  - Human check: Confirm the key "Part of a multicellular organism" is the only defensible answer and each distractor is wrong; check the stem's biology facts.
- `REVIEW: q_d1 (choose_option): the key and distractors are judgement calls, not computed`
  - Human check: Confirm the key "Viruses" is the only defensible answer and each distractor is wrong; check the stem's biology facts.
- `REVIEW: q_d2 (choose_option): the key and distractors are judgement calls, not computed`
  - Human check: Confirm the key "Bacteria" is the only defensible answer and each distractor is wrong; check the stem's biology facts.
- `REVIEW: q_d3 (choose_option): the key and distractors are judgement calls, not computed`
  - Human check: Confirm the key "Fungi" is the only defensible answer and each distractor is wrong; check the stem's biology facts.
- `REVIEW: q_d4 (choose_option): the key and distractors are judgement calls, not computed`
  - Human check: Confirm the key "Protozoa" is the only defensible answer and each distractor is wrong; check the stem's biology facts.
- `REVIEW: q_r1 (label_diagram): which label belongs on which part is a fact for a subject expert to confirm`
  - Human check: Render the SVG; confirm each label fits its panel and the distractor label fits none.
- `REVIEW: q_r2 (choose_option): the key and distractors are judgement calls, not computed`
  - Human check: Confirm the key "Unicellular: a single, free-living cell" is the only defensible answer and each distractor is wrong; check the stem's biology facts.
- `REVIEW: q_r3 (choose_option): the key and distractors are judgement calls, not computed`
  - Human check: Confirm the key "Volvox cells are mostly alike and not organised into tissues, so Volvox is a colony." is the only defensible answer and each distractor is wrong; check the stem's biology facts.
- `REVIEW: q_r4 (choose_option): the key and distractors are judgement calls, not computed`
  - Human check: Confirm the key "A unicellular fungus" is the only defensible answer and each distractor is wrong; check the stem's biology facts.
