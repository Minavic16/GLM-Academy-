#!/usr/bin/env python3
"""Independent validator for Quira lessons (contracts quira.lesson.v1 and quira.lesson.v1.1).

Usage:
    python3 -I validate_lesson.py LESSON.json SCHEMA.json [--assets-root DIR]

It does NOT trust the authoring model or the builder.

* quira.lesson.v1 lessons get exactly the checks of the original v1 validator
  (content/tools/validate_lesson_v1_original.py). Two parser bugs were fixed:
  a number written before a bracket, e.g. 3(x - 2), used to crash, and decimals
  such as 0.5 were parsed wrongly. No v1 check was removed or loosened.
* quira.lesson.v1.1 lessons get every v1 check plus the checks for the new
  subjects and formats in content/contract/CONTRACT_V1_1.md: exact algebra with
  sympy, physics calculations with units (dimensional analysis), chemical
  equation balancing and molar masses, process orders, diagram labels, reading
  passages and error correction.

Some keys cannot be proved by code (a biology fact, the best answer to a
comprehension question). Those items are listed as "REVIEW:" lines so the human
reviewer sees them. They are not warnings and they do not fail the lesson.

Exit code 0 = no errors. Warnings are advisory.
"""
import ast
import hashlib
import json
import math
import os
import random
import re
import sys
import xml.etree.ElementTree as ET
from decimal import ROUND_HALF_UP, Decimal
from fractions import Fraction as F

from jsonschema import Draft202012Validator

try:  # sympy is only needed for v1.1 algebra checks
    import sympy as sp
except ImportError:  # pragma: no cover - reported as an error when needed
    sp = None

V1 = "quira.lesson.v1"
V11 = "quira.lesson.v1.1"


class Result:
    def __init__(self):
        self.errors, self.warnings, self.reviews, self.report = [], [], [], []

    @property
    def ok(self):
        return not self.errors


# ====================================================================== shared helpers (from v1)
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
    # Implicit multiplication. The original only handled "3x"; "3(x - 2)", "(x)(x)", "x(2)",
    # "(x - 1)2" crashed with TypeError (a Fraction was called like a function).
    s = re.sub(r"(\d)\s*x", r"\1*x", s)
    s = re.sub(r"(\d|x|\))\s*\(", r"\1*(", s)
    s = re.sub(r"\)\s*(\d|x)", r")*\1", s)
    if re.search(r"\d\s+\d", s):
        raise ValueError(f"two numbers side by side in {expr!r}")
    # Decimals such as 0.5 used to become F(0).F(5); keep them exact.
    s = re.sub(r"\d+(?:\.\d+)?", lambda m: f"F('{m.group(0)}')", s)
    try:
        return eval(s, {"__builtins__": {}}, {"F": F, "x": x})  # whitelisted characters only
    except (SyntaxError, TypeError, ZeroDivisionError) as e:
        raise ValueError(f"cannot evaluate {expr!r}: {e}")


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


def all_strings(o):
    if isinstance(o, str):
        yield o
    elif isinstance(o, dict):
        for k, v in o.items():
            yield from all_strings(v)
    elif isinstance(o, list):
        for v in o:
            yield from all_strings(v)


OPT_DISPLAY = re.compile(r"^([a-z]) ([<≤>≥=]) (−?\d+(?:/\d+)?)$")
OPT_SPEAK = re.compile(r"^([a-z]) (?:is )?(less than|greater than|equals)( or equal to)? ?(.*)$")


def display_to_sol(text):
    m = OPT_DISPLAY.match(text)
    if not m:
        raise ValueError(f"option display not in 'x ≥ −2' form: {text!r}")
    return m.group(1), SYMS[m.group(2)], F(m.group(3).replace("−", "-"))


# ====================================================================== v1.1: exact algebra (sympy)
SUPERSCRIPTS = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺", "0123456789-+")
SUBSCRIPTS = str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789")
FUNC_NAMES = {"sqrt", "sin", "cos", "tan", "log", "ln", "abs", "pi"}
MAX_POW = 12


def normalise_maths(text):
    s = text.replace("−", "-").replace("×", "*").replace("÷", "/").replace("·", "*").replace("√", "sqrt")
    s = re.sub(r"([⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺]+)", lambda m: "^(" + m.group(1).translate(SUPERSCRIPTS) + ")", s)
    return s.replace("^", "**")


TOKEN = re.compile(r"\s*(?:(\d+(?:\.\d+)?)|([A-Za-z_][A-Za-z_0-9]*)|(\*\*|[-+*/(),]))")


def tokenize(s):
    pos, out = 0, []
    s = s.strip()
    while pos < len(s):
        m = TOKEN.match(s, pos)
        if not m or m.end() == pos:
            raise ValueError(f"cannot read maths text at {s[pos:pos + 12]!r}")
        pos = m.end()
        if m.group(1):
            out.append(("num", m.group(1)))
        elif m.group(2):
            out.append(("name", m.group(2)))
        else:
            out.append(("op", m.group(3)))
    return out


def with_implicit_mult(tokens, split_letters):
    expanded = []
    for kind, val in tokens:
        if kind == "name" and split_letters and val not in FUNC_NAMES and len(val) > 1:
            expanded.extend(("name", ch) for ch in val)
        else:
            expanded.append((kind, val))
    out = []
    for i, (kind, val) in enumerate(expanded):
        if out:
            pk, pv = out[-1]
            prev_value = pk in ("num", "name") or pv == ")"
            this_value = kind in ("num", "name") or val == "("
            if prev_value and this_value and not (pk == "name" and pv in FUNC_NAMES and val == "("):
                out.append(("op", "*"))
        out.append((kind, val))
    return " ".join(v for _, v in out)


def _num(text):
    return sp.Rational(text)


def to_sympy(text, variables, split_letters=True):
    """Parse a maths string into a sympy expression WITHOUT eval: only a whitelisted AST is accepted."""
    if sp is None:
        raise ValueError("sympy is not installed (pip install sympy==1.14.0)")
    src = with_implicit_mult(tokenize(normalise_maths(text)), split_letters)
    tree = ast.parse(src, mode="eval")
    syms = {v: sp.Symbol(v, real=True) for v in variables}

    def build(n):
        if isinstance(n, ast.Expression):
            return build(n.body)
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)) and not isinstance(n.value, bool):
            return _num(repr(n.value))
        if isinstance(n, ast.Name):
            if n.id == "pi":
                return sp.pi
            if n.id not in syms:
                raise ValueError(f"unknown symbol {n.id!r} in {text!r} (declare it in variables)")
            return syms[n.id]
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, (ast.USub, ast.UAdd)):
            v = build(n.operand)
            return -v if isinstance(n.op, ast.USub) else v
        if isinstance(n, ast.BinOp):
            a, b = build(n.left), build(n.right)
            if isinstance(n.op, ast.Add):
                return a + b
            if isinstance(n.op, ast.Sub):
                return a - b
            if isinstance(n.op, ast.Mult):
                return a * b
            if isinstance(n.op, ast.Div):
                if b == 0:
                    raise ValueError(f"division by zero in {text!r}")
                return a / b
            if isinstance(n.op, ast.Pow):
                if not b.is_number or abs(b) > MAX_POW:
                    raise ValueError(f"exponent must be a number with size at most {MAX_POW} in {text!r}")
                return a ** b
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and len(n.args) == 1 and not n.keywords:
            arg = build(n.args[0])
            f = n.func.id
            if f == "sqrt":
                return sp.sqrt(arg)
            if f in ("sin", "cos", "tan"):
                return getattr(sp, f)(arg * sp.pi / 180)  # degrees, as in the JAMB/WAEC syllabus
            if f == "abs":
                return sp.Abs(arg)
            if f == "log":
                return sp.log(arg, 10)
            if f == "ln":
                return sp.log(arg)
        raise ValueError(f"unsupported maths in {text!r}")

    return build(tree)


