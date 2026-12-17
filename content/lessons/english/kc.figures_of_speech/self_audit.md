# Self-audit: lesson.figures_of_speech (kc.figures_of_speech, English, quira.lesson.v1.1)

Validator (final run, both the OUT copy and the repo copy `content/lessons/english/kc.figures_of_speech/lesson.json`): **PASSED, 0 errors, 0 warnings, 24 REVIEW lines.** Full output in `validator_output.txt`.

Size: 14 main scenes in 4 batches, 8 repair scenes, 24 questions (2 probe, 2 faded, 16 check, 4 retention), 4 check slots × 4 variants (slot_d non-routine), 9 original passages. Main narration about 6.2 minutes.

Formats used: choose_option (12), passage_comprehension (6), error_correction (4), cloze (2). Visual templates: text_card, comparison_pair, table, process_flow, text_highlight.

## AUTHORING_BRIEF section 6 checklist

1. **Re-solve every question from the stem.** Done for all 24, without looking at the key first:
   - q_p1 "complained" tells what the lorry did → verb. q_p2 gap describes "voice" in "as … as" → adjective "sweet".
   - q_f1 coughed/grumbled are human actions given to a machine, no like/as → personification. q_f2 → rough, uneven noises before it started (supported by "for a full minute before it finally started").
   - slot_a: cold stare / heart of our town / drowning in homework / lit a fire in the players' hearts are the only sentences not true word for word; each distractor is a literal use of the same word.
   - slot_b: "as stubborn as a goat" → simile; "principal is a lion" → metaphor; "gate cried out in pain as Musa pushed it" → personification ("as" = while); "jollof rice to feed the whole of Lagos" → hyperbole.
   - slot_c: like a bullet → started very fast; market was an anthill → very crowded and busy (supported by "moved in every direction"); lights stayed awake until two → students studied late (supported by "yawning over their tea"); mountain of homework → very large amount (supported by "my weekend has gone").
   - slot_d: moon smiled → personification (not simile: no like/as); eats like a hungry lion → simile (not metaphor); eyes were two shining stars → metaphor (not simile); told you a thousand times → hyperbole (not personification).
   - q_r1 farm is a green carpet → metaphor. q_r2 as busy *as* a bee. q_r3 "kills every germ in the world" → exaggeration to sell (hyperbole). q_r4 only "glared angrily" gives the sun a human action and feeling → personification.
   Every key matched my re-solve.
2. **Check every narration claim.** Checked: definitions of literal/figurative, simile, metaphor, personification, hyperbole follow standard WAEC/JAMB textbook wording. "as" in "as we walked to school" is a conjunction meaning while (true). "Chika looks like her mother" is a literal comparison (true). Hyperbole repair: one reminder a minute, a million minutes = 694.4 days = 1.90 years, computed in `build_lesson.py` and asserted ("about six hundred and ninety four days", "nearly two years" are true). Jos mornings are cold in December (harmattan; true, mild claim).
3. **Each distractor is wrong and believable.** Yes. Literal-use distractors in slot_a are true word for word. Figure-name distractors each carry a specific hypothesis (e.g. "as" read as a comparison signal in q_b3; any figure called "metaphor"). Meaning distractors are the word-for-word reading, a reversed meaning, or a feature of the picture that the passage does not use. All hypotheses start with "Possible:".
4. **No scene teaches two new ideas.** One idea each: literal test; simile; metaphor (contrasted with simile, which was already taught); de-anchor limits; personification; hyperbole; finding meaning. The worked scene applies, it does not add.
5. **Every `speak` read aloud.** Words only (validator and build script both enforce: no digits or symbols). Gaps are spoken as "blank". Quoted sentences in stems are spoken without quote marks. "o'clock" and possessives are kept, which TTS handles.
6. **No mastery text; alignment provisional.** No learner-facing string contains "master" (validator and build script). No "just/easy/obviously/simply". `alignment.level = provisional_third_party`; status DRAFT; the summary says "I will bring this back later", the lesson ends in checked_today.
7. **Output.** The lesson is written by `build_lesson.py` (not hand-typed); lesson.json copied to the repo lesson folder. No other repo file touched; no asset was needed.

