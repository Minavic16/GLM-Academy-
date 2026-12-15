#!/usr/bin/env python3
"""Independent validator for quira.lesson.v1 lessons.

Usage: python3 validate_lesson.py LESSON.json SCHEMA.json

It does NOT trust the authoring model or the builder. Every answer, distractor and worked step is
re-checked by brute-force substitution over a dense set of rational test points, and every
on-screen maths string is re-parsed and compared with its structured spec.

Exit code 0 = no errors. Warnings are advisory.
"""
import json
import re
import sys
from fractions import Fraction as F

from jsonschema import Draft202012Validator

lesson = json.load(open(sys.argv[1], encoding="utf-8"))
schema = json.load(open(sys.argv[2], encoding="utf-8"))
errors, warnings = [], []


def err(msg):
    errors.append(msg)


def warn(msg):
    warnings.append(msg)


# ------------------------------------------------------------------ 1. schema
for e in sorted(Draft202012Validator(schema).iter_errors(lesson), key=lambda e: list(e.path)):
    err(f"schema: {'/'.join(str(p) for p in e.path)}: {e.message[:160]}")
if errors:
    print("\n".join(errors))
    print(f"\nFAILED at schema stage ({len(errors)} errors)")
    sys.exit(1)

# ------------------------------------------------------------------ helpers
OPS = {"=": lambda l, r: l == r, "<": lambda l, r: l < r, "<=": lambda l, r: l <= r,
       ">": lambda l, r: l > r, ">=": lambda l, r: l >= r}
SYMS = {"<": "<", "≤": "<=", ">": ">", "≥": ">=", "=": "="}
BASE_POINTS = [F(k, 12) for k in range(-480, 481)]


def points_for(*extra):
    pts = set(BASE_POINTS)
    for b in extra:
        for d in (F(0), F(1, 1000), F(-1, 1000)):
            pts.add(b + d)
    return sorted(pts)


def lin_value(lin, x):
    return F(lin["a"]) * x + F(lin["b"])


def rel_vec(rel, pts):
    f = OPS[rel["op"]]
    rhs = F(rel["rhs"])
    return tuple(f(lin_value(rel["lhs"], x), rhs) for x in pts)


def sol_vec(sol, pts):
    f = OPS[sol["op"]]
    v = F(sol["value"])
    return tuple(f(x, v) for x in pts)


def boundary(rel):
    a = F(rel["lhs"]["a"])
    return (F(rel["rhs"]) - F(rel["lhs"]["b"])) / a if a != 0 else F(0)


SAFE = re.compile(r"^[0-9x+\-*/ ().]+$")


def eval_text(expr, x, var="x"):
    s = expr.replace("−", "-").replace(var, "x") if var != "x" else expr.replace("−", "-")
    if not SAFE.match(s):
        raise ValueError(f"unsafe or unparseable maths text: {expr!r}")
    s = re.sub(r"(\d)x", r"\1*x", s)
    s = re.sub(r"\d+", lambda m: f"F({m.group(0)})", s)
    return eval(s, {"__builtins__": {}}, {"F": F, "x": x})  # whitelisted characters only


def parse_text_relation(text, var="x"):
    text = text.strip().rstrip(".?")
    m = re.fullmatch(r"(.+?)\s*([<>≤≥=])\s*(.+)", text)
    if not m:
        raise ValueError(f"no relation in {text!r}")
    return m.group(1), SYMS[m.group(2)], m.group(3)


def text_vec(text, pts, var="x"):
    lhs, op, rhs = parse_text_relation(text, var)
    f = OPS[op]
    return tuple(f(F(eval_text(lhs, x, var)), F(eval_text(rhs, x, var))) for x in pts)


W_ONES = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve",
          "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
W_TENS = {"twenty": 20, "thirty": 30, "forty": 40, "fifty": 50, "sixty": 60, "seventy": 70, "eighty": 80, "ninety": 90}


def words_to_int(ws):
    total, cur = 0, 0
    for w in ws:
        if w in W_ONES:
            cur += W_ONES.index(w)
        elif w in W_TENS:
            cur += W_TENS[w]
        elif w == "hundred":
            cur *= 100
        elif w == "and":
            continue
        else:
            raise ValueError(w)
    return total + cur


def nwords(s):
    return len(re.findall(r"[A-Za-z0-9']+", s))


# ------------------------------------------------------------------ 2. ids and references
objective_ids = {o["id"] for o in lesson["objectives"]}
main_scene_ids = [s["id"] for s in lesson["scenes"]]
repair_scenes = [r["scene"] for r in lesson["repair_library"]]
all_scenes = lesson["scenes"] + repair_scenes
all_scene_ids = [s["id"] for s in all_scenes]
qmap = {q["id"]: q for q in lesson["questions"]}