def sym_equal(a, b, variables, samples=7):
    """True when a == b as functions of the variables (symbolic, then exact rational spot checks)."""
    diff = sp.simplify(a - b)
    if diff == 0:
        return True
    rng = random.Random(7)
    syms = [sp.Symbol(v, real=True) for v in variables]
    for _ in range(samples):
        sub = {s: sp.Rational(rng.randint(-40, 40), rng.randint(1, 9)) for s in syms}
        try:
            av, bv = a.subs(sub), b.subs(sub)
        except ZeroDivisionError:
            continue
        if av.has(sp.zoo, sp.nan) or bv.has(sp.zoo, sp.nan):
            continue
        if sp.simplify(av - bv) != 0:
            return False
    return False if diff.free_symbols == set() else sp.simplify(sp.expand(diff)) == 0


def split_equation(text):
    parts = re.split(r"\s*=\s*", text.strip().rstrip(".?"))
    if len(parts) != 2:
        raise ValueError(f"expected exactly one '=' in {text!r}")
    return parts


def parse_assignment_display(text, variables):
    """'x = 2 or x = −3' / 'x = 2, y = −1' / 'x = 2 and y = −1' -> list of {var: expr}."""
    out = []
    for chunk in re.split(r"\s*(?:,| or | and |;)\s*", text.strip().rstrip(".")):
        lhs, rhs = split_equation(chunk)
        if lhs.strip() not in variables:
            raise ValueError(f"{chunk!r}: left side must be one variable")
        out.append((lhs.strip(), to_sympy(rhs, variables)))
    return out


def real_solutions(equations, variables):
    syms = [sp.Symbol(v, real=True) for v in variables]
    eqs = [to_sympy(e["lhs"], variables, False) - to_sympy(e["rhs"], variables, False) for e in equations]
    sols = sp.solve(eqs, syms, dict=True)
    real = []
    for s in sols:
        if all(val.is_real for val in s.values()) and len(s) == len(syms):
            real.append(frozenset((str(k), sp.nsimplify(sp.simplify(v))) for k, v in s.items()))
    return set(real)


def assignment_set(option_solutions, variables):
    out = set()
    for a in option_solutions:
        if set(a) != set(variables):
            raise ValueError("each solution must give a value for every variable")
        out.add(frozenset((k, sp.nsimplify(sp.simplify(to_sympy(v, variables, False)))) for k, v in a.items()))
    return out


def same_solution_sets(s1, s2):
    if len(s1) != len(s2):
        return False
    rest = list(s2)
    for a in s1:
        da = dict(a)
        hit = next((b for b in rest if all(sp.simplify(da[k] - dict(b)[k]) == 0 for k in da)), None)
        if hit is None:
            return False
        rest.remove(hit)
    return True


# ====================================================================== v1.1: units and quantities
# dims order: m, kg, s, A, K, mol, cd
DIM0 = (0,) * 7
UNITS = {
    "m": (1, (1, 0, 0, 0, 0, 0, 0)), "g": (F(1, 1000), (0, 1, 0, 0, 0, 0, 0)), "s": (1, (0, 0, 1, 0, 0, 0, 0)),
    "A": (1, (0, 0, 0, 1, 0, 0, 0)), "K": (1, (0, 0, 0, 0, 1, 0, 0)), "mol": (1, (0, 0, 0, 0, 0, 1, 0)),
    "cd": (1, (0, 0, 0, 0, 0, 0, 1)),
    "N": (1, (1, 1, -2, 0, 0, 0, 0)), "J": (1, (2, 1, -2, 0, 0, 0, 0)), "W": (1, (2, 1, -3, 0, 0, 0, 0)),
    "Pa": (1, (-1, 1, -2, 0, 0, 0, 0)), "C": (1, (0, 0, 1, 1, 0, 0, 0)), "V": (1, (2, 1, -3, -1, 0, 0, 0)),
    "Ω": (1, (2, 1, -3, -2, 0, 0, 0)), "ohm": (1, (2, 1, -3, -2, 0, 0, 0)), "Hz": (1, (0, 0, -1, 0, 0, 0, 0)),
    "F": (1, (-2, -1, 4, 2, 0, 0, 0)), "T": (1, (0, 1, -2, -1, 0, 0, 0)), "Wb": (1, (2, 1, -2, -1, 0, 0, 0)),
    "L": (F(1, 1000), (3, 0, 0, 0, 0, 0, 0)), "l": (F(1, 1000), (3, 0, 0, 0, 0, 0, 0)),
    "min": (60, (0, 0, 1, 0, 0, 0, 0)), "h": (3600, (0, 0, 1, 0, 0, 0, 0)), "hr": (3600, (0, 0, 1, 0, 0, 0, 0)),
    "day": (86400, (0, 0, 1, 0, 0, 0, 0)), "eV": (F(1602176634, 10 ** 28), (2, 1, -2, 0, 0, 0, 0)),
    "atm": (101325, (-1, 1, -2, 0, 0, 0, 0)), "mmHg": (F(101325, 760), (-1, 1, -2, 0, 0, 0, 0)),
    "°": (1, DIM0), "deg": (1, DIM0), "%": (F(1, 100), DIM0), "1": (1, DIM0),
}
PREFIXES = {"G": 10 ** 9, "M": 10 ** 6, "k": 1000, "h": 100, "d": F(1, 10), "c": F(1, 100), "m": F(1, 1000),
            "μ": F(1, 10 ** 6), "µ": F(1, 10 ** 6), "u": F(1, 10 ** 6), "n": F(1, 10 ** 9)}
PREFIXABLE = {"m", "g", "s", "A", "K", "mol", "N", "J", "W", "Pa", "C", "V", "Ω", "Hz", "F", "L", "l", "eV", "T", "Wb"}


def _unit_atom(tok):
    m = re.fullmatch(r"(.+?)(?:\^?(-?\d+))?", tok)
    name, power = m.group(1), int(m.group(2) or 1)
    if name in UNITS:
        fac, dims = UNITS[name]
    elif len(name) > 1 and name[0] in PREFIXES and name[1:] in PREFIXABLE:
        fac, dims = UNITS[name[1:]]
        fac = F(fac) * F(PREFIXES[name[0]])
    elif len(name) > 2 and name[:2] == "da" and name[2:] in PREFIXABLE:
        fac, dims = UNITS[name[2:]]
        fac = F(fac) * 10
    else:
        raise ValueError(f"unknown unit {name!r}")
    return F(fac) ** power, tuple(d * power for d in dims)


def parse_unit(text):
    """'m/s^2', 'm s⁻²', 'kg·m/s', 'km/h', 'g/mol', 'J/(kg K)' -> (factor to SI, dims)."""
    s = (text or "").strip()
    if s in ("", "1", "none"):
        return F(1), DIM0
    s = s.translate(SUPERSCRIPTS).replace("·", " ").replace("*", " ").replace("^", "")
    s = s.replace("°C", "\u0000")
    if "\u0000" in s:
        raise ValueError("°C is an offset scale; convert temperatures to K or use differences in K")
    num, _, den = s.partition("/")
    den = den.strip().strip("()")
    fac, dims = F(1), [0] * 7
    for part, sign in ((num, 1), (den, -1)):
        for tok in part.split():
            if tok == "1":
                continue
            f_, d_ = _unit_atom(tok)
            fac *= f_ ** sign
            dims = [a + sign * b for a, b in zip(dims, d_)]
    return fac, tuple(dims)


def unit_text_norm(text):
    return re.sub(r"\s+", " ", (text or "").translate(SUPERSCRIPTS).replace("^", "").replace("·", " ").strip())


class Q:
    """A quantity in SI: exact sympy value and a dimension vector."""

    def __init__(self, value, dims):
        self.value, self.dims = sp.nsimplify(value) if isinstance(value, (int, F)) else value, tuple(dims)

    def __repr__(self):
        return f"Q({self.value}, {self.dims})"


def q_from(value_text, unit_text):
    fac, dims = parse_unit(unit_text)
    return Q(sp.Rational(str(value_text).replace("−", "-")) * sp.Rational(fac.numerator, fac.denominator), dims)


DIM_NAMES = ["m", "kg", "s", "A", "K", "mol", "cd"]


def dims_text(d):
    t = " ".join(f"{n}^{p}" if p != 1 else n for n, p in zip(DIM_NAMES, d) if p)
    return t or "no unit"


