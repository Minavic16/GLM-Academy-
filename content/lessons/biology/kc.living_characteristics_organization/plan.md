# Plan: kc.living_characteristics_organization (Biology, contract quira.lesson.v1.1)

KC: Characteristics of living things and levels of organisation. CDG v0.4 (ACCEPTED), domain Variety of Organisms, task model tm.classify_living_levels, methods hierarchy_cell_to_organism and diagnostic_life_processes. No prerequisite KC. Priority medium (JAMB rank 28; 12 high-priority KCs depend on it). Syllabus row: JAMB 1 "Living organisms (cells, levels of organisation)", tagged J and W (third-party sites only).

## Objectives
- O1 (understand): Use the seven characteristics (movement, respiration, nutrition, irritability, growth, excretion, reproduction) to decide whether something is living; one or two look-alikes are not proof.
- O2 (remember): Name and order the levels: cell, tissue, organ, system, organism.
- O3 (analyze): Classify a structure as cell, tissue, organ or system; tell a tissue (similar cells, one job) from an organ (different tissues together).

## Probe (JSS Basic Science prior knowledge; no prerequisite KC, so no detour)
- q_p1: which is living? mango tree | wooden table | rain | flame of a firewood fire.
- q_p2: tiny living units that build plant and animal bodies? cells | organs | bones | seeds.

## Hook (optional)
Okada: moves, takes in petrol, burns it with air, gives out smoke. Living? Prediction revealed at once (no); reasons given in sc_all_seven.

## Anchor and its limits
Goat in the compound: walks, eats, breathes, runs from a barking dog, kid grows, gives birth, passes urine, breathes out carbon dioxide. Dung not used (egestion, not excretion).
De-anchor (sc_deanchor): plants show the characteristics differently (move parts towards light, make their own food, lose waste gases through leaf pores and wastes with falling leaves); the goat does not show what it is built from, which leads into the levels.

## Scenes (14 main, 4 batches)
b1 sc_probe, sc_hook, sc_anchor | b2 sc_seven (the seven, goat table), sc_all_seven (all seven needed; okada table), sc_deanchor, sc_cell (basic unit; Amoeba vs goat) | b3 sc_tissue (similar cells, one job: muscle tissue, epidermis), sc_organ (different tissues: heart, leaf; tissue vs organ table, CDG misconception), sc_system (circulatory; root and shoot systems; full ladder), sc_worked (heart muscle cell to human, each step justified, links to probe q_p2) | b4 sc_faded (palisade cell, palisade tissue, leaf, ?, mango tree; q_f1 shoot system, q_f2 leaf = organ), sc_check, sc_summary.

## Check slots (4 variants each; questions_required 4)
- slot_a stage 2 routine choose_option: name the characteristic (urea in urine = excretion; energy from glucose in cells = respiration, distractor "breathing"; dry mass increase = growth; leaf making glucose = nutrition).
- slot_b stage 2 routine order_steps (drag order, items scrambled): dog nervous chain, cow stomach chain, maize root chain, goat lung chain.
- slot_c stage 3 routine choose_option: which is an organ (heart); which is a tissue not an organ (xylem); level of similar contracting gut cells (tissue); level of the kidney (organ).
- slot_d stage 7 NON-ROUTINE choose_option, evaluate a claim: growing crystals; generator with three look-alikes; "plants do not walk"; dead goat still made of cells.

## Repairs (8, each a different representation from its scene)
sc_seven: rp_hen (concrete_case), rp_mrniger (symbolic_walkthrough, MR NIGER) | sc_all_seven: rp_stone_bean (substitution_test) | sc_cell: rp_amoeba_goat (contrast_examples) | sc_tissue: rp_carpenters (analogy, limit stated) | sc_organ: rp_tissue_organ (contrast_examples: muscle tissue/heart, xylem/stem, epidermis/leaf) | sc_system: rp_house (analogy, blocks to house, limit stated) | sc_worked: rp_zoom (diagram, top-down zoom).

## Retention and transfer
- q_r1 retention, order_steps with sequence options (tissue/organ swap, system below organ, tissue below cell).
- q_r2 retention, choose_option: both organs = leaf and kidney.
- q_r3 transfer, choose_value (computed in build_lesson.py): seedling fresh 5.0 to 8.0 g, dry 0.6 to 0.9 g; growth = 0.3 g. Distractors 3.0 g (fresh mass), 1.5 g (added), 0.9 g (final dry mass), each with error_expression.
- q_r4 transfer, choose_option: strongest evidence of life for an unknown object on a wet rock (feeds, grows, reproduces).

## Misconceptions
misc.tissue_vs_organ_confusion (accepted, CDG). Candidates for human review: one characteristic proves life; plants not fully living; respiration is breathing.

## Outstanding issues
See lesson.json qa.outstanding_issues (no detour, deferred content, simplifications to confirm, templates to implement, no label_diagram asset, reviews pending).