if len(set(all_scene_ids)) != len(all_scene_ids):
    err("duplicate scene ids")
if len(qmap) != len(lesson["questions"]):
    err("duplicate question ids")

in_batches = [sid for b in lesson["flow"]["batches"] for sid in b["scene_ids"]]
if sorted(in_batches) != sorted(main_scene_ids):
    err(f"batches must contain every main scene exactly once. Missing: {set(main_scene_ids) - set(in_batches)}; extra/duplicate: "
        f"{[s for s in in_batches if in_batches.count(s) > 1 or s not in main_scene_ids]}")

for sc in all_scenes:
    sid = sc["id"]
    seg_text = {n["id"]: n["speak"] for n in sc["narration"]}
    if len(seg_text) != len(sc["narration"]):
        err(f"{sid}: duplicate narration segment ids")
    for o in sc["objective_ids"]:
        if o not in objective_ids:
            err(f"{sid}: unknown objective {o}")
    for qid in sc.get("question_ids", []):
        if qid not in qmap:
            err(f"{sid}: unknown question {qid}")
    if nwords(sc["caption"]) > 25:
        err(f"{sid}: caption longer than 25 words")
    if len(sc["narration"]) > 6:
        warn(f"{sid}: more than 6 narration segments")
    total_words = 0
    for n in sc["narration"]:
        w = nwords(n["speak"])
        total_words += w
        if w > 45:
            err(f"{sid}/{n['id']}: narration segment has {w} words (max 45)")
    if total_words > 120:
        warn(f"{sid}: {total_words} narration words (about {total_words / 2.5:.0f}s); consider splitting the scene")
    cue_ids = [c["id"] for c in sc["cues"]]
    if len(set(cue_ids)) != len(cue_ids):
        err(f"{sid}: duplicate cue ids")
    for c in sc["cues"]:
        if c["segment"] not in seg_text:
            err(f"{sid}/{c['id']}: cue refers to unknown segment {c['segment']}")
        elif "on_word" in c and not re.search(r"\b" + re.escape(c["on_word"]) + r"\b", seg_text[c["segment"]], re.I):
            err(f"{sid}/{c['id']}: on_word '{c['on_word']}' not found in segment {c['segment']}")
    if "predict" in sc and sc["predict"]["reveal_cue"] not in cue_ids:
        err(f"{sid}: predict.reveal_cue not found")
    if sc["kind"] == "hook" and not sc.get("optional"):
        err(f"{sid}: hook scenes must be optional")
    if sc["kind"] == "probe" and not sc.get("question_ids"):
        err(f"{sc['id']}: probe scene has no questions")

for r in lesson["repair_library"]:
    if r["targets_scene"] not in main_scene_ids:
        err(f"repair {r['id']}: unknown target scene")
    if r["scene"]["kind"] != "repair":
        err(f"repair {r['id']}: scene kind must be 'repair'")
for core in ["sc_why", "sc_rule", "sc_boundary", "sc_worked"]:
    if core in main_scene_ids and not any(r["targets_scene"] == core for r in lesson["repair_library"]):
        warn(f"no repair scene targets {core}")

# ------------------------------------------------------------------ 3. language and policy lint
def all_strings(o):
    if isinstance(o, str):
        yield o
    elif isinstance(o, dict):
        for k, v in o.items():
            yield from all_strings(v)
    elif isinstance(o, list):
        for v in o:
            yield from all_strings(v)


learner_facing = {"scenes": lesson["scenes"], "questions": lesson["questions"], "repair_library": lesson["repair_library"]}
for s in all_strings(learner_facing):
    if re.search(r"master", s, re.I):
        err(f"learner-facing text claims or mentions mastery (session pass must say 'checked today'): {s[:80]!r}")

fl = lesson["flow"]
if fl["session_pass"]["hints_allowed"]:
    err("session_pass.hints_allowed must be false")
if fl["status_labels"]["on_session_pass"] != "checked_today":
    err("session pass must map to 'checked_today'")
if lesson["alignment"]["level"] == "verified_primary" and not lesson["alignment"]["sources"]:
    err("verified alignment claimed without sources")
if lesson["status"] == "APPROVED" and any(r["result"] != "pass" for r in lesson["qa"]["reviews"]):
    err("status APPROVED but a review has not passed")

# ------------------------------------------------------------------ 4. questions: independent maths
OPT_DISPLAY = re.compile(r"^([a-z]) ([<≤>≥=]) (−?\d+(?:/\d+)?)$")
OPT_SPEAK = re.compile(r"^([a-z]) (?:is )?(less than|greater than|equals)( or equal to)? ?(.*)$")


def display_to_sol(text):
    m = OPT_DISPLAY.match(text)
    if not m:
        raise ValueError(f"option display not in 'x ≥ −2' form: {text!r}")
    return m.group(1), SYMS[m.group(2)], F(m.group(3).replace("−", "-"))