# Relative atomic masses as printed in WAEC/NECO/JAMB papers. A lesson names the table it uses.
ATOMIC_MASSES = {
    "waec_rounded_v1": {
        "H": 1, "He": 4, "Li": 7, "Be": 9, "B": 11, "C": 12, "N": 14, "O": 16, "F": 19, "Ne": 20, "Na": 23,
        "Mg": 24, "Al": 27, "Si": 28, "P": 31, "S": 32, "Cl": "35.5", "Ar": 40, "K": 39, "Ca": 40, "Cr": 52,
        "Mn": 55, "Fe": 56, "Co": 59, "Ni": 59, "Cu": "63.5", "Zn": 65, "Br": 80, "Ag": 108, "Sn": 119, "I": 127,
        "Ba": 137, "Pb": 207, "Hg": 201, "Au": 197,
    },
}
AVOGADRO_ROUNDED = "6.02e23"


def parse_formula(text):
    """'Ca(OH)2', 'CuSO4·5H2O', 'SO4^2-', 'Na^+', 'e^-' -> (Counter of atoms, charge)."""
    s = text.strip().translate(SUBSCRIPTS)
    s = re.sub(r"\((?:s|l|g|aq)\)$", "", s)
    charge = 0
    m = re.search(r"\^?([0-9]*)([+-])$", s.translate(SUPERSCRIPTS))
    if m and (s.find("^") >= 0 or re.search(r"[⁺⁻]$", text.strip())):
        s = s.translate(SUPERSCRIPTS)
        n = int(m.group(1) or 1)
        charge = n if m.group(2) == "+" else -n
        s = s[:m.start()]
    if s == "e":
        return {}, charge
    total = {}
    for part_index, part in enumerate(re.split(r"[·.]", s)):
        mult = 1
        mm = re.match(r"(\d+)(.*)", part)
        if part_index > 0 and mm:
            mult, part = int(mm.group(1)), mm.group(2)
        atoms = _formula_atoms(part)
        for k, v in atoms.items():
            total[k] = total.get(k, 0) + v * mult
    if not total:
        raise ValueError(f"empty formula {text!r}")
    return total, charge


def _formula_atoms(s):
    stack, i = [{}], 0
    while i < len(s):
        c = s[i]
        if c in "([":
            stack.append({})
            i += 1
        elif c in ")]":
            i += 1
            m = re.match(r"\d+", s[i:])
            n = int(m.group(0)) if m else 1
            i += len(m.group(0)) if m else 0
            top = stack.pop()
            for k, v in top.items():
                stack[-1][k] = stack[-1].get(k, 0) + v * n
        else:
            m = re.match(r"([A-Z][a-z]?)(\d*)", s[i:])
            if not m:
                raise ValueError(f"cannot read formula at {s[i:]!r}")
            stack[-1][m.group(1)] = stack[-1].get(m.group(1), 0) + int(m.group(2) or 1)
            i += len(m.group(0))
    if len(stack) != 1:
        raise ValueError(f"unbalanced brackets in formula {s!r}")
    return stack[0]


def molar_mass(formula, table_name):
    table = ATOMIC_MASSES.get(table_name)
    if table is None:
        raise ValueError(f"unknown atomic mass table {table_name!r}")
    atoms, _ = parse_formula(formula)
    total = sp.Rational(0)
    for el, n in atoms.items():
        if el not in table:
            raise ValueError(f"element {el} is not in table {table_name}")
        total += sp.Rational(str(table[el])) * n
    return total


def graph_series(visual, sid):
    if not visual or visual.get("template") != "xy_graph":
        raise ValueError("graph functions need the question's visual to be an xy_graph")
    p = visual["params"]
    for s in p.get("series", []):
        if s.get("id") == sid:
            xs = parse_unit(p["x_axis"].get("unit", ""))
            ys = parse_unit(p["y_axis"].get("unit", ""))
            return [(sp.Rational(str(x)), sp.Rational(str(y))) for x, y in s["points"]], xs, ys
    raise ValueError(f"no series {sid!r} in the graph")


def _interp(points, x):
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    raise ValueError(f"x = {x} is outside the plotted series")


def _area(points, a, b):
    xs = sorted({a, b} | {x for x, _ in points if a < x < b})
    return sum((x1 - x0) * (_interp(points, x0) + _interp(points, x1)) / 2 for x0, x1 in zip(xs, xs[1:]))


