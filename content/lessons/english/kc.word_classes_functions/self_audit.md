# Self-audit: lesson.word_classes_functions (english, quira.lesson.v1.1, DRAFT)

Validator: PASSED, 0 errors, 0 warnings, 24 REVIEW items (both the `<OUT>` file and the repo copy; see validator_output.txt).
Size: 14 main scenes in 4 batches, 8 repair scenes, 24 questions, 4 check slots x 4 variants, 4 retention items.
Formats: choose_option (12), passage_comprehension (5), error_correction (5), cloze (2). Probe 2, faded 2, check 16, retention/transfer 4.

## AUTHORING_BRIEF section 6, item by item

1. **Re-solve every question from the stem.** Done blind from the stems:
   - q_p1 bought; q_p2 new.
   - q_f1 fast = adverb (describes drove); q_f2 gap g1 = quietly (describes enter).
   - q_a1 neatly = adverb; q_a2 heavy = adjective; q_a3 plant = verb (follows will); q_a4 Honesty = noun.
   - q_b1 "Please light the lamp before dark." (verb); q_b2 "The pupils ran round the field." (preposition); q_b3 "Chinedu sings well." (adverb); q_b4 "We went home after the bell rang." (conjunction).
   - q_c1 careful -> carefully; q_c2 advise -> advice; q_c3 bad -> badly; q_c4 clearly -> clear.
   - q_d1 before (+ sunrise) = preposition; q_d2 After (+ the rain stopped) = conjunction; q_d3 them = pronoun; q_d4 Ah = interjection.
   - q_r1 yesterday = adverb; q_r2 gap g2 = decision; q_r3 during = preposition; q_r4 happily -> happy.
   All match the keys. Key positions were spread with a fixed-seed shuffle (class-naming items keep the order Noun, Verb, Adjective, Adverb).
2. **Narration claims.** Checked: noun names person/place/thing/idea; "most nouns can follow the" (hedged: proper nouns often do not); verb = action or state, changes with time, follows will; adjective describes a noun; adverb describes a verb, adjective or adverb and answers how/when/where/how much; "fast", "well" adverbs, "friendly" adjective; pronoun stands for a noun (list of personal pronouns only); preposition before a noun or pronoun; conjunction joins words or clauses; before/after can be either, decided by what follows; interjection shows sudden feeling and stands apart; light = verb/noun/adjective in the three sentences; round = preposition in "walked round the field" (around/across swap); hard = adverb in "works hard", adjective in "a hard question"; advise verb, advice noun. "Many words, such as quickly, usually work in one class only" is hedged.
3. **Distractors wrong and believable.** Each distractor is a real class or form that the word or sentence does NOT have here, and each maps to a named error (-ly rule, word-has-one-class, describer-is-adjective, noun-versus-pronoun, "tells when so adverb", picks the nearby noun). Error-correction distractors are other forms of the same root that keep the wrong class (care, carefulness, more careful; advices, advised, advising; badness, very bad; clarity, clearing; happiness, happiest). I avoided distractors that would also be grammatical (e.g. "played worse", "worst").
4. **One new idea per scene.** Yes, with two judgement calls a reviewer should look at: sc_describe teaches adjective and adverb together, as ONE decision rule ("name a describer by what it describes"); sc_linkers teaches preposition and conjunction together, as ONE decision rule ("tell linkers apart by what follows"). I chose this because the contrast is the idea the exams test. sc_feeling is the only scene for interjection.
5. **speak read aloud.** The validator enforces words-only speak (passed). Digits are spelt out (seven in the morning, gap one). "-ly" is spoken as "l y ending". Gaps are spoken as "blank one" / "blank two". Names need TTS lexicon entries: Ngozi, Ifeoma, Chinedu, Okafor, Ogbete, Kunle, Kemi, Emeka, Bola, Tunde, and the word okada.
6. **No mastery; alignment honest.** No learner text contains "master" (validator check passed). `alignment.level = provisional_third_party`; the official JAMB and WAEC syllabuses were not read; this is stated in alignment.note and qa.outstanding_issues.
7. **Output.** The lesson is written by build_lesson.py (run with `python3 -I build_lesson.py`), not typed as JSON. Status DRAFT. No assets (no SVG was needed). All passages are original.

