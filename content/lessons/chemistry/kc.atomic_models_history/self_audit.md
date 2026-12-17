# Self-audit: lesson.atomic_models_history (DRAFT, quira.lesson.v1.1)

Validator: 0 errors, 0 warnings, 19 REVIEW items (see validator_output.txt; both the <OUT> copy and the repo copy pass).
Size: 14 main scenes in 4 batches, 8 repair scenes, 24 questions, 4 check slots (16 variants), 4 retention items.
Formats: choose_option (17), numeric_answer (6), order_steps (1).

## AUTHORING_BRIEF section 6 checklist

1. **Re-solve every question from the stem.** Done for all 24 (listing printed from lesson.json and read without keys in mind).
   - Millikan items (q_f2, q_c1 to q_c4): 6.4/1.6 = 4, 8.0/1.6 = 5, 9.6/1.6 = 6, 11.2/1.6 = 7, 3.2/1.6 = 2. Computed in build_lesson.py (asserts whole numbers) and re-computed by the validator. q_r2: 8.0 − 6.4 = 1.6 (asserted and validated).
   - Concept keys: q_a1 Rutherford; q_a2 charge on the electron; q_a3 J. J. Thomson; q_a4 atomic number; q_b1 empty space; q_b2 tiny dense positive centre; q_b3 only very few bounced back; q_b4 some bounced back; q_d1 indivisible; q_d2 same mass; q_d3 rearranged in chemical reactions; q_d4 never change into another element; q_r1 Dalton, Thomson, Rutherford, Bohr; q_r3 small and hard; q_r4 atomic number (Ar 18, K 19); q_p1 oxygen; q_p2 chemically joined in a fixed ratio; q_f1 tiny centre with almost all the mass. All agree with the keys.
   - One fix made during the audit: q_d3 first said "still accepted for chemical reactions", which would have made "atoms of one element can never change into another" also true. Stem changed to "still accepted today".
2. **Check every narration claim.** Standard WAEC/JAMB textbook facts only: Dalton's postulates (early 1800s); Thomson 1897, cathode rays bent towards the positive plate, same particles from every cathode metal, charge-to-mass ratio, plum-pudding model; Millikan oil drops, charges whole-number multiples of 1.6 × 10⁻¹⁹ C; Rutherford's team, thin gold foil, three observations and the nuclear model; Bohr 1913, fixed energy levels, energy given out or taken in on a jump, hydrogen line spectrum; Moseley, X-rays from elements hit by electrons, atomic number = nuclear charge = number of protons, periodic table by atomic number; argon 40 before potassium 39. Simplifications are listed in qa.outstanding_issues (Moseley's square-root law, "Rutherford's team").
3. **Each distractor wrong and believable.** Every distractor carries a "Possible:" hypothesis (validator-checked). Two distractors are true statements that answer a different observation (q_b1 b, q_b2 a, q_f1 b); the stems ask what *this* observation shows, and the walkthrough says so. A checker should confirm this is fair. "Elements are made of atoms" is a true Dalton idea used only where the stem asks which idea had to change (q_d1, q_d2, q_d4), never in q_d3.
4. **One new idea per scene.** Dalton's postulates, Dalton's modifications, Thomson, Millikan, Rutherford, Bohr and Moseley each get their own scene. sc_dalton lists four postulates of one theory (one idea: Dalton's model); a checker may judge this dense.
5. **speak read aloud.** No digits or symbols (validator-enforced). Numbers written as words ("one point six times ten to the power of minus nineteen coulombs", "eighteen ninety seven"). Names to check in the TTS lexicon: Millikan, Moseley, Bohr, "J J Thomson".
6. **No mastery, alignment provisional.** Validator found no "master". alignment.level = provisional_third_party; note says the Chemistry CDG v0.1 is PROPOSED and not approved by the owner. Session pass maps to checked_today.
7. **Output.** lesson.json is built by build_lesson.py (run with python3 -I).

## Warnings
None.

## REVIEW lines (19) and what a human must check
- `asset chem.gold_foil`: diagram accuracy. Check the original SVG (not to scale): source, beam, thin gold foil, detector screen, straight / turned aside / bounced paths, labels fit inside the frame. Needs an app renderer.
- `q_p1`, `q_p2` (choose_option): prerequisite facts (oxygen is an element; water a compound with a fixed ratio).
- `q_f1`, `q_b1`, `q_b2`, `q_b3`, `q_b4` (choose_option): gold-foil reasoning keys; confirm that true-but-not-from-this-observation distractors are acceptable.
- `q_a1` to `q_a4` (choose_option): attributions (Rutherford nucleus, Millikan charge, Thomson electron, Moseley atomic number).
- `q_d1` to `q_d4` (choose_option): wording of Dalton's postulates and their modifications; confirm the Nigerian textbook wording ("atoms can neither be created nor destroyed", "cannot be converted into atoms of another element").
- `q_r1` (order_steps): order of models Dalton, Thomson, Rutherford, Bohr.
- `q_r3`, `q_r4` (choose_option): transfer items (marbles scattering; argon before potassium by atomic number).

## Other points for the human
- Many choose_option items: this KC is about attributions and reasoning from evidence, which no computed format can check. The Millikan items use numeric_answer (computed) and the chronology uses order_steps.
- Millikan quantities are entered as dimensionless coefficients of 10⁻¹⁹ C (contract gap; factor cancels). Recorded in qa.outstanding_issues.
- Misconceptions are three `candidate` items written by the author (CDG lists none). They need review.
- The predict on sc_rutherford replaces a separate hook scene; hook_policy says so.
- Content left for a follow-up (Chadwick/neutron, proton discovery, e/m and electron mass, orbital model) is listed in qa.outstanding_issues.
- The project-files folder added a C2PA provenance `<metadata>` block to gold_foil.svg when it was saved. The lesson's sha256 is for the file as it now stands (with that block), and the repo copy is byte-identical. If anything re-stamps or strips the block, re-run build_lesson.py and copy the SVG again so the hash matches.