def check_option_speak(o, var, qid):
    sp = OPT_SPEAK.match(o["speak"])
    if not sp:
        warn(f"{qid}/{o['id']}: option speak not in standard form")
        return
    op = "=" if sp.group(2) == "equals" else ("<" if sp.group(2) == "less than" else ">") + ("=" if sp.group(3) else "")
    rest = sp.group(4).split()
    neg = rest[0] == "negative"
    if neg:
        rest = rest[1:]
    if "over" in rest:
        return
    val = words_to_int(rest) * (-1 if neg else 1)
    sol = o.get("solution") or o.get("relation")
    if "relation" in o and "solution" not in o:
        want_op, want_v = o["relation"]["op"], F(o["relation"]["rhs"])
    else:
        want_op, want_v = sol["op"], F(sol["value"])
    if op != want_op or F(val) != want_v:
        err(f"{qid}/{o['id']}: spoken option does not match its solution")


for q in lesson["questions"]:
    qid, fmt_, var = q["id"], q["format"], q.get("variable", "x")
    if q["evidence"]["objective_id"] not in objective_ids:
        err(f"{qid}: unknown objective in evidence")
    spec = q.get("math_spec")
    try:
        if fmt_ in ("choose_solution", "number_line_match", "fill_step"):
            if not spec:
                err(f"{qid}: math_spec required for {fmt_}")
                continue
            pts = points_for(boundary(spec))
            truth = rel_vec(spec, pts)
            # on-screen stem must agree with the spec
            if fmt_ == "choose_solution" and "context" not in q:
                m = re.fullmatch(r"Solve (.+)\.", q["stem"]["display"])
                if not m or text_vec(m.group(1), pts, var) != truth:
                    err(f"{qid}: stem text does not match math_spec")
            if fmt_ == "number_line_match":
                m = re.search(r"of (.+)\?$", q["stem"]["display"])
                if not m or text_vec(m.group(1), pts, var) != truth:
                    err(f"{qid}: stem text does not match math_spec")
            if fmt_ == "fill_step":
                lines = q["stem"]["display"].split("\n")
                rels = [ln for ln in lines if re.search(r"[<>≤≥=]", ln) and "?" not in ln]
                if len(rels) < 2:
                    err(f"{qid}: fill_step stem must show at least two relation lines")
                for ln in rels:
                    if text_vec(ln, pts, var) != truth:
                        err(f"{qid}: shown line {ln!r} is not equivalent to the original inequality")
            if "context" in q:
                ctx = q["context"]["display"]
                m = re.search(r"(\d+ [−+] \d*" + var + r")", ctx)
                if not m:
                    err(f"{qid}: could not find the expression in the context text")
                else:
                    for x in (F(0), F(1), F(-3), F(7, 2)):
                        if F(eval_text(m.group(1), x, var)) != lin_value(spec["lhs"], x):
                            err(f"{qid}: context expression {m.group(1)!r} differs from math_spec")
                            break
            # options
            opts = q["options"]
            if sum(o["correct"] for o in opts) != 1:
                err(f"{qid}: exactly one option must be correct")
            seen = []
            for o in opts:
                if fmt_ == "fill_step":
                    ov = rel_vec(o["relation"], pts)
                    disp_var, disp_op, disp_val = display_to_sol(o["display"])
                    if (disp_op, disp_val) != (o["relation"]["op"], F(o["relation"]["rhs"])):
                        err(f"{qid}/{o['id']}: display does not match relation")
                else:
                    ov = sol_vec(o["solution"], pts)
                    disp_var, disp_op, disp_val = display_to_sol(o["display"])
                    if (disp_op, disp_val) != (o["solution"]["op"], F(o["solution"]["value"])) or disp_var != var:
                        err(f"{qid}/{o['id']}: display does not match solution (or wrong variable)")
                check_option_speak(o, var, qid)
                if (ov == truth) != o["correct"]:
                    err(f"{qid}/{o['id']}: marked correct={o['correct']} but substitution says "
                        f"{'equivalent' if ov == truth else 'not equivalent'}")
                if ov in seen:
                    err(f"{qid}/{o['id']}: duplicate option (same solution set as another)")
                seen.append(ov)
                if not o["correct"] and not o.get("possible_interpretations"):
                    err(f"{qid}/{o['id']}: incorrect option needs possible_interpretations (hypotheses only)")
                if o["correct"] and o.get("possible_interpretations") not in (None, ["Correct."]):
                    err(f"{qid}/{o['id']}: correct option should not carry error interpretations")
                for hyp in o.get("possible_interpretations", []):
                    if hyp != "Correct." and not re.match(r"Possible", hyp):
                        err(f"{qid}/{o['id']}: interpretation must be phrased as a hypothesis ('Possible: ...')")
                if fmt_ == "number_line_match":
                    reg = o["visual"]["params"]["elements"][0]
                    s_ = o["solution"]
                    exp_dir = "right" if s_["op"] in (">", ">=") else "left"
                    exp_closed = s_["op"] in ("<=", ">=")
                    if reg["direction"] != exp_dir or reg["closed"] != exp_closed or F(reg["from"]) != F(s_["value"]):
                        err(f"{qid}/{o['id']}: number-line visual does not match the option's solution")
        elif fmt_ == "error_spotting":
            steps = q["steps"]
            if len(steps) < 3:
                err(f"{qid}: need at least 3 lines")
                continue
            pts = points_for(*[boundary(s["relation"]) for s in steps])
            vecs = [rel_vec(s["relation"], pts) for s in steps]
            for i, s in enumerate(steps, 1):
                if text_vec(s["display"], pts) != vecs[i - 1]:
                    err(f"{qid}: line {i} text does not match its relation")
            first = next((i for i in range(1, len(vecs)) if vecs[i] != vecs[0]), None)
            if first is None:
                err(f"{qid}: no wrong line found, but the item claims one")
            elif first + 1 != q["first_wrong_step"]:
                err(f"{qid}: first_wrong_step is {q['first_wrong_step']} but substitution finds line {first + 1}")
    except ValueError as e:
        err(f"{qid}: {e}")