def eval_quantity_expr(expr, quantities, ctx):
    """Evaluate a structured physics/chemistry expression with units. No eval: whitelisted AST only."""
    tree = ast.parse(expr.replace("^", "**"), mode="eval")

    def need_dimless(q, what):
        if any(q.dims):
            raise ValueError(f"{what} needs a quantity with no unit, got {dims_text(q.dims)}")

    def const_arg(n):
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float, str)):
            return n.value
        raise ValueError("graph and chemistry functions take literal arguments")

    def build(n):
        if isinstance(n, ast.Expression):
            return build(n.body)
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)) and not isinstance(n.value, bool):
            return Q(sp.Rational(repr(n.value)), DIM0)
        if isinstance(n, ast.Name):
            if n.id == "pi":
                return Q(sp.pi, DIM0)
            if n.id not in quantities:
                raise ValueError(f"unknown quantity {n.id!r} in {expr!r}")
            return quantities[n.id]
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, (ast.USub, ast.UAdd)):
            v = build(n.operand)
            return Q(-v.value, v.dims) if isinstance(n.op, ast.USub) else v
        if isinstance(n, ast.BinOp):
            a, b = build(n.left), build(n.right)
            if isinstance(n.op, (ast.Add, ast.Sub)):
                if a.dims != b.dims:
                    raise ValueError(f"cannot add or subtract {dims_text(a.dims)} and {dims_text(b.dims)} in {expr!r}")
                return Q(a.value + b.value if isinstance(n.op, ast.Add) else a.value - b.value, a.dims)
            if isinstance(n.op, ast.Mult):
                return Q(a.value * b.value, tuple(x + y for x, y in zip(a.dims, b.dims)))
            if isinstance(n.op, ast.Div):
                if b.value == 0:
                    raise ValueError(f"division by zero in {expr!r}")
                return Q(a.value / b.value, tuple(x - y for x, y in zip(a.dims, b.dims)))
            if isinstance(n.op, ast.Pow):
                need_dimless(b, "an exponent")
                if not b.value.is_rational or abs(b.value) > MAX_POW:
                    raise ValueError("exponents must be small exact numbers")
                newd = tuple(sp.Rational(d) * b.value for d in a.dims)
                if any(not x.is_integer for x in newd):
                    raise ValueError(f"fractional unit power in {expr!r}")
                return Q(a.value ** b.value, tuple(int(x) for x in newd))
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and not n.keywords:
            f, args = n.func.id, n.args
            if f == "sqrt" and len(args) == 1:
                v = build(args[0])
                if any(d % 2 for d in v.dims):
                    raise ValueError(f"square root of {dims_text(v.dims)} has no whole unit")
                return Q(sp.sqrt(v.value), tuple(d // 2 for d in v.dims))
            if f in ("sin", "cos", "tan") and len(args) == 1:
                v = build(args[0])
                need_dimless(v, f)
                return Q(getattr(sp, f)(v.value * sp.pi / 180), DIM0)
            if f in ("mean", "median") and args:
                vs = [build(a) for a in args]
                if len({v.dims for v in vs}) != 1:
                    raise ValueError(f"{f} of quantities with different units")
                vals = sorted((v.value for v in vs), key=lambda z: float(z))
                if f == "mean":
                    return Q(sum(vals) / len(vals), vs[0].dims)
                k = len(vals)
                return Q(vals[k // 2] if k % 2 else (vals[k // 2 - 1] + vals[k // 2]) / 2, vs[0].dims)
            if f == "molar_mass" and len(args) == 1:
                g_mol = molar_mass(str(const_arg(args[0])), ctx["mass_table"])
                return Q(g_mol / 1000, (0, 1, 0, 0, 0, -1, 0))  # SI: kg/mol
            if f == "relative_mass" and len(args) == 1:
                return Q(molar_mass(str(const_arg(args[0])), ctx["mass_table"]), DIM0)
            if f in ("read_y", "gradient", "area") and len(args) in (2, 3):
                pts, (xf, xd), (yf, yd) = graph_series(ctx.get("visual"), str(const_arg(args[0])))
                nums = [sp.Rational(str(const_arg(a))) for a in args[1:]]
                if f == "read_y":
                    return Q(_interp(pts, nums[0]) * sp.Rational(yf.numerator, yf.denominator), yd)
                x0, x1 = nums
                if f == "gradient":
                    g = (_interp(pts, x1) - _interp(pts, x0)) / (x1 - x0)
                    fac = F(yf) / F(xf)
                    return Q(g * sp.Rational(fac.numerator, fac.denominator), tuple(a - b for a, b in zip(yd, xd)))
                fac = F(yf) * F(xf)
                return Q(_area(pts, x0, x1) * sp.Rational(fac.numerator, fac.denominator),
                         tuple(a + b for a, b in zip(yd, xd)))
        raise ValueError(f"unsupported expression part in {expr!r}")

    return build(tree)


def to_unit(q, unit_text):
    fac, dims = parse_unit(unit_text)
    if dims != q.dims:
        raise ValueError(f"unit {unit_text!r} ({dims_text(dims)}) does not match the computed {dims_text(q.dims)}")
    return sp.nsimplify(q.value / sp.Rational(fac.numerator, fac.denominator)) if q.value.is_rational else \
        q.value / sp.Rational(fac.numerator, fac.denominator)


def round_value(value, rule):
    d = Decimal(str(sp.N(value, 40)))
    if "decimal_places" in rule:
        return d.quantize(Decimal(1).scaleb(-rule["decimal_places"]), rounding=ROUND_HALF_UP)
    if "sig_figs" in rule:
        if d == 0:
            return d
        exp = d.adjusted() - rule["sig_figs"] + 1
        return d.quantize(Decimal(1).scaleb(exp), rounding=ROUND_HALF_UP)
    raise ValueError("round_to needs decimal_places or sig_figs")


def values_match(computed, stated_text, rule):
    stated = Decimal(str(stated_text).replace("−", "-"))
    if rule:
        return round_value(computed, rule) == stated
    if computed.is_rational:
        return sp.Rational(str(stated)) == computed
    return abs(Decimal(str(sp.N(computed, 40))) - stated) <= abs(stated) * Decimal("1e-12")


def number_in_text(value_text, unit, display):
    disp = unit_text_norm(display.replace("−", "-"))
    val = str(value_text).replace("−", "-")
    pat = r"(?<![\d.])" + re.escape(val) + r"(?![\d])"
    if unit and unit_text_norm(unit) not in ("", "1"):
        pat += r"\s*" + re.escape(unit_text_norm(unit))
    return re.search(pat, disp) is not None


# ====================================================================== v1.1: chemistry equations
ARROWS = ("→", "->", "⇌", "=")


def parse_equation_display(text):
    s = text.strip()
    arrow = next((a for a in ARROWS if a in s), None)
    if arrow is None:
        raise ValueError(f"no reaction arrow in {text!r}")
    left, right = s.split(arrow, 1)

    def side(t):
        out = []
        for term in re.split(r"\s+\+\s+", t.strip()):
            m = re.match(r"(\d*)\s*(.+)$", term.strip())
            out.append((int(m.group(1) or 1), m.group(2).strip()))
        return out

    return side(left), side(right)


def formula_key(f):
    atoms, charge = parse_formula(f)
    return tuple(sorted(atoms.items())), charge


def balance_state(reactants, products, coefs):
    tot = {}
    charge = 0
    for sign, items in ((1, reactants), (-1, products)):
        for f, c in items:
            atoms, ch = parse_formula(f)
            for k, v in atoms.items():
                tot[k] = tot.get(k, 0) + sign * c * v
            charge += sign * c * ch
    unbalanced = {k: v for k, v in tot.items() if v}
    return unbalanced, charge, coefs


# ====================================================================== v1.1: svg assets
SVG_BANNED = re.compile(r"<\s*script|<\s*foreignObject|\son[a-z]+\s*=|javascript:|<!DOCTYPE|<!ENTITY|"
                        r"(?:xlink:)?href\s*=\s*[\"'](?:https?:|//|data:)", re.I)


def svg_ids(text):
    root = ET.fromstring(text)
    return {el.attrib["id"] for el in root.iter() if "id" in el.attrib}


# ====================================================================== the validator
CORE_REPAIR_SCENES = ["sc_why", "sc_rule", "sc_boundary", "sc_worked"]
LINEAR_FORMATS = ("choose_solution", "number_line_match", "fill_step")
SPEAK_FORBIDDEN = re.compile(r"[0-9=<>≤≥+×÷/^²³√∑π−()\[\]{}*_|#@&%$€£₦→⇌]")
HUMAN_REVIEW_FORMATS = {
    "choose_option": "the key and distractors are judgement calls, not computed",
    "order_steps": "the correct order of a process is a fact for a subject expert to confirm",
    "label_diagram": "which label belongs on which part is a fact for a subject expert to confirm",
    "passage_comprehension": "the best answer to a reading question is a judgement; the quoted support was checked",
    "cloze": "the best word for the gap is a judgement; the gap position was checked",
    "error_correction": "whether the marked words are the error is a grammar judgement; the edit itself was checked",
}


def validate(lesson, schema, assets_root=None):
    res = Result()
    err, warn, review = res.errors.append, res.warnings.append, res.reviews.append
    contract = lesson.get("contract") if isinstance(lesson, dict) else None
    v11 = contract == V11

    # -------------------------------------------------------------- 1. schema
    for e in sorted(Draft202012Validator(schema).iter_errors(lesson), key=lambda e: list(e.path)):
        err(f"schema: {'/'.join(str(p) for p in e.path)}: {e.message[:160]}")
    if res.errors:
        res.report.append(f"FAILED at schema stage ({len(res.errors)} errors)")
        return res

    # -------------------------------------------------------------- 2. ids and references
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
        err(f"batches must contain every main scene exactly once. Missing: {set(main_scene_ids) - set(in_batches)}; "
            f"extra/duplicate: {[s for s in in_batches if in_batches.count(s) > 1 or s not in main_scene_ids]}")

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
    for core in CORE_REPAIR_SCENES:
        if core in main_scene_ids and not any(r["targets_scene"] == core for r in lesson["repair_library"]):
            warn(f"no repair scene targets {core}")

    # -------------------------------------------------------------- 3. language and policy lint
    learner_facing = {"scenes": lesson["scenes"], "questions": lesson["questions"],
                      "repair_library": lesson["repair_library"]}
    if v11:
        learner_facing["passages"] = lesson.get("passages", [])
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

    # -------------------------------------------------------------- 3b. v1.1 extras: speak text, assets, passages, visuals
    ctx = {"lesson": lesson, "assets": {}, "svg_ids": {}, "passages": {}, "mass_table": None}
    if v11:
        _v11_lint_and_resources(lesson, ctx, assets_root, err, warn, review)

    # -------------------------------------------------------------- 4. questions
    def check_option_speak(o, var, qid):
        sp_ = OPT_SPEAK.match(o["speak"])
        if not sp_:
            warn(f"{qid}/{o['id']}: option speak not in standard form")
            return
        op = "=" if sp_.group(2) == "equals" else ("<" if sp_.group(2) == "less than" else ">") + ("=" if sp_.group(3) else "")
        rest = sp_.group(4).split()
        if not rest:
            err(f"{qid}/{o['id']}: spoken option has no value")
            return
        neg = rest[0] == "negative"
        if neg:
            rest = rest[1:]
        if "over" in rest:
            return
        try:
            val = words_to_int(rest) * (-1 if neg else 1)
        except ValueError:
            err(f"{qid}/{o['id']}: cannot read the spoken number {' '.join(rest)!r}")
            return
        if "relation" in o and "solution" not in o:
            want_op, want_v = o["relation"]["op"], F(o["relation"]["rhs"])
        else:
            sol = o["solution"]
            want_op, want_v = sol["op"], F(sol["value"])
        if op != want_op or F(val) != want_v:
            err(f"{qid}/{o['id']}: spoken option does not match its solution")

    def common_option_rules(q, opts, key_name="display"):
        qid = q["id"]
        if sum(bool(o.get("correct")) for o in opts) != 1:
            err(f"{qid}: exactly one option must be correct")
        seen_disp = set()
        for o in opts:
            norm = re.sub(r"\s+", " ", str(o.get(key_name, "")).strip().lower())
            if norm in seen_disp:
                err(f"{qid}/{o['id']}: duplicate option text")
            seen_disp.add(norm)
            if not o["correct"] and not o.get("possible_interpretations"):
                err(f"{qid}/{o['id']}: incorrect option needs possible_interpretations (hypotheses only)")
            if o["correct"] and o.get("possible_interpretations") not in (None, ["Correct."]):
                err(f"{qid}/{o['id']}: correct option should not carry error interpretations")
            for hyp in o.get("possible_interpretations", []):
                if hyp != "Correct." and not re.match(r"Possible", hyp):
                    err(f"{qid}/{o['id']}: interpretation must be phrased as a hypothesis ('Possible: ...')")

    for q in lesson["questions"]:
        qid, fmt_, var = q["id"], q["format"], q.get("variable", "x")
        if q["evidence"]["objective_id"] not in objective_ids:
            err(f"{qid}: unknown objective in evidence")
        spec = q.get("math_spec")
        try:
            if fmt_ in LINEAR_FORMATS:
                if not spec:
                    err(f"{qid}: math_spec required for {fmt_}")
                    continue
                pts = points_for(boundary(spec))
                truth = rel_vec(spec, pts)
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
                    ctx_text = q["context"]["display"]
                    m = re.search(r"(\d+ [−+] \d*" + var + r")", ctx_text)
                    if not m:
                        err(f"{qid}: could not find the expression in the context text")
                    else:
                        for x in (F(0), F(1), F(-3), F(7, 2)):
                            if F(eval_text(m.group(1), x, var)) != lin_value(spec["lhs"], x):
                                err(f"{qid}: context expression {m.group(1)!r} differs from math_spec")
                                break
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
            elif v11:
                _check_v11_question(q, ctx, err, warn, review, common_option_rules)
            else:
                err(f"{qid}: format {fmt_} is not part of {contract}")
        except (ValueError, KeyError, TypeError, ZeroDivisionError, ET.ParseError) as e:
            err(f"{qid}: {type(e).__name__ if not isinstance(e, ValueError) else ''}{': ' if not isinstance(e, ValueError) else ''}{e}")

    # -------------------------------------------------------------- 5. slots, retention, flow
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

    if v11 and lesson["status"] == "APPROVED" and not any(
            r["reviewer"].startswith("human:") and r["result"] == "pass" for r in lesson["qa"]["reviews"]):
        err("status APPROVED needs a passed review whose reviewer starts with 'human:' (only a human approves)")

    # -------------------------------------------------------------- report
    wpm = 150
    main_words = sum(nwords(n["speak"]) for s in lesson["scenes"] for n in s["narration"])
    rep_words = sum(nwords(n["speak"]) for s in repair_scenes for n in s["narration"])
    chars = sum(len(n["speak"]) for s in all_scenes for n in s["narration"])
    qchars = sum(len(t) for q in lesson["questions"]
                 for t in all_strings({k: q[k] for k in ("stem", "hints", "feedback", "walkthrough") if k in q}))
    res.report.append(f"scenes: {len(lesson['scenes'])} main + {len(repair_scenes)} repair | questions: {len(qmap)} | "
                      f"batches: {len(lesson['flow']['batches'])}")
    res.report.append(f"narration (main path): {main_words} words ≈ {main_words / wpm * 60:.0f}s of audio ≈ "
                      f"{main_words / wpm:.1f} min; repairs: {rep_words} words")
    res.report.append(f"TTS characters if everything is pre-rendered: narration {chars}; "
                      f"question text/hints/feedback/walkthroughs ≈ {qchars}")
    for b in lesson["flow"]["batches"]:
        w = sum(nwords(n["speak"]) for sid in b["scene_ids"] for n in
                next((s for s in lesson["scenes"] if s["id"] == sid), {"narration": []})["narration"])
        res.report.append(f"  batch {b['id']}: {len(b['scene_ids'])} scenes, ~{w / wpm * 60:.0f}s narration")
    return res


# ---------------------------------------------------------------------- v1.1 resources and lint
def _v11_lint_and_resources(lesson, ctx, assets_root, err, warn, review):
    ref = lesson.get("reference_data", {})
    ctx["mass_table"] = ref.get("atomic_masses")

    def walk(o, path):
        if isinstance(o, dict):
            for k, v in o.items():
                if k == "speak" and isinstance(v, str) and SPEAK_FORBIDDEN.search(v):
                    bad = "".join(sorted(set(SPEAK_FORBIDDEN.findall(v))))
                    err(f"{path}: speak text must be words only (found {bad!r}): {v[:70]!r}")
                walk(v, f"{path}/{k}")
        elif isinstance(o, list):
            for i, v in enumerate(o):
                walk(v, f"{path}/{i}")

    walk({k: lesson.get(k) for k in ("scenes", "questions", "repair_library", "passages", "assets")}, "")

    for a in lesson.get("assets", []):
        aid = a["id"]
        if aid in ctx["assets"]:
            err(f"asset {aid}: duplicate id")
        ctx["assets"][aid] = a
        if a["source"]["kind"] == "licensed" and not a["source"].get("note"):
            err(f"asset {aid}: licensed assets need a licence note")
        if assets_root is None:
            review(f"asset {aid}: file not checked (no --assets-root given)")
            continue
        path = os.path.normpath(os.path.join(assets_root, a["path"]))
        if not path.startswith(os.path.normpath(assets_root) + os.sep):
            err(f"asset {aid}: path escapes the assets folder")
            continue
        if not os.path.isfile(path):
            err(f"asset {aid}: file {a['path']} not found")
            continue
        with open(path, "rb") as fh:
            data = fh.read()
        if hashlib.sha256(data).hexdigest() != a["sha256"]:
            err(f"asset {aid}: sha256 does not match the file")
        if len(data) > 512 * 1024:
            err(f"asset {aid}: larger than 512 KB")
        if a["media_type"] == "image/svg+xml":
            text = data.decode("utf-8", errors="replace")
            if SVG_BANNED.search(text):
                err(f"asset {aid}: SVG contains scripts, event handlers, external links or entity declarations")
                continue
            try:
                ctx["svg_ids"][aid] = svg_ids(text)
            except ET.ParseError as e:
                err(f"asset {aid}: SVG is not well-formed XML ({e})")
        review(f"asset {aid}: diagram accuracy (labels, units, proportions) needs a human reviewer")

    for p in lesson.get("passages", []):
        pid = p["id"]
        if pid in ctx["passages"]:
            err(f"passage {pid}: duplicate id")
        ctx["passages"][pid] = p
        para_ids = [x["id"] for x in p["paragraphs"]]
        if len(set(para_ids)) != len(para_ids):
            err(f"passage {pid}: duplicate paragraph ids")
        if p["source"]["kind"] == "licensed" and not p["source"].get("note"):
            err(f"passage {pid}: licensed passages need a licence note")
        if p["source"]["kind"] != "original":
            review(f"passage {pid}: source is {p['source']['kind']}; confirm the right to publish it")

    for sc in lesson["scenes"] + [r["scene"] for r in lesson["repair_library"]]:
        targets = _check_visual(sc["visual"], f"{sc['id']}", ctx, err, warn, review)
        if targets is not None:
            for c in sc["cues"]:
                if c["target"] not in targets:
                    err(f"{sc['id']}/{c['id']}: cue target {c['target']!r} is not an element of the {sc['visual']['template']}")


def _ids_unique(items, where, err):
    ids = [i.get("id") for i in items]
    if None in ids or len(set(ids)) != len(ids):
        err(f"{where}: every element needs a unique id")
    return set(ids) - {None}


def _check_visual(vis, where, ctx, err, warn, review):
    """Checks the parameters of the v1.1 templates. Returns the element ids cues may target, or None."""
    t, p = vis["template"], vis.get("params", {})
    if t == "geometric_figure":
        pts = p.get("points", {})
        if not isinstance(pts, dict) or not pts:
            err(f"{where}: geometric_figure needs points")
            return None
        targets = set(pts)
        for seg in p.get("segments", []):
            if seg.get("from") not in pts or seg.get("to") not in pts:
                err(f"{where}: segment {seg.get('id')} uses an unknown point")
        targets |= _ids_unique(p.get("segments", []), where + " segments", err)
        for a in p.get("angles", []):
            if any(a.get(k) not in pts for k in ("vertex", "from", "to")):
                err(f"{where}: angle {a.get('id')} uses an unknown point")
                continue
            if "value_deg" in a:
                vx, vy = pts[a["vertex"]]
                ax, ay = pts[a["from"]]
                bx, by = pts[a["to"]]
                ang = math.degrees(abs(math.atan2(ay - vy, ax - vx) - math.atan2(by - vy, bx - vx)))
                ang = 360 - ang if ang > 180 else ang
                if a.get("reflex"):
                    ang = 360 - ang
                if abs(ang - float(F(str(a["value_deg"])))) > 1.0 and not p.get("not_to_scale"):
                    err(f"{where}: angle {a['id']} is drawn as {ang:.1f}° but labelled {a['value_deg']}°")
        targets |= _ids_unique(p.get("angles", []), where + " angles", err)
        ratios = []
        for ln in p.get("lengths", []):
            seg = next((s for s in p.get("segments", []) if s.get("id") == ln.get("segment")), None)
            if seg is None:
                err(f"{where}: length {ln.get('id')} names an unknown segment")
                continue
            if "value" in ln:
                (x1, y1), (x2, y2) = pts[seg["from"]], pts[seg["to"]]
                ratios.append(math.hypot(x2 - x1, y2 - y1) / float(F(str(ln["value"]))))
        if ratios and not p.get("not_to_scale") and max(ratios) > min(ratios) * 1.03:
            err(f"{where}: lengths are not drawn to scale; set not_to_scale true and say so in the caption")
        if p.get("not_to_scale"):
            review(f"{where}: figure is marked not to scale")
        targets |= _ids_unique(p.get("lengths", []), where + " lengths", err)
        return targets
    if t in ("xy_graph", "coordinate_grid"):
        xa, ya = p.get("x_axis", {}), p.get("y_axis", {})
        for name, ax in (("x_axis", xa), ("y_axis", ya)):
            if "min" not in ax or "max" not in ax or F(str(ax["min"])) >= F(str(ax["max"])):
                err(f"{where}: {name} needs min < max")
                return None
            if t == "xy_graph":
                if not ax.get("label"):
                    err(f"{where}: {name} needs a label")
                try:
                    parse_unit(ax.get("unit", ""))
                except ValueError as e:
                    err(f"{where}: {name}: {e}")
        targets = _ids_unique(p.get("series", []), where + " series", err) | _ids_unique(p.get("markers", []), where + " markers", err)
        for s in p.get("series", []):
            xs = [F(str(x)) for x, _ in s.get("points", [])]
            if len(xs) < 2 or any(b <= a for a, b in zip(xs, xs[1:])):
                err(f"{where}: series {s.get('id')} needs 2+ points with increasing x")
            for x, y in s.get("points", []):
                if not (F(str(xa["min"])) <= F(str(x)) <= F(str(xa["max"])) and F(str(ya["min"])) <= F(str(y)) <= F(str(ya["max"]))):
                    err(f"{where}: point ({x}, {y}) of series {s.get('id')} is outside the axes")
        return targets
    if t == "labelled_diagram":
        aid = p.get("asset")
        if aid not in ctx["assets"]:
            err(f"{where}: labelled_diagram asset {aid!r} is not declared in assets")
            return None
        hs = _ids_unique(p.get("hotspots", []), where + " hotspots", err)
        if aid in ctx["svg_ids"]:
            missing = hs - ctx["svg_ids"][aid]
            if missing:
                err(f"{where}: hotspots {sorted(missing)} are not element ids in {aid}")
        return hs
    if t == "process_flow":
        nodes = _ids_unique(p.get("nodes", []), where + " nodes", err)
        for e in p.get("edges", []):
            if e.get("from") not in nodes or e.get("to") not in nodes:
                err(f"{where}: edge {e.get('id')} joins unknown nodes")
        return nodes | _ids_unique(p.get("edges", []), where + " edges", err)
    if t == "table":
        cols = p.get("columns", [])
        if not cols:
            err(f"{where}: table needs columns")
            return None
        for r in p.get("rows", []):
            if len(r.get("cells", [])) != len(cols):
                err(f"{where}: row {r.get('id')} has {len(r.get('cells', []))} cells for {len(cols)} columns")
        return _ids_unique(p.get("rows", []), where + " rows", err) | _ids_unique(cols, where + " columns", err)
    if t == "text_highlight":
        pas = ctx["passages"].get(p.get("passage_id"))
        if pas is None:
            err(f"{where}: text_highlight names unknown passage {p.get('passage_id')!r}")
            return None
        paras = {x["id"]: x["text"] for x in pas["paragraphs"]}
        for s in p.get("spans", []):
            if s.get("paragraph_id") not in paras or s.get("quote", "\u0000") not in paras[s["paragraph_id"]]:
                err(f"{where}: span {s.get('id')} quote is not in paragraph {s.get('paragraph_id')}")
        return _ids_unique(p.get("spans", []), where + " spans", err) | set(paras)
    if t == "equation_lines":
        return _ids_unique(p.get("lines", []), where + " lines", err)
    if t == "circuit":
        comps = _ids_unique(p.get("components", []), where + " components", err)
        kinds = {"cell", "battery", "resistor", "variable_resistor", "bulb", "switch", "ammeter", "voltmeter",
                 "fuse", "capacitor", "diode", "wire_junction"}
        for c in p.get("components", []):
            if c.get("type") not in kinds:
                err(f"{where}: component {c.get('id')} has unknown type {c.get('type')!r}")
        for w in p.get("wires", []):
            if w.get("from") not in comps or w.get("to") not in comps:
                err(f"{where}: wire {w.get('id')} joins unknown components")
        return comps | _ids_unique(p.get("wires", []), where + " wires", err)
    if t == "vector_diagram":
        for v in p.get("vectors", []):
            if F(str(v.get("magnitude", -1))) < 0:
                err(f"{where}: vector {v.get('id')} needs a non-negative magnitude")
            try:
                parse_unit(v.get("unit", ""))
            except ValueError as e:
                err(f"{where}: vector {v.get('id')}: {e}")
        return _ids_unique(p.get("vectors", []), where + " vectors", err)
    if t == "energy_profile":
        levels = p.get("levels", [])
        targets = _ids_unique(levels, where + " levels", err)
        return targets
    return None  # v1 templates: parameters are defined by the app registry


# ---------------------------------------------------------------------- v1.1 questions
def _question_text(q):
    return q["stem"]["display"] + "\n" + q.get("context", {}).get("display", "")


def _check_v11_question(q, ctx, err, warn, review, common_option_rules):
    qid, fmt_ = q["id"], q["format"]
    lesson = ctx["lesson"]
    if "visual" in q:
        _check_visual(q["visual"], qid, ctx, err, warn, review)
    if fmt_ in HUMAN_REVIEW_FORMATS:
        review(f"{qid} ({fmt_}): {HUMAN_REVIEW_FORMATS[fmt_]}")

    if fmt_ == "formulate_relation":
        spec = q["math_spec"]
        var = q.get("variable", "x")
        # test around every option's boundary too, so options far outside -40..40 are still told apart
        pts = points_for(boundary(spec), *[boundary(o["relation"]) for o in q["options"]])
        truth = rel_vec(spec, pts)
        common_option_rules(q, q["options"])
        seen = []
        for o in q["options"]:
            ov = rel_vec(o["relation"], pts)
            if text_vec(o["display"], pts, var) != ov:
                err(f"{qid}/{o['id']}: display does not match its relation")
            if (ov == truth) != o["correct"]:
                err(f"{qid}/{o['id']}: marked correct={o['correct']} but substitution says "
                    f"{'equivalent' if ov == truth else 'not equivalent'} to math_spec")
            if ov in seen:
                err(f"{qid}/{o['id']}: duplicate option (same solution set as another)")
            seen.append(ov)
        if "answer" in q:
            b = boundary(spec)
            if spec["op"] == "=" and F(q["answer"]) != b:
                err(f"{qid}: answer {q['answer']} does not solve the relation (solution {b})")

    elif fmt_ == "expression_equivalence":
        vs = q["variables"]
        tgt = q["target"]
        texpr = to_sympy(tgt["expression"], vs, False)
        if tgt["display"] not in q["stem"]["display"]:
            err(f"{qid}: target display {tgt['display']!r} does not appear in the stem")
        if not sym_equal(to_sympy(tgt["display"], vs), texpr, vs):
            err(f"{qid}: target display does not match target expression")
        common_option_rules(q, q["options"])
        seen = []
        for o in q["options"]:
            oe = to_sympy(o["expression"], vs, False)
            if not sym_equal(to_sympy(o["display"], vs), oe, vs):
                err(f"{qid}/{o['id']}: display does not match expression")
            eq = sym_equal(oe, texpr, vs)
            if eq != o["correct"]:
                err(f"{qid}/{o['id']}: marked correct={o['correct']} but algebra says "
                    f"{'equivalent' if eq else 'not equivalent'} to the target")
            if any(sym_equal(oe, s_, vs) for s_ in seen):
                err(f"{qid}/{o['id']}: duplicate option (equivalent to another option)")
            seen.append(oe)
            if q.get("require_form") == "factorised" and o["correct"] and sp.expand(oe) == oe and len(sp.Add.make_args(oe)) > 1:
                err(f"{qid}/{o['id']}: the correct option must be in factorised form")

    elif fmt_ == "solve_equation":
        vs = q["variables"]
        for e in q["equations"]:
            if e["display"] not in _question_text(q):
                err(f"{qid}: equation {e['display']!r} is not shown in the stem or context")
            l_, r_ = split_equation(e["display"])
            if not sym_equal(to_sympy(l_, vs) - to_sympy(r_, vs),
                             to_sympy(e["lhs"], vs, False) - to_sympy(e["rhs"], vs, False), vs):
                err(f"{qid}: equation display {e['display']!r} does not match lhs/rhs")
        truth = real_solutions(q["equations"], vs)
        if not truth:
            err(f"{qid}: the equations have no real solution or infinitely many; not supported")
            return
        common_option_rules(q, q["options"])
        seen = []
        for o in q["options"]:
            got = assignment_set(o["solutions"], vs)
            shown = set()
            pairs = parse_assignment_display(o["display"], vs)
            if len(vs) == 1:
                shown = {frozenset([(k, sp.nsimplify(sp.simplify(v)))]) for k, v in pairs}
            else:
                shown = {frozenset((k, sp.nsimplify(sp.simplify(v))) for k, v in pairs)}
            if not same_solution_sets(shown, got):
                err(f"{qid}/{o['id']}: display does not match its solutions")
            is_true = same_solution_sets(got, truth)
            if is_true != o["correct"]:
                err(f"{qid}/{o['id']}: marked correct={o['correct']} but solving says {'it is' if is_true else 'it is not'} "
                    f"the full real solution set")
            if any(same_solution_sets(got, s_) for s_ in seen):
                err(f"{qid}/{o['id']}: duplicate option")
            seen.append(got)

    elif fmt_ == "step_error_spotting":
        vs = q["variables"]
        steps = q["steps"]
        if len(steps) < 3:
            err(f"{qid}: need at least 3 lines")
            return
        kind = q["step_kind"]
        built = []
        for i, s in enumerate(steps, 1):
            if kind == "expression":
                e = to_sympy(s["expr"], vs, False)
                disp = re.sub(r"^\s*=\s*", "", s["display"])
                if not sym_equal(to_sympy(disp, vs), e, vs):
                    err(f"{qid}: line {i} text does not match its expression")
                built.append(e)
            else:
                l_, r_ = split_equation(s["display"])
                e = (to_sympy(s["lhs"], vs, False), to_sympy(s["rhs"], vs, False))
                if not sym_equal(to_sympy(l_, vs) - to_sympy(r_, vs), e[0] - e[1], vs):
                    err(f"{qid}: line {i} text does not match its lhs/rhs")
                built.append(e)

        def same(a, b):
            if kind == "expression":
                return sym_equal(a, b, vs)
            if len(vs) == 1:
                syms = [sp.Symbol(vs[0], real=True)]
                return sp.solveset(a[0] - a[1], syms[0], sp.S.Reals) == sp.solveset(b[0] - b[1], syms[0], sp.S.Reals)
            pivot = sp.Symbol(q["pivot"], real=True)
            others = [sp.Symbol(v, real=True) for v in vs if v != q["pivot"]]
            rng = random.Random(11)
            for _ in range(6):
                sub = {s_: sp.Rational(rng.randint(1, 60), rng.randint(1, 7)) for s_ in others}
                sa = set(sp.solve((a[0] - a[1]).subs(sub), pivot))
                sb = set(sp.solve((b[0] - b[1]).subs(sub), pivot))
                if {sp.nsimplify(x) for x in sa} != {sp.nsimplify(x) for x in sb}:
                    return False
            return True

        first = next((i for i in range(1, len(built)) if not same(built[i], built[0])), None)
        if first is None:
            err(f"{qid}: no wrong line found, but the item claims one")
        elif first + 1 != q["first_wrong_step"]:
            err(f"{qid}: first_wrong_step is {q['first_wrong_step']} but the algebra finds line {first + 1}")

    elif fmt_ in ("numeric_answer", "choose_value"):
        _check_numeric(q, ctx, err, warn, review, common_option_rules)

    elif fmt_ == "balance_equation":
        eq = q["equation"]
        reac, prod = eq["reactants"], eq["products"]
        for f in reac + prod:
            parse_formula(f)
            if f.translate(SUBSCRIPTS) not in _question_text(q).translate(SUBSCRIPTS):
                err(f"{qid}: formula {f} is not shown in the stem or context")
        common_option_rules(q, q["options"])
        n = len(reac) + len(prod)
        seen = []
        for o in q["options"]:
            co = o["coefficients"]
            if len(co) != n or any(c < 1 for c in co):
                err(f"{qid}/{o['id']}: need {n} positive whole-number coefficients")
                continue
            left, right = parse_equation_display(o["display"])
            want_l = [(c, formula_key(f)) for c, f in zip(co[:len(reac)], reac)]
            want_r = [(c, formula_key(f)) for c, f in zip(co[len(reac):], prod)]
            if [(c, formula_key(f)) for c, f in left] != want_l or [(c, formula_key(f)) for c, f in right] != want_r:
                err(f"{qid}/{o['id']}: display does not match the coefficients and formulas")
            unbalanced, charge, _ = balance_state(list(zip(reac, co[:len(reac)])), list(zip(prod, co[len(reac):])), co)
            balanced = not unbalanced and charge == 0
            if o["correct"]:
                if not balanced:
                    err(f"{qid}/{o['id']}: marked correct but not balanced (atoms off: {unbalanced}, charge off: {charge})")
                elif math.gcd(*co) != 1:
                    err(f"{qid}/{o['id']}: balanced, but the coefficients are not in lowest terms")
            elif balanced:
                err(f"{qid}/{o['id']}: distractor is actually balanced; it must contain a real error")
            if co in seen:
                err(f"{qid}/{o['id']}: duplicate coefficients")
            seen.append(co)

    elif fmt_ == "order_steps":
        ids = _ids_unique(q["items"], qid + " items", err)
        order = q["correct_order"]
        if sorted(order) != sorted(ids) or len(order) != len(q["items"]):
            err(f"{qid}: correct_order must list every item exactly once")
        if len(ids) < 3:
            err(f"{qid}: order_steps needs at least 3 items")
        if "options" in q:
            common_option_rules(q, q["options"])
            seen = []
            for o in q["options"]:
                if sorted(o["order"]) != sorted(ids):
                    err(f"{qid}/{o['id']}: order must list every item exactly once")
                if (o["order"] == order) != o["correct"]:
                    err(f"{qid}/{o['id']}: marked correct={o['correct']} but its order "
                        f"{'matches' if o['order'] == order else 'differs from'} correct_order")
                if o["order"] in seen:
                    err(f"{qid}/{o['id']}: duplicate order")
                seen.append(o["order"])

    elif fmt_ == "label_diagram":
        vis = q.get("visual")
        if not vis or vis["template"] != "labelled_diagram":
            err(f"{qid}: label_diagram needs a labelled_diagram visual")
            return
        hs = {h["id"] for h in vis["params"].get("hotspots", [])}
        used = [lb["hotspot"] for lb in q["labels"]]
        if len(set(used)) != len(used):
            err(f"{qid}: two labels point at the same part")
        for lb in q["labels"]:
            if lb["hotspot"] not in hs:
                err(f"{qid}/{lb['id']}: unknown hotspot {lb['hotspot']}")
        texts = [lb["display"].strip().lower() for lb in q["labels"] + q.get("distractor_labels", [])]
        if len(set(texts)) != len(texts):
            err(f"{qid}: label texts must be unique")
        _ids_unique(q["labels"] + q.get("distractor_labels", []), qid + " labels", err)

    elif fmt_ == "passage_comprehension":
        pas = ctx["passages"].get(q["passage_id"])
        if pas is None:
            err(f"{qid}: unknown passage {q['passage_id']}")
            return
        paras = {x["id"]: x["text"] for x in pas["paragraphs"]}
        if not q["support_spans"]:
            err(f"{qid}: the correct answer needs at least one supporting quote")
        for s_ in q["support_spans"]:
            if s_["paragraph_id"] not in paras:
                err(f"{qid}: support span names unknown paragraph {s_['paragraph_id']}")
            elif s_["quote"] not in paras[s_["paragraph_id"]]:
                err(f"{qid}: quote {s_['quote'][:40]!r} is not word-for-word in paragraph {s_['paragraph_id']}")
        common_option_rules(q, q["options"])

    elif fmt_ == "cloze":
        pas = ctx["passages"].get(q["passage_id"])
        if pas is None:
            err(f"{qid}: unknown passage {q['passage_id']}")
            return
        token = "[[" + q["gap_id"] + "]]"
        count = sum(x["text"].count(token) for x in pas["paragraphs"])
        if count != 1:
            err(f"{qid}: gap {token} must appear exactly once in the passage (found {count})")
        common_option_rules(q, q["options"])
        for o in q["options"]:
            if "[[" in o["display"] or "\n" in o["display"]:
                err(f"{qid}/{o['id']}: option must be the words for the gap only")

    elif fmt_ == "error_correction":
        sentence = q["sentence"]
        if sentence not in q["stem"]["display"]:
            err(f"{qid}: the sentence is not shown in the stem")
        if sentence.count(q["error_text"]) != 1:
            err(f"{qid}: error_text must occur exactly once in the sentence")
        if sentence.replace(q["error_text"], q["correction"], 1) != q["corrected_sentence"]:
            err(f"{qid}: corrected_sentence is not the sentence with error_text replaced by correction")
        if q["error_text"] == q["correction"]:
            err(f"{qid}: correction is the same as the error")
        common_option_rules(q, q["options"])
        keyed = [o for o in q["options"] if o["correct"]]
        if keyed and keyed[0]["display"] != q["correction"]:
            err(f"{qid}: the correct option must show exactly the correction")

    elif fmt_ == "choose_option":
        common_option_rules(q, q["options"])
        if len(q["options"]) < 3:
            err(f"{qid}: choose_option needs at least 3 options")

    else:
        err(f"{qid}: unknown format {fmt_}")


def _check_numeric(q, ctx, err, warn, review, common_option_rules):
    qid = q["id"]
    calc = q["calculation"]
    qctx = {"mass_table": ctx["mass_table"], "visual": q.get("visual")}
    text = _question_text(q)
    quantities = {}
    for name, spec in calc.get("quantities", {}).items():
        if "molar_mass_of" in spec:
            if not ctx["mass_table"]:
                raise ValueError("molar_mass_of needs reference_data.atomic_masses")
            quantities[name] = Q(molar_mass(spec["molar_mass_of"], ctx["mass_table"]) / 1000, (0, 1, 0, 0, 0, -1, 0))
            continue
        quantities[name] = q_from(spec["value"], spec.get("unit", ""))
        if spec.get("shown", True) and not number_in_text(spec["value"], spec.get("unit", ""), text):
            err(f"{qid}: quantity {name} = {spec['value']} {spec.get('unit', '')} is not shown to the learner "
                f"in the stem or context")
    if "molar_mass(" in calc["expression"] or "relative_mass(" in calc["expression"]:
        if not ctx["mass_table"]:
            raise ValueError("molar_mass() needs reference_data.atomic_masses")
        for el in re.findall(r"[A-Z][a-z]?", " ".join(re.findall(r"(?:molar|relative)_mass\(['\"]([^'\"]+)", calc["expression"]))):
            if not re.search(rf"\b{el}\s*=\s*\d", text):
                warn(f"{qid}: relative atomic mass of {el} is not printed in the stem (exam papers print them)")
    result = eval_quantity_expr(calc["expression"], quantities, qctx)
    ans = q["answer"]
    rule = ans.get("round_to")
    value_in_unit = to_unit(result, ans.get("unit", ""))
    if not values_match(value_in_unit, ans["value"], rule):
        shown = round_value(value_in_unit, rule) if rule else sp.N(value_in_unit, 8)
        err(f"{qid}: answer {ans['value']} {ans.get('unit', '')} but the calculation gives {shown}")
    if q["format"] == "numeric_answer":
        tol = Decimal(str(q.get("input_tolerance", "0")))
        if tol < 0 or tol > Decimal("0.05"):
            err(f"{qid}: input_tolerance must be between 0 and 0.05")
        if not rule and not value_in_unit.is_rational:
            err(f"{qid}: the answer is not exact; give round_to so the learner knows how to round")
        for alt in ans.get("accept_units", []):
            to_unit(result, alt)  # raises if the alternative unit has other dimensions
        return
    common_option_rules(q, q["options"])
    seen = []
    for o in q["options"]:
        if not number_in_text(o["value"], o.get("unit", ans.get("unit", "")), o["display"]):
            err(f"{qid}/{o['id']}: display does not show its value and unit")
        ov = q_from(o["value"], o.get("unit", ans.get("unit", "")))
        try:
            ov_in = to_unit(ov, ans.get("unit", ""))
        except ValueError:
            ov_in = None
        is_right = ov_in is not None and values_match(value_in_unit, str(o["value"]) if o.get("unit", ans.get("unit", "")) == ans.get("unit", "") else str(sp.N(ov_in, 30)), rule)
        if is_right != o["correct"]:
            err(f"{qid}/{o['id']}: marked correct={o['correct']} but the calculation says it is {'right' if is_right else 'wrong'}")
        key = (ov.dims, sp.nsimplify(ov.value))
        if key in seen:
            err(f"{qid}/{o['id']}: duplicate option (same quantity as another)")
        seen.append(key)
        if not o["correct"]:
            if "error_expression" in o:
                wrong = eval_quantity_expr(o["error_expression"], quantities, qctx)
                # A learner's slip often has the wrong dimensions (m*h written in J), so compare the number
                # the slip produces in SI units with the option's number in SI units.
                ofac, _ = parse_unit(o.get("unit", ans.get("unit", "")))
                wv = wrong.value / sp.Rational(ofac.numerator, ofac.denominator)
                if not values_match(sp.nsimplify(wv) if wv.is_rational else wv, o["value"], rule):
                    err(f"{qid}/{o['id']}: error_expression gives {sp.N(wv, 8)}, not the option value {o['value']}")
            else:
                review(f"{qid}/{o['id']}: distractor has no error_expression, so the error it stands for was not computed")


# ====================================================================== CLI
def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--")]
    assets_root = None
    if "--assets-root" in argv:
        assets_root = argv[argv.index("--assets-root") + 1]
        args = [a for a in args if a != assets_root]
    if len(args) != 2:
        print(__doc__)
        return 2
    with open(args[0], encoding="utf-8") as fh:
        lesson = json.load(fh)
    with open(args[1], encoding="utf-8") as fh:
        schema = json.load(fh)
    res = validate(lesson, schema, assets_root)
    for line in res.report:
        print(line)
    for r in res.reviews:
        print("REVIEW:", r)
    for w in res.warnings:
        print("WARN:", w)
    if res.errors:
        print("\n".join("ERROR: " + e for e in res.errors))
        print(f"\nFAILED: {len(res.errors)} errors, {len(res.warnings)} warnings")
        return 1
    print(f"\nPASSED: 0 errors, {len(res.warnings)} warnings, {len(res.reviews)} items for human review")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
