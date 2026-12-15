#!/usr/bin/env python3
"""Tests for validate_lesson.py. Run: python3 -I content/tools/test_validator.py

Every v1.1 check has a passing example and at least one broken example that must fail.
The examples in v11_examples() are also the reference snippets in contract/CONTRACT_V1_1.md.
"""
import copy
import hashlib
import importlib.util
import json
import os
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
CONTENT = os.path.dirname(HERE)
spec = importlib.util.spec_from_file_location("validate_lesson", os.path.join(HERE, "validate_lesson.py"))
vl = importlib.util.module_from_spec(spec)
spec.loader.exec_module(vl)

SCHEMA_V1 = json.load(open(os.path.join(CONTENT, "contract", "quira.lesson.v1.schema.json"), encoding="utf-8"))
SCHEMA_V11 = json.load(open(os.path.join(CONTENT, "contract", "quira.lesson.v1.1.schema.json"), encoding="utf-8"))
BASE = json.load(open(os.path.join(CONTENT, "lessons", "mathematics", "kc.linear_equations_one_var", "lesson.json"),
                      encoding="utf-8"))

SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 120">
  <ellipse id="nucleus" cx="100" cy="60" rx="20" ry="15"/>
  <rect id="cell_wall" x="5" y="5" width="190" height="110" fill="none"/>
  <circle id="vacuole" cx="60" cy="60" r="18"/>