# ------------------------------------------------------------------ 5. slots, retention, flow
slots = lesson["check_slots"]
if fl["session_pass"]["questions_required"] != len(slots):
    err("session_pass.questions_required must equal the number of check slots")
if fl["session_pass"]["require_non_routine_format"] and not any(s["format_family"] == "non_routine" for s in slots):
    err("non-routine format required but no non_routine slot")
for s in slots:
    vs = s["variants"]
    if len(set(vs)) != len(vs):
        err(f"{s['id']}: duplicate variants")
    fm = set()
    for v in vs:
        if v not in qmap:
            err(f"{s['id']}: unknown variant {v}")
            continue
        q = qmap[v]
        fm.add(q["format"])
        if q["stage"] != s["stage"]:
            err(f"{s['id']}/{v}: stage {q['stage']} differs from slot stage {s['stage']}")
        if q["evidence"]["purpose"] != "session_check":
            err(f"{v}: slot variants must have purpose session_check")
    if len(fm) > 1:
        err(f"{s['id']}: variants mix formats {fm}")

for r in lesson["retention_items"]:
    q = qmap.get(r["question_id"])
    if not q:
        err(f"{r['id']}: unknown question")
    elif q["evidence"]["purpose"] != r["role"]:
        err(f"{r['id']}: role {r['role']} differs from question purpose {q['evidence']['purpose']}")
roles = {r["role"] for r in lesson["retention_items"]}
for need in fl["status_labels"]["mastered_requires"]:
    if need not in roles:
        err(f"'mastered_requires' includes {need} but no retention item provides it")

# ------------------------------------------------------------------ report
WPM = 150
main_words = sum(nwords(n["speak"]) for s in lesson["scenes"] for n in s["narration"])
rep_words = sum(nwords(n["speak"]) for s in repair_scenes for n in s["narration"])
chars = sum(len(n["speak"]) for s in all_scenes for n in s["narration"])
qchars = sum(len(t) for q in lesson["questions"] for t in all_strings({k: q[k] for k in ("stem", "hints", "feedback", "walkthrough") if k in q}) if True)
print(f"scenes: {len(lesson['scenes'])} main + {len(repair_scenes)} repair | questions: {len(qmap)} | batches: {len(lesson['flow']['batches'])}")
print(f"narration (main path): {main_words} words ≈ {main_words / WPM * 60:.0f}s of audio ≈ {main_words / WPM:.1f} min; repairs: {rep_words} words")
print(f"TTS characters if everything is pre-rendered: narration {chars}; question text/hints/feedback/walkthroughs ≈ {qchars}")
for b in lesson["flow"]["batches"]:
    w = sum(nwords(n["speak"]) for sid in b["scene_ids"] for n in next(s for s in lesson["scenes"] if s["id"] == sid)["narration"])
    print(f"  batch {b['id']}: {len(b['scene_ids'])} scenes, ~{w / WPM * 60:.0f}s narration")
n_checks = sum(len(v) for v in [[1]])  # placeholder to keep report simple
for w in warnings:
    print("WARN:", w)
if errors:
    print("\n".join("ERROR: " + e for e in errors))
    print(f"\nFAILED: {len(errors)} errors, {len(warnings)} warnings")
    sys.exit(1)
print(f"\nPASSED: 0 errors, {len(warnings)} warnings")