Other rules from the job brief:
- All passages and sentences are original (written for this lesson), Nigerian contexts (Mama, market in Enugu, generator, harmattan, jollof rice, Jos, hostel, inter-house sports). No past-question, novel, poem or textbook text.
- Misconceptions: the CDG lists none for this KC, so three `candidate` misconceptions were written and flagged for human review in `qa.outstanding_issues`.
- Repairs: every core concept scene has at least one repair in a different representation (sc_literal_test ×2, sc_simile, sc_metaphor, sc_personification, sc_hyperbole, sc_meaning, sc_worked).
- Warnings: none to justify.
- choose_option use (12 of 24): justified. No checkable v1.1 format can express "which sentence is figurative" or "name the figure"; every choose_option has a rationale. The gap is recorded in `qa.outstanding_issues` (proposed `classify_span` format).

## REVIEW lines (24) and what a human must check

All English keys are judgement calls the code cannot prove. For each, a human English reviewer (and both checker models) must confirm the key is the single best answer and every distractor is wrong.

| REVIEW item | What to check |
|---|---|
| q_p1 (choose_option) | "complained" in the lorry sentence is a verb; adjective/noun/adverb are wrong. |
| q_p2 (cloze) | Only "sweet" fits "Her voice was as ___ as honey"; sweetly/sweetness/sweeten do not. |
| q_f1 (choose_option) | "The tired generator coughed and grumbled…" is personification, not simile/metaphor/hyperbole. Confirm machine-noise personification is accepted for JAMB/WAEC. |
| q_f2 (passage_comprehension) | "rough, uneven noises before it started properly" is the best meaning; support quote "coughed and grumbled". |
| q_a1 (choose_option) | Only "a cold stare" is figurative; the pot, freezer and Jos sentences are literal. |
| q_a2 (choose_option) | Only "the heart of our town" is figurative. |
| q_a3 (choose_option) | Only "drowning in homework" is figurative. |
| q_a4 (choose_option) | Only "lit a fire in the players' hearts" is figurative; "Keep the kerosene far away from the fire" is literal. |
| q_b1 (choose_option) | "as stubborn as a goat" is a simile (not hyperbole). |
| q_b2 (choose_option) | "Our principal is a lion when students come late" is a metaphor. |
| q_b3 (choose_option) | "The rusty gate cried out in pain as Musa pushed it open" is personification; "as" means while, so not a simile. |
| q_b4 (choose_option) | "enough jollof rice to feed the whole of Lagos" is hyperbole only (no simile or metaphor reading). |
| q_c1 (passage_comprehension) | "started the race very fast" is the best meaning of "shot off the starting line like a bullet". |
| q_c2 (passage_comprehension) | "very crowded and busy" is the best meaning of "the market was an anthill". |
| q_c3 (passage_comprehension) | "the students kept their lights on and studied late into the night" is the best meaning; check the inference "studied" is acceptable (exam week, yawning next morning). |
| q_c4 (passage_comprehension) | "a very large amount of homework"; note "a mountain of homework" is both metaphor and exaggeration, which does not affect a meaning question. |
| q_d1 (error_correction) | The wrong word is the label "simile"; the correction "personification" is right. |
| q_d2 (error_correction) | "metaphor" is wrong for "Tunde eats like a hungry lion"; correction "simile". |
| q_d3 (error_correction) | "simile" is wrong for "the baby's eyes were two shining stars"; correction "metaphor". |
| q_d4 (error_correction) | "personification" is wrong for "I have told you this a thousand times"; correction "hyperbole". Also check the corrected wording "is a personification / is a hyperbole" reads acceptably. |
| q_r1 (choose_option) | "My father's farm is a green carpet in the rainy season" is a metaphor. |
| q_r2 (cloze) | "as" is the only right word in "as busy ___ a bee"; like/than/that are wrong. |
| q_r3 (passage_comprehension) | "To exaggerate how well the soap cleans, so that people will buy it" is the best answer; the advert is invented and names no real brand. |
| q_r4 (choose_option) | Only "The afternoon sun glared angrily at the farmers." is personification; the others are simile, metaphor, hyperbole. |

Also for the human: the candidate misconceptions, the anchor ("This house is a market!") as a familiar home saying, the de-anchor wording, and the scope decision (four core figures; others listed in `qa.outstanding_issues` for a follow-up lesson).