</svg>"""


def t2(display, speak):
    return {"display": display, "speak": speak}


def q_base(qid, fmt, stem, speak):
    return {
        "id": qid, "stage": 2, "bloom": "apply", "format": fmt, "stem": t2(stem, speak),
        "evidence": {"objective_id": BASE["objectives"][0]["id"], "purpose": "guided_practice",
                     "dimension": "procedural", "expected_evidence": "Learner applies the idea."},
        "hints": [t2("Look again.", "Look again."), t2("Check one step.", "Check one step."),
                  t2("Nearly there.", "Nearly there.")],
        "feedback": {"correct": t2("Correct.", "Correct."), "incorrect": t2("Not quite.", "Not quite.")},
        "walkthrough": [t2("Work it through.", "Work it through.")],
    }


def opt(oid, display, speak, correct, **extra):
    o = {"id": oid, "display": display, "speak": speak, "correct": correct}
    if not correct:
        o["possible_interpretations"] = ["Possible: a specific slip."]
    o.update(extra)
    return o


def v11_examples():
    """One question per new format. Keys: format name -> question."""
    ex = {}
    q = q_base("q_expand", "expression_equivalence", "Expand 3(x − 2).", "Expand three times the bracket x minus two.")
    q.update(variables=["x"], target={"display": "3(x − 2)", "expression": "3*(x-2)"}, options=[
        opt("a", "3x − 6", "three x minus six", True, expression="3*x-6"),
        opt("b", "3x − 2", "three x minus two", False, expression="3*x-2"),
        opt("c", "3x + 6", "three x plus six", False, expression="3*x+6")])
    ex["expression_equivalence"] = q

    q = q_base("q_quad", "solve_equation", "Solve x² − x − 6 = 0.", "Solve x squared minus x minus six equals zero.")
    q.update(variables=["x"], equations=[{"display": "x² − x − 6 = 0", "lhs": "x**2-x-6", "rhs": "0"}], options=[
        opt("a", "x = 3 or x = −2", "x equals three or x equals negative two", True, solutions=[{"x": "3"}, {"x": "-2"}]),
        opt("b", "x = −3 or x = 2", "x equals negative three or x equals two", False, solutions=[{"x": "-3"}, {"x": "2"}]),
        opt("c", "x = 3", "x equals three", False, solutions=[{"x": "3"}])])
    ex["solve_equation"] = q

    q = q_base("q_err_expr", "step_error_spotting", "Which line has the first error?", "Which line has the first error?")
    q.update(variables=["x"], step_kind="expression", first_wrong_step=3, steps=[
        {"display": "2(x + 3) − 4", "speak": "two times x plus three, minus four", "expr": "2*(x+3)-4"},
        {"display": "= 2x + 6 − 4", "speak": "equals two x plus six minus four", "expr": "2*x+6-4"},
        {"display": "= 2x + 10", "speak": "equals two x plus ten", "expr": "2*x+10"},
        {"display": "= 2(x + 5)", "speak": "equals two times x plus five", "expr": "2*(x+5)"}])
    ex["step_error_spotting"] = q

    q = q_base("q_rearrange", "step_error_spotting", "Which line has the first error?", "Which line has the first error?")
    q.update(variables=["v", "u", "a", "t"], step_kind="equation", pivot="t", first_wrong_step=2, steps=[
        {"display": "v = u + at", "speak": "v equals u plus a t", "lhs": "v", "rhs": "u+a*t"},
        {"display": "v + u = at", "speak": "v plus u equals a t", "lhs": "v+u", "rhs": "a*t"},
        {"display": "t = (v + u)/a", "speak": "t equals v plus u over a", "lhs": "t", "rhs": "(v+u)/a"}])
    ex["step_error_spotting (equation)"] = q

    q = q_base("q_words", "formulate_relation", "Which equation describes the story?", "Which equation describes the story?")
    q.update(context=t2("Ada buys 3 pens at x naira each and pays 450 naira.",
                        "Ada buys three pens at x naira each and pays four hundred and fifty naira."),
             math_spec={"lhs": {"a": "3", "b": "0"}, "op": "=", "rhs": "450"}, answer="150", options=[
                 opt("a", "3x = 450", "three x equals four hundred and fifty", True,
                     relation={"lhs": {"a": "3", "b": "0"}, "op": "=", "rhs": "450"}),
                 opt("b", "x + 3 = 450", "x plus three equals four hundred and fifty", False,
                     relation={"lhs": {"a": "1", "b": "3"}, "op": "=", "rhs": "450"}),
                 opt("c", "x/3 = 450", "x over three equals four hundred and fifty", False,
                     relation={"lhs": {"a": "1/3", "b": "0"}, "op": "=", "rhs": "450"})])
    ex["formulate_relation"] = q

    q = q_base("q_pe", "choose_value", "A 5 kg box is lifted 4 m. Take g = 10 m/s². Find the gain in potential energy.",
               "A five kilogram box is lifted four metres. Take g as ten metres per second squared. "
               "Find the gain in potential energy.")
    q.update(calculation={"expression": "m*g*h", "quantities": {
        "m": {"value": "5", "unit": "kg"}, "g": {"value": "10", "unit": "m/s²"}, "h": {"value": "4", "unit": "m"}}},
        answer={"value": "200", "unit": "J"}, options=[
            opt("a", "200 J", "two hundred joules", True, value="200", unit="J"),
            opt("b", "20 J", "twenty joules", False, value="20", unit="J", error_expression="m*h"),
            opt("c", "50 J", "fifty joules", False, value="50", unit="J", error_expression="m*g"),
            opt("d", "2 kJ", "two kilojoules", False, value="2", unit="kJ", error_expression="m*g*h*10")])
    ex["choose_value"] = q

    q = q_base("q_speed", "numeric_answer", "A car travels 90 km in 1.5 h. Find its average speed in m/s.",
               "A car travels ninety kilometres in one and a half hours. Find its average speed in metres per second.")
    q.update(calculation={"expression": "d/t", "quantities": {
        "d": {"value": "90", "unit": "km"}, "t": {"value": "1.5", "unit": "h"}}},
        answer={"value": "16.7", "unit": "m/s", "round_to": {"sig_figs": 3}, "accept_units": ["km/h"]},
        input_tolerance="0.01")
    ex["numeric_answer"] = q

    q = q_base("q_graph", "numeric_answer", "The graph shows a car's velocity. Find the distance travelled in the first 4 s.",
               "The graph shows a car's velocity. Find the distance travelled in the first four seconds.")
    q.update(visual={"template": "xy_graph", "params": {
        "x_axis": {"label": "time", "unit": "s", "min": 0, "max": 6},
        "y_axis": {"label": "velocity", "unit": "m/s", "min": 0, "max": 12},
        "series": [{"id": "car", "points": [[0, 0], [4, 8], [6, 8]]}]}},
        calculation={"expression": "area('car', 0, 4)", "quantities": {}}, answer={"value": "16", "unit": "m"})
    ex["numeric_answer (graph)"] = q

    q = q_base("q_moles", "numeric_answer", "How many moles are in 25 g of CaCO₃? [Ca = 40, C = 12, O = 16]",
               "How many moles are in twenty five grams of calcium carbonate? Calcium is forty, carbon twelve, oxygen sixteen.")
    q.update(calculation={"expression": "m/molar_mass('CaCO3')", "quantities": {"m": {"value": "25", "unit": "g"}}},
             answer={"value": "0.25", "unit": "mol"})
    ex["numeric_answer (moles)"] = q

    q = q_base("q_balance", "balance_equation", "Balance: H₂ + O₂ → H₂O", "Balance hydrogen plus oxygen gives water.")
    q.update(equation={"reactants": ["H2", "O2"], "products": ["H2O"]}, options=[
        opt("a", "2H₂ + O₂ → 2H₂O", "two H two plus O two gives two H two O", True, coefficients=[2, 1, 2]),
        opt("b", "H₂ + O₂ → H₂O", "H two plus O two gives H two O", False, coefficients=[1, 1, 1]),
        opt("c", "H₂ + 2O₂ → 2H₂O", "H two plus two O two gives two H two O", False, coefficients=[1, 2, 2])])
    ex["balance_equation"] = q

    q = q_base("q_order", "order_steps", "Put the stages of mitosis in order.", "Put the stages of mitosis in order.")
    q.update(items=[{"id": "pro", "display": "Prophase", "speak": "Prophase"},
                    {"id": "meta", "display": "Metaphase", "speak": "Metaphase"},
                    {"id": "ana", "display": "Anaphase", "speak": "Anaphase"},
                    {"id": "telo", "display": "Telophase", "speak": "Telophase"}],
             correct_order=["pro", "meta", "ana", "telo"])
    ex["order_steps"] = q

    q = q_base("q_label", "label_diagram", "Label the plant cell.", "Label the plant cell.")
    q.update(visual={"template": "labelled_diagram", "params": {"asset": "bio.plant_cell", "hotspots": [
        {"id": "nucleus"}, {"id": "cell_wall"}, {"id": "vacuole"}]}},
        labels=[{"id": "l1", "display": "Nucleus", "speak": "Nucleus", "hotspot": "nucleus"},
                {"id": "l2", "display": "Cell wall", "speak": "Cell wall", "hotspot": "cell_wall"},
                {"id": "l3", "display": "Vacuole", "speak": "Vacuole", "hotspot": "vacuole"}],
        distractor_labels=[{"id": "l4", "display": "Centriole", "speak": "Centriole"}])
    ex["label_diagram"] = q

    q = q_base("q_read", "passage_comprehension", "Why did Chidi leave early?", "Why did Chidi leave early?")
    q.update(passage_id="p_market", support_spans=[{"paragraph_id": "p1", "quote": "before the rain started"}], options=[
        opt("a", "To get home before the rain", "To get home before the rain", True),
        opt("b", "Because the market was closed", "Because the market was closed", False),
        opt("c", "To meet his teacher", "To meet his teacher", False)])
    ex["passage_comprehension"] = q

    q = q_base("q_cloze", "cloze", "Choose the word for gap one.", "Choose the word for gap one.")
    q.update(passage_id="p_market", gap_id="g1", options=[
        opt("a", "quickly", "quickly", True), opt("b", "quick", "quick", False), opt("c", "quicker", "quicker", False)])
    ex["cloze"] = q

    q = q_base("q_concord", "error_correction", "Find and correct the error: Each of the boys have a book.",
               "Find and correct the error. Each of the boys have a book.")
    q.update(sentence="Each of the boys have a book.", error_text="have", correction="has",
             corrected_sentence="Each of the boys has a book.", options=[
                 opt("a", "has", "has", True), opt("b", "having", "having", False), opt("c", "had have", "had have", False)])
    ex["error_correction"] = q

    q = q_base("q_vector", "choose_option", "Which of these is a vector quantity?", "Which of these is a vector quantity?")
    q.update(rationale=t2("Velocity has size and direction.", "Velocity has size and direction."), options=[
        opt("a", "Velocity", "Velocity", True), opt("b", "Speed", "Speed", False), opt("c", "Mass", "Mass", False)])
    ex["choose_option"] = q
    return ex


def v11_lesson(assets_root, subject="mathematics"):
    lesson = copy.deepcopy(BASE)
    lesson["contract"] = vl.V11
    lesson["subject"] = subject
    lesson["reference_data"] = {"atomic_masses": "waec_rounded_v1"}
    lesson["assets"] = [{"id": "bio.plant_cell", "path": "test/plant_cell.svg",
                         "sha256": hashlib.sha256(SVG.encode()).hexdigest(), "media_type": "image/svg+xml",
                         "alt": t2("A plant cell.", "A plant cell."), "source": {"kind": "original"}}]
    lesson["passages"] = [{"id": "p_market", "title": "Market day", "source": {"kind": "original"}, "paragraphs": [
        {"id": "p1", "text": "Chidi left the market early, before the rain started. He walked [[g1]] home.",
         "speak": "Chidi left the market early, before the rain started. He walked, blank, home."}]}]
    lesson["questions"] += list(v11_examples().values())
    return lesson


class Base(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp()
        os.makedirs(os.path.join(cls.tmp, "test"))
        with open(os.path.join(cls.tmp, "test", "plant_cell.svg"), "w", encoding="utf-8") as f:
            f.write(SVG)

    def run11(self, lesson):
        return vl.validate(lesson, SCHEMA_V11, self.tmp)

    def q(self, lesson, qid):
        return next(q for q in lesson["questions"] if q["id"] == qid)

    def assertFailsWith(self, lesson, fragment):
        res = self.run11(lesson)
        self.assertTrue(any(fragment in e for e in res.errors), f"expected {fragment!r} in {res.errors}")


class V1Unchanged(Base):
    def test_v1_lessons_pass(self):
        for subject in os.listdir(os.path.join(CONTENT, "lessons")):
            for kc in os.listdir(os.path.join(CONTENT, "lessons", subject)):
                with open(os.path.join(CONTENT, "lessons", subject, kc, "lesson.json"), encoding="utf-8") as fh:
                    lesson = json.load(fh)
                if lesson["contract"] == vl.V1:
                    res = vl.validate(lesson, SCHEMA_V1)
                    self.assertEqual(res.errors, [], kc)

    def test_v1_rejects_new_formats(self):
        lesson = copy.deepcopy(BASE)
        lesson["questions"].append(v11_examples()["choose_option"])
        self.assertTrue(vl.validate(lesson, SCHEMA_V1).errors)

    def test_bracket_and_decimal_parsing(self):
        F = vl.F
        self.assertEqual(vl.eval_text("3(x - 2)", F(5)), 9)
        self.assertEqual(vl.eval_text("(x + 1)(x - 1)", F(3)), 8)
        self.assertEqual(vl.eval_text("0.5x + 1", F(4)), 3)
        with self.assertRaises(ValueError):
            vl.eval_text("__import__('os')", F(1))

    def test_v1_checks_still_bite(self):
        lesson = copy.deepcopy(BASE)
        q = next(q for q in lesson["questions"] if q["format"] == "choose_solution")
        for o in q["options"]:
            o["correct"] = not o["correct"]
        self.assertTrue(any("substitution says" in e or "exactly one" in e for e in vl.validate(lesson, SCHEMA_V1).errors))


class V11Passes(Base):
    def test_full_example_lesson_passes(self):
        res = self.run11(v11_lesson(self.tmp))
        self.assertEqual(res.errors, [])
        self.assertTrue(any("q_order" in r for r in res.reviews))


class V11Breaks(Base):
    def setUp(self):
        self.l = v11_lesson(self.tmp)

    def test_speak_must_be_words(self):
        self.q(self.l, "q_expand")["stem"]["speak"] = "Expand 3(x - 2)."
        self.assertFailsWith(self.l, "speak text must be words only")

    def test_wrong_expansion_key(self):
        q = self.q(self.l, "q_expand")
        q["options"][0]["correct"], q["options"][1]["correct"] = False, True
        q["options"][1].pop("possible_interpretations")
        q["options"][0]["possible_interpretations"] = ["Possible: x."]
        self.assertFailsWith(self.l, "algebra says")

    def test_expression_display_mismatch(self):
        self.q(self.l, "q_expand")["options"][1]["display"] = "3x − 5"
        self.assertFailsWith(self.l, "display does not match expression")

    def test_incomplete_root_set_cannot_be_correct(self):
        q = self.q(self.l, "q_quad")
        q["options"][0]["solutions"] = [{"x": "3"}, {"x": "-2"}, {"x": "1"}]
        q["options"][0]["display"] = "x = 3 or x = −2 or x = 1"
        self.assertFailsWith(self.l, "full real solution set")

    def test_first_wrong_step_checked(self):
        self.q(self.l, "q_err_expr")["first_wrong_step"] = 2
        self.assertFailsWith(self.l, "algebra finds line 3")

    def test_rearrangement_checked(self):
        self.q(self.l, "q_rearrange")["first_wrong_step"] = 3
        self.assertFailsWith(self.l, "algebra finds line 2")

    def test_formulate_relation_answer(self):
        self.q(self.l, "q_words")["answer"] = "140"
        self.assertFailsWith(self.l, "does not solve")

    def test_physics_wrong_answer(self):
        self.q(self.l, "q_pe")["answer"]["value"] = "20"
        self.assertFailsWith(self.l, "calculation gives")

    def test_physics_unit_mismatch(self):
        self.q(self.l, "q_pe")["answer"]["unit"] = "W"
        self.assertFailsWith(self.l, "does not match the computed")

    def test_dimension_error_in_formula(self):
        self.q(self.l, "q_pe")["calculation"]["expression"] = "m*g + h"
        self.assertFailsWith(self.l, "cannot add or subtract")

    def test_quantity_must_be_shown(self):
        self.q(self.l, "q_pe")["stem"]["display"] = "A box is lifted 4 m. Take g = 10 m/s². Find the gain in potential energy."
        self.assertFailsWith(self.l, "is not shown to the learner")

    def test_distractor_error_expression_recomputed(self):
        self.q(self.l, "q_pe")["options"][1]["error_expression"] = "m*g"
        self.assertFailsWith(self.l, "error_expression gives")

    def test_unit_scaled_distractor_counts_as_value(self):
        # 0.2 kJ is the right answer written in another unit, so it cannot be a distractor
        o = self.q(self.l, "q_pe")["options"][3]
        o.update(value="0.2", display="0.2 kJ")
        o.pop("error_expression")
        self.assertFailsWith(self.l, "calculation says it is right")

    def test_rounding_rule(self):
        self.q(self.l, "q_speed")["answer"]["value"] = "16.6"
        self.assertFailsWith(self.l, "calculation gives")

    def test_graph_area(self):
        self.q(self.l, "q_graph")["answer"]["value"] = "32"
        self.assertFailsWith(self.l, "calculation gives")

    def test_graph_point_outside_axes(self):
        self.q(self.l, "q_graph")["visual"]["params"]["series"][0]["points"].append([7, 8])
        self.assertFailsWith(self.l, "outside the axes")

    def test_moles(self):
        self.q(self.l, "q_moles")["answer"]["value"] = "0.5"
        self.assertFailsWith(self.l, "calculation gives")

    def test_balanced_distractor_rejected(self):
        q = self.q(self.l, "q_balance")
        q["options"][1].update(coefficients=[4, 2, 4], display="4H₂ + 2O₂ → 4H₂O")
        self.assertFailsWith(self.l, "distractor is actually balanced")

    def test_unbalanced_key_rejected(self):
        q = self.q(self.l, "q_balance")
        q["options"][0].update(coefficients=[2, 2, 2], display="2H₂ + 2O₂ → 2H₂O")
        self.assertFailsWith(self.l, "not balanced")

    def test_balance_display_mismatch(self):
        self.q(self.l, "q_balance")["options"][0]["display"] = "2H₂ + O₂ → H₂O"
        self.assertFailsWith(self.l, "display does not match the coefficients")

    def test_order_must_be_permutation(self):
        self.q(self.l, "q_order")["correct_order"] = ["pro", "meta", "ana"]
        self.assertFailsWith(self.l, "exactly once")

    def test_hotspot_must_exist_in_svg(self):
        self.q(self.l, "q_label")["visual"]["params"]["hotspots"].append({"id": "chloroplast"})
        self.assertFailsWith(self.l, "not element ids")

    def test_asset_hash_checked(self):
        self.l["assets"][0]["sha256"] = "0" * 64
        self.assertFailsWith(self.l, "sha256 does not match")

    def test_svg_script_rejected(self):
        bad = SVG.replace("</svg>", "<script>alert(1)</script></svg>")
        path = os.path.join(self.tmp, "test", "bad.svg")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(bad)
        self.l["assets"][0].update(path="test/bad.svg", sha256=hashlib.sha256(bad.encode()).hexdigest())
        self.assertFailsWith(self.l, "SVG contains scripts")

    def test_quote_must_be_in_passage(self):
        self.q(self.l, "q_read")["support_spans"][0]["quote"] = "because it was late"
        self.assertFailsWith(self.l, "not word-for-word")

    def test_cloze_gap_once(self):
        self.q(self.l, "q_cloze")["gap_id"] = "g2"
        self.assertFailsWith(self.l, "exactly once")

    def test_error_correction_consistent(self):
        self.q(self.l, "q_concord")["corrected_sentence"] = "Each of the boy has a book."
        self.assertFailsWith(self.l, "corrected_sentence")

    def test_choose_option_needs_rationale(self):
        self.q(self.l, "q_vector").pop("rationale")
        self.assertFailsWith(self.l, "rationale")

    def test_approval_needs_human(self):
        self.l["status"] = "APPROVED"
        self.l["qa"]["reviews"] = [{"reviewer": "claude-opus-5-5", "scope": "all", "result": "pass", "date": "2026-12-15"}]
        self.assertFailsWith(self.l, "human:")

    def test_geometry_figure_accuracy(self):
        sc = self.l["scenes"][0]
        sc["visual"] = {"template": "geometric_figure", "params": {
            "points": {"A": [0, 0], "B": [4, 0], "C": [0, 3]},
            "segments": [{"id": "AB", "from": "A", "to": "B"}, {"id": "AC", "from": "A", "to": "C"},
                         {"id": "BC", "from": "B", "to": "C"}],
            "angles": [{"id": "angA", "vertex": "A", "from": "B", "to": "C", "value_deg": 90}],
            "lengths": [{"id": "lAB", "segment": "AB", "value": "8"}, {"id": "lAC", "segment": "AC", "value": "6"}]}}
        sc["cues"] = []
        self.assertEqual(self.run11(self.l).errors, [])
        sc["visual"]["params"]["angles"][0]["value_deg"] = 60
        self.assertFailsWith(self.l, "drawn as 90.0°")


if __name__ == "__main__":
    unittest.main(verbosity=1)