Other brief rules: contexts are Nigerian (Enugu, Ogbete Market, okada, naira, inter-house sports, generator, maize, school library); neutral feedback ("Correct." / "Not quite. ..."); no slang; three escalating hints per question; every question has a walkthrough; every incorrect option has a "Possible:" hypothesis.

Repairs: every concept scene (sc_noun, sc_verb, sc_describe, sc_pronoun, sc_linkers, sc_feeling, sc_switch) and sc_worked has one repair in a different representation (substitution_test, concrete_case, contrast_examples, passage_reread, process_flow, symbolic_walkthrough).

## REVIEW lines (24) and what a human must check

The validator cannot prove an English grammar call. For every item below, a human (and both checker models) must confirm (a) the key is the only correct answer, (b) every distractor is wrong in this sentence, (c) the "Possible:" hypothesis is a fair reading of the error.

| Item | Format | Human check |
|---|---|---|
| q_p1 | choose_option | "bought" is the only word telling what Emeka did. |
| q_p2 | choose_option | "new" is the only word telling what kind of radio ("a" is not a describer of kind). |
| q_f1 | choose_option | "fast" in "drove fast" is an adverb, not an adjective. |
| q_f2 | cloze | "quietly" is the only acceptable word; "quiet" as a flat adverb is not accepted at WAEC/JAMB level. |
| q_a1 | choose_option | neatly = adverb. |
| q_a2 | choose_option | heavy = adjective. |
| q_a3 | choose_option | plant = verb in "will plant maize". |
| q_a4 | choose_option | Honesty = noun (abstract). |
| q_b1 | choose_option | Only "Please light the lamp before dark." uses light as a verb; "more light" is a noun. |
| q_b2 | choose_option | "ran round the field" = preposition (British/Nigerian usage); "Round the price..." = verb; "second round" = noun; "round table" = adjective. |
| q_b3 | choose_option | "sings well" = adverb; "is well now" = adjective (healthy); "The well" = noun; "well up" = verb. |
| q_b4 | choose_option | "after the bell rang" = conjunction; "after the lesson" = preposition; "soon after" = adverb (traditional grammar; confirm house view). |
| q_c1 | error_correction | careful is the error; carefully the correction. |
| q_c2 | error_correction | advise is the error; advice the correction; "advices" is wrong (uncountable). |
| q_c3 | error_correction | bad is the error; badly the correction. |
| q_c4 | error_correction | clearly is the error after "was very"; clear the correction. |
| q_d1 | passage_comprehension | "before sunrise" = preposition. |
| q_d2 | passage_comprehension | "After the rain stopped" = conjunction (subordinating). |
| q_d3 | passage_comprehension | "them" = pronoun (some keys might say "object pronoun"; still pronoun). |
| q_d4 | passage_comprehension | "Ah" = interjection. |
| q_r1 | choose_option | "yesterday" keyed as adverb of time; some grammars call it a noun used adverbially. Confirm the exam-standard answer. |
| q_r2 | cloze | "decision" is the only acceptable word after "The librarian's". |
| q_r3 | passage_comprehension | "during the storm" = preposition. |
| q_r4 | error_correction | happily is the error; happy the correction. |

## Things a human must also check
- The anchor (a teacher who is "the driver" in the morning and "the referee" at inter-house sports) is familiar and fair to learners.
- The candidate misconceptions (misc.ly_means_adverb, misc.word_has_one_class, misc.describer_is_adjective): the CDG lists none for this KC.
- House view on the classification scheme: the lesson uses the traditional eight parts of speech and keeps articles, determiners and possessives (the, a, my, his, this) out of all questions.
- Scope: the follow-up list in qa.outstanding_issues (noun sub-classes, verb types, gerunds and participles, pronoun types, determiners) is not taught here.
- The app must render comparison_pair and symbolic_steps for sentences (they were designed for maths) and text_highlight / table / process_flow for English.
