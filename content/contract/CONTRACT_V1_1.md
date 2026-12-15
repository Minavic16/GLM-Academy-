# Quira lesson contract v1.1 (additive)

`quira.lesson.v1.1` extends `quira.lesson.v1` so Mathematics beyond linear relations, Physics, Chemistry, Biology and English can be written and checked by code. It is additive: every v1 field, rule and check still applies. v1 lessons stay valid as v1 and keep being validated with the v1 schema. A lesson moves to v1.1 only when it needs something new.

Files:

- Schema: `content/contract/quira.lesson.v1.1.schema.json`
- Validator: `content/tools/validate_lesson.py` (validates both v1 and v1.1)
- Tests and reference examples: `content/tools/test_validator.py`

```
python3 -I content/tools/validate_lesson.py LESSON.json content/contract/quira.lesson.v1.1.schema.json --assets-root content/assets
```

The validator needs `jsonschema` and, for v1.1, `sympy` (`pip install jsonschema==4.26.0 sympy==1.14.0`).

## 1. What changed at the top level

| Field | Required | Meaning |
|---|---|---|
| `contract` | yes | `"quira.lesson.v1.1"` |
| `subject` | yes | `mathematics`, `physics`, `chemistry`, `biology` or `english`. Must match the folder `content/lessons/<subject>/`. |
| `title` | no | Learner-facing title. |
| `reference_data.atomic_masses` | for moles | Name of the relative atomic mass table. Only `waec_rounded_v1` exists (H 1, C 12, O 16, Na 23, Cl 35.5, Cu 63.5, ...). |
| `assets[]` | for diagrams | `{id, path, sha256, media_type, alt{display,speak}, source{kind, note}}`. `path` is relative to `content/assets/`. SVG only for now (PNG/WebP allowed by the schema, max 512 KB). |
| `passages[]` | for English | `{id, title, source{kind, note}, paragraphs[{id, text, speak}]}`. A cloze gap is written `[[g1]]` inside `text`. |
| `misconceptions[].status` | | `candidate` or `accepted` (CDG misconceptions that were accepted). |

`source.kind` is `original`, `licensed` (needs a `note` with the licence) or `public_domain`. Past-question passages and textbook diagrams are usually copyrighted: do not paste them in. The content repository is public.

## 2. New rules for every v1.1 lesson

1. **`speak` must be words only.** No digits and no symbols (`= < > + − × ÷ / ^ ² √ ( ) → %` and the naira sign). Write "twenty five grams", "metres per second squared", "H two O". v1 asked for this in the brief; v1.1 enforces it.
2. **Only a human approves.** `status: APPROVED` needs a passing review whose `reviewer` starts with `human:` (for example `human:kerob`).
3. **Every check slot rule from v1 still holds.** Same format inside a slot, three or more variants, at least one non-routine slot.
4. **Cue targets are checked** for the new templates: a cue's `target` must be an element id of the scene's visual.
5. **Some keys cannot be proved by code.** The validator prints them as `REVIEW:` lines (not warnings, they do not fail the lesson). The checker models and the human reviewer must look at every one.

## 3. Question formats

All formats keep the v1 question fields: `id, stage, bloom, format, stem{display,speak}, evidence, hints[3], feedback, walkthrough`. Questions may now carry a `visual` too (for a graph or a diagram).
Options keep `{id, display, speak, correct}`, exactly one correct, and every distractor needs `possible_interpretations` starting with "Possible:".

| Format | Subject use | Extra fields | What the validator proves |
|---|---|---|---|
| `formulate_relation` | Maths word problems | `context`, `math_spec`, options with `relation`, optional `answer` | The keyed equation is equivalent to `math_spec`, distractors are not, displays match, `answer` solves it. The equation no longer has to appear in the story. |
| `expression_equivalence` | Expand, factorise, simplify, indices, fractions | `variables`, `target{display, expression}`, options with `expression`, optional `require_form: factorised` | The target is in the stem; displays match their expressions; the key is algebraically equal to the target, distractors are not (sympy). |
| `solve_equation` | Quadratics, simultaneous, fractional, indicial | `variables`, `equations[{display, lhs, rhs}]`, options with `solutions[{x: "3"}, ...]` | The equation is shown; the key is the full real solution set, a partial set is wrong; displays like `x = 3 or x = −2` match. |
| `step_error_spotting` | Any algebra or physics rearrangement | `variables`, `step_kind: expression or equation`, `steps[{display, speak, expr or lhs/rhs}]`, `first_wrong_step`, `pivot` for multi-letter equations | Each line's text matches its structure; the first line that is not equivalent to line 1 is the one keyed. |
| `numeric_answer` | Physics, Chemistry, Maths calculations (typed answer) | `calculation{expression, quantities}`, `answer{value, unit, round_to, accept_units}`, `input_tolerance` | Every given quantity is printed in the stem with its unit; the formula is dimensionally correct; the answer equals the calculation after the stated rounding; the answer's unit has the right dimensions. |
| `choose_value` | Same, multiple choice | as above plus options with `value`, `unit`, optional `error_expression` | As above; the key equals the calculation, distractors do not (also after unit conversion, so "0.2 kJ" cannot be a distractor for 200 J); each `error_expression` really gives the distractor's number. |
| `balance_equation` | Chemistry | `equation{reactants[], products[]}`, options with `coefficients[]` | Formulas are in the stem; displays match coefficients; the key balances atoms and charge in lowest terms; every distractor is unbalanced. |
| `order_steps` | Biology processes, procedures | `items[{id, display, speak}]`, `correct_order[]`, optional sequence options with `order[]` | The order uses every item once; option orders are distinct. REVIEW: the biology fact. |
| `label_diagram` | Biology, apparatus | `visual` = `labelled_diagram`, `labels[{id, display, speak, hotspot}]`, `distractor_labels[]` | The SVG exists, its hash matches, it has no scripts or links; every hotspot is an element id in the SVG; one label per part. REVIEW: which label is right. |
| `passage_comprehension` | English reading | `passage_id`, `support_spans[{paragraph_id, quote}]`, options | Each supporting quote is word for word in the passage. REVIEW: the best answer. |
| `cloze` | English | `passage_id`, `gap_id`, options | The gap `[[gap_id]]` appears exactly once. REVIEW: the best word. |
| `error_correction` | English grammar | `sentence`, `error_text`, `correction`, `corrected_sentence`, options | The sentence is in the stem; the error occurs once; the corrected sentence is exactly the edit; the keyed option is the correction. REVIEW: the grammar call. |
| `choose_option` | Concept questions in any subject | options, `rationale{display, speak}` | Exactly one key, distinct options, hypotheses. REVIEW: everything else. Use only when no checkable format fits. |

The four v1 formats (`choose_solution`, `fill_step`, `number_line_match`, `error_spotting`) are unchanged.

### 3.1 Calculations with units

`calculation.expression` uses quantity names, numbers, `+ - * / **`, and the functions `sqrt`, `sin`, `cos`, `tan` (degrees), `mean`, `median`, `molar_mass('CaCO3')` (kg/mol in SI, shown in g/mol), `relative_mass('CaCO3')`, and for a question whose `visual` is an `xy_graph`: `read_y('series', x)`, `gradient('series', x1, x2)`, `area('series', x1, x2)`.

`quantities` maps names to `{value, unit}` (`shown: false` only for a value that is not printed, which should be rare) or to `{molar_mass_of: "CaCO3"}`.

Units: SI and common ones with prefixes: `m, g, s, A, K, mol, N, J, W, Pa, C, V, Ω, Hz, F, T, Wb, L, min, h, day, eV, atm, mmHg, °, %` with `G M k h d c m μ n`. Write powers as `m/s^2` or `m/s²`. `°C` is refused because it is an offset scale; use K or temperature differences.

Rounding: give `answer.round_to` as `{"sig_figs": 3}` or `{"decimal_places": 1}` whenever the result is not exact, and say the same rounding in the stem. The validator rounds half up.

`input_tolerance` (typed answers only, 0 to 0.05) is the relative tolerance the app uses when marking a typed number.

## 4. New visual templates

Authors supply parameters only. The app must implement each template before a lesson that uses it can ship.

| Template | Parameters | Checked by the validator |
|---|---|---|
| `geometric_figure` | `points{A: [x, y]}`, `segments[{id, from, to}]`, `angles[{id, vertex, from, to, value_deg, reflex}]`, `lengths[{id, segment, value, label}]`, `not_to_scale` | Labelled angles match the drawn coordinates within 1°; labelled lengths are in proportion within 3%, unless `not_to_scale` (then REVIEW). |
| `coordinate_grid` | `x_axis{min, max}`, `y_axis{min, max}`, `series[{id, points}]`, `markers[]` | Ranges, increasing x, points inside the axes. |
| `xy_graph` | as above plus axis `label` and `unit` | Plus units parse. Used by the graph functions. |
| `labelled_diagram` | `asset`, `hotspots[{id}]` | Asset declared; hotspots exist in the SVG. |
| `process_flow` | `nodes[{id, label}]`, `edges[{id, from, to}]` | Edges join known nodes. |
| `table` | `columns[{id, label}]`, `rows[{id, cells[]}]` | Every row has one cell per column. |
| `text_highlight` | `passage_id`, `spans[{id, paragraph_id, quote}]` | Quotes are in the passage. |
| `equation_lines` | `lines[{id, display}]` | Unique ids. |
| `circuit` | `components[{id, type}]`, `wires[{id, from, to}]` | Known component types; wires join known components. |
| `vector_diagram` | `vectors[{id, magnitude, unit, angle_deg, label}]` | Non-negative magnitudes, units parse. |
| `energy_profile` | `levels[{id, label, energy}]` | Unique ids. |

New cue actions: `label`, `trace`, `underline`, `fill`, `zoom`. New repair representations: `diagram`, `graph`, `unit_analysis`, `particle_view`, `process_flow`, `analogy`, `passage_reread`, `contrast_examples`, `worked_calculation`.

## 5. What the contract still cannot check

- Teaching quality, syllabus alignment and the truth of biology, chemistry facts and English judgements. These are REVIEW items for the checker models and the human.
- Free writing (essays, summaries): outside the lesson file, handled by the live tutor.
- Pronunciation items (phonetics, stress) need audio in the app; use `choose_option` with IPA in `display` until an audio format exists.
- Diagrams drawn as SVG must be original or licensed. The app does not draw SVG yet (it needs a renderer).

## 6. Reference examples (every one passes the validator; see test_validator.py)
Lesson-level resources used by the examples:

```json
{
  "subject": "mathematics",
  "reference_data": {
    "atomic_masses": "waec_rounded_v1"
  },
  "assets": [
    {
      "id": "bio.plant_cell",
      "path": "test/plant_cell.svg",
      "sha256": "4a6f3971fb18679aa8fcab3efcea814a119a5d149230a60da3c4e2b440312638",
      "media_type": "image/svg+xml",
      "alt": {
        "display": "A plant cell.",
        "speak": "A plant cell."
      },
      "source": {
        "kind": "original"
      }
    }
  ],
  "passages": [
    {
      "id": "p_market",
      "title": "Market day",
      "source": {
        "kind": "original"
      },
      "paragraphs": [
        {
          "id": "p1",
          "text": "Chidi left the market early, before the rain started. He walked [[g1]] home.",
          "speak": "Chidi left the market early, before the rain started. He walked, blank, home."
        }
      ]
    }
  ]
}
```

### expression_equivalence

(`evidence`, `hints`, `feedback`, `walkthrough` omitted; they are required as in v1.)

```json
{
  "id": "q_expand",
  "stage": 2,
  "bloom": "apply",
  "format": "expression_equivalence",
  "stem": {
    "display": "Expand 3(x − 2).",
    "speak": "Expand three times the bracket x minus two."
  },
  "variables": [
    "x"
  ],
  "target": {
    "display": "3(x − 2)",
    "expression": "3*(x-2)"
  },
  "options": [
    {
      "id": "a",
      "display": "3x − 6",
      "speak": "three x minus six",
      "correct": true,
      "expression": "3*x-6"
    },
    {
      "id": "b",
      "display": "3x − 2",
      "speak": "three x minus two",
      "correct": false,
      "possible_interpretations": [
        "Possible: a specific slip."
      ],
      "expression": "3*x-2"
    },
    {
      "id": "c",
      "display": "3x + 6",
      "speak": "three x plus six",
      "correct": false,
      "possible_interpretations": [
        "Possible: a specific slip."
      ],
      "expression": "3*x+6"
    }
  ]
}
```

### solve_equation

(`evidence`, `hints`, `feedback`, `walkthrough` omitted; they are required as in v1.)

```json
{
  "id": "q_quad",
  "stage": 2,
  "bloom": "apply",
  "format": "solve_equation",
  "stem": {
    "display": "Solve x² − x − 6 = 0.",
    "speak": "Solve x squared minus x minus six equals zero."
  },
  "variables": [
    "x"
  ],
  "equations": [
    {
      "display": "x² − x − 6 = 0",
      "lhs": "x**2-x-6",
      "rhs": "0"
    }
  ],
  "options": [
    {
      "id": "a",
      "display": "x = 3 or x = −2",
      "speak": "x equals three or x equals negative two",
      "correct": true,
      "solutions": [
        {
          "x": "3"
        },
        {
          "x": "-2"
        }
      ]
    },
    {
      "id": "b",
      "display": "x = −3 or x = 2",
      "speak": "x equals negative three or x equals two",
      "correct": false,
      "possible_interpretations": [
        "Possible: a specific slip."
      ],
      "solutions": [
        {
          "x": "-3"
        },
        {
          "x": "2"
        }
      ]
    },
    {
      "id": "c",
      "display": "x = 3",
      "speak": "x equals three",
      "correct": false,
      "possible_interpretations": [
        "Possible: a specific slip."
      ],
      "solutions": [
        {
          "x": "3"
        }
      ]
    }
  ]
}
```

### step_error_spotting

(`evidence`, `hints`, `feedback`, `walkthrough` omitted; they are required as in v1.)

```json
{
  "id": "q_err_expr",
  "stage": 2,
  "bloom": "apply",
  "format": "step_error_spotting",
  "stem": {
    "display": "Which line has the first error?",
    "speak": "Which line has the first error?"
  },
  "variables": [
    "x"
  ],
  "step_kind": "expression",
  "first_wrong_step": 3,
  "steps": [
    {
      "display": "2(x + 3) − 4",
      "speak": "two times x plus three, minus four",
      "expr": "2*(x+3)-4"
    },
    {
      "display": "= 2x + 6 − 4",
      "speak": "equals two x plus six minus four",
      "expr": "2*x+6-4"
    },
    {
      "display": "= 2x + 10",
      "speak": "equals two x plus ten",
      "expr": "2*x+10"
    },
    {
      "display": "= 2(x + 5)",
      "speak": "equals two times x plus five",
      "expr": "2*(x+5)"
    }
  ]
}
```

### step_error_spotting (equation)

(`evidence`, `hints`, `feedback`, `walkthrough` omitted; they are required as in v1.)

```json
{
  "id": "q_rearrange",
  "stage": 2,
  "bloom": "apply",
  "format": "step_error_spotting",
  "stem": {
    "display": "Which line has the first error?",
    "speak": "Which line has the first error?"
  },
  "variables": [
    "v",
    "u",
    "a",
    "t"
  ],
  "step_kind": "equation",
  "pivot": "t",
  "first_wrong_step": 2,
  "steps": [
    {
      "display": "v = u + at",
      "speak": "v equals u plus a t",
      "lhs": "v",
      "rhs": "u+a*t"
    },
    {
      "display": "v + u = at",
      "speak": "v plus u equals a t",
      "lhs": "v+u",
      "rhs": "a*t"
    },
    {
      "display": "t = (v + u)/a",
      "speak": "t equals v plus u over a",
      "lhs": "t",
      "rhs": "(v+u)/a"
    }
  ]
}
```

### formulate_relation

(`evidence`, `hints`, `feedback`, `walkthrough` omitted; they are required as in v1.)

```json
{
  "id": "q_words",
  "stage": 2,
  "bloom": "apply",
  "format": "formulate_relation",
  "stem": {
    "display": "Which equation describes the story?",
    "speak": "Which equation describes the story?"
  },
  "context": {
    "display": "Ada buys 3 pens at x naira each and pays 450 naira.",
    "speak": "Ada buys three pens at x naira each and pays four hundred and fifty naira."
  },
  "math_spec": {
    "lhs": {
      "a": "3",
      "b": "0"
    },
    "op": "=",
    "rhs": "450"
  },
  "answer": "150",
  "options": [
    {
      "id": "a",
      "display": "3x = 450",
      "speak": "three x equals four hundred and fifty",
      "correct": true,
      "relation": {
        "lhs": {
          "a": "3",
          "b": "0"
        },
        "op": "=",
        "rhs": "450"
      }
    },
    {
      "id": "b",
      "display": "x + 3 = 450",
      "speak": "x plus three equals four hundred and fifty",
      "correct": false,
      "possible_interpretations": [
        "Possible: a specific slip."
      ],
      "relation": {
        "lhs": {
          "a": "1",
          "b": "3"
        },
        "op": "=",
        "rhs": "450"
      }
    },
    {
      "id": "c",
      "display": "x/3 = 450",
      "speak": "x over three equals four hundred and fifty",
      "correct": false,
      "possible_interpretations": [
        "Possible: a specific slip."
      ],
      "relation": {
        "lhs": {
          "a": "1/3",
          "b": "0"
        },
        "op": "=",
        "rhs": "450"
      }
    }
  ]
}
```

### choose_value

(`evidence`, `hints`, `feedback`, `walkthrough` omitted; they are required as in v1.)

```json
{
  "id": "q_pe",
  "stage": 2,
  "bloom": "apply",
  "format": "choose_value",
  "stem": {
    "display": "A 5 kg box is lifted 4 m. Take g = 10 m/s². Find the gain in potential energy.",
    "speak": "A five kilogram box is lifted four metres. Take g as ten metres per second squared. Find the gain in potential energy."
  },
  "calculation": {
    "expression": "m*g*h",
    "quantities": {
      "m": {
        "value": "5",
        "unit": "kg"
      },
      "g": {
        "value": "10",
        "unit": "m/s²"
      },
      "h": {
        "value": "4",
        "unit": "m"
      }
    }
  },
  "answer": {
    "value": "200",
    "unit": "J"
  },
  "options": [
    {
      "id": "a",
      "display": "200 J",
      "speak": "two hundred joules",
      "correct": true,
      "value": "200",
      "unit": "J"
    },
    {
      "id": "b",
      "display": "20 J",
      "speak": "twenty joules",
      "correct": false,
      "possible_interpretations": [
        "Possible: a specific slip."
      ],
      "value": "20",
      "unit": "J",
      "error_expression": "m*h"
    },
    {
      "id": "c",
      "display": "50 J",
      "speak": "fifty joules",
      "correct": false,
      "possible_interpretations": [
        "Possible: a specific slip."
      ],
      "value": "50",
      "unit": "J",
      "error_expression": "m*g"
    },
    {
      "id": "d",
      "display": "2 kJ",
      "speak": "two kilojoules",
      "correct": false,
      "possible_interpretations": [
        "Possible: a specific slip."
      ],
      "value": "2",
      "unit": "kJ",
      "error_expression": "m*g*h*10"
    }
  ]
}
```

### numeric_answer

(`evidence`, `hints`, `feedback`, `walkthrough` omitted; they are required as in v1.)

```json
{
  "id": "q_speed",
  "stage": 2,
  "bloom": "apply",
  "format": "numeric_answer",
  "stem": {
    "display": "A car travels 90 km in 1.5 h. Find its average speed in m/s.",
    "speak": "A car travels ninety kilometres in one and a half hours. Find its average speed in metres per second."
  },
  "calculation": {
    "expression": "d/t",
    "quantities": {
      "d": {
        "value": "90",
        "unit": "km"
      },
      "t": {
        "value": "1.5",
        "unit": "h"
      }
    }
  },
  "answer": {
    "value": "16.7",
    "unit": "m/s",
    "round_to": {
      "sig_figs": 3
    },
    "accept_units": [
      "km/h"
    ]
  },
  "input_tolerance": "0.01"
}
```

### numeric_answer (graph)

(`evidence`, `hints`, `feedback`, `walkthrough` omitted; they are required as in v1.)

```json
{
  "id": "q_graph",
  "stage": 2,
  "bloom": "apply",
  "format": "numeric_answer",
  "stem": {
    "display": "The graph shows a car's velocity. Find the distance travelled in the first 4 s.",
    "speak": "The graph shows a car's velocity. Find the distance travelled in the first four seconds."
  },
  "visual": {
    "template": "xy_graph",
    "params": {
      "x_axis": {
        "label": "time",
        "unit": "s",
        "min": 0,
        "max": 6
      },
      "y_axis": {
        "label": "velocity",
        "unit": "m/s",
        "min": 0,
        "max": 12
      },
      "series": [
        {
          "id": "car",
          "points": [
            [
              0,
              0
            ],
            [
              4,
              8
            ],
            [
              6,
              8
            ]
          ]
        }
      ]
    }
  },
  "calculation": {
    "expression": "area('car', 0, 4)",
    "quantities": {}
  },
  "answer": {
    "value": "16",
    "unit": "m"
  }
}
```

### numeric_answer (moles)

(`evidence`, `hints`, `feedback`, `walkthrough` omitted; they are required as in v1.)

```json
{
  "id": "q_moles",
  "stage": 2,
  "bloom": "apply",
  "format": "numeric_answer",
  "stem": {
    "display": "How many moles are in 25 g of CaCO₃? [Ca = 40, C = 12, O = 16]",
    "speak": "How many moles are in twenty five grams of calcium carbonate? Calcium is forty, carbon twelve, oxygen sixteen."
  },
  "calculation": {
    "expression": "m/molar_mass('CaCO3')",
    "quantities": {
      "m": {
        "value": "25",
        "unit": "g"
      }
    }
  },
  "answer": {
    "value": "0.25",
    "unit": "mol"
  }
}
```

### balance_equation

(`evidence`, `hints`, `feedback`, `walkthrough` omitted; they are required as in v1.)

```json
{
  "id": "q_balance",
  "stage": 2,
  "bloom": "apply",
  "format": "balance_equation",
  "stem": {
    "display": "Balance: H₂ + O₂ → H₂O",
    "speak": "Balance hydrogen plus oxygen gives water."
  },
  "equation": {
    "reactants": [
      "H2",
      "O2"
    ],
    "products": [
      "H2O"
    ]
  },
  "options": [
    {
      "id": "a",
      "display": "2H₂ + O₂ → 2H₂O",
      "speak": "two H two plus O two gives two H two O",
      "correct": true,
      "coefficients": [
        2,
        1,
        2
      ]
    },
    {
      "id": "b",
      "display": "H₂ + O₂ → H₂O",
      "speak": "H two plus O two gives H two O",
      "correct": false,
      "possible_interpretations": [
        "Possible: a specific slip."
      ],
      "coefficients": [
        1,
        1,
        1
      ]
    },
    {
      "id": "c",
      "display": "H₂ + 2O₂ → 2H₂O",
      "speak": "H two plus two O two gives two H two O",
      "correct": false,
      "possible_interpretations": [
        "Possible: a specific slip."
      ],
      "coefficients": [
        1,
        2,
        2
      ]
    }
  ]
}
```

### order_steps

(`evidence`, `hints`, `feedback`, `walkthrough` omitted; they are required as in v1.)

```json
{
  "id": "q_order",
  "stage": 2,
  "bloom": "apply",
  "format": "order_steps",
  "stem": {
    "display": "Put the stages of mitosis in order.",
    "speak": "Put the stages of mitosis in order."
  },
  "items": [
    {
      "id": "pro",
      "display": "Prophase",
      "speak": "Prophase"
    },
    {
      "id": "meta",
      "display": "Metaphase",
      "speak": "Metaphase"
    },
    {
      "id": "ana",
      "display": "Anaphase",
      "speak": "Anaphase"
    },
    {
      "id": "telo",
      "display": "Telophase",
      "speak": "Telophase"
    }
  ],
  "correct_order": [
    "pro",
    "meta",
    "ana",
    "telo"
  ]
}
```

### label_diagram

(`evidence`, `hints`, `feedback`, `walkthrough` omitted; they are required as in v1.)

```json
{
  "id": "q_label",
  "stage": 2,
  "bloom": "apply",
  "format": "label_diagram",
  "stem": {
    "display": "Label the plant cell.",
    "speak": "Label the plant cell."
  },
  "visual": {
    "template": "labelled_diagram",
    "params": {
      "asset": "bio.plant_cell",
      "hotspots": [
        {
          "id": "nucleus"
        },
        {
          "id": "cell_wall"
        },
        {
          "id": "vacuole"
        }
      ]
    }
  },
  "labels": [
    {
      "id": "l1",
      "display": "Nucleus",
      "speak": "Nucleus",
      "hotspot": "nucleus"
    },
    {
      "id": "l2",
      "display": "Cell wall",
      "speak": "Cell wall",
      "hotspot": "cell_wall"
    },
    {
      "id": "l3",
      "display": "Vacuole",
      "speak": "Vacuole",
      "hotspot": "vacuole"
    }
  ],
  "distractor_labels": [
    {
      "id": "l4",
      "display": "Centriole",
      "speak": "Centriole"
    }
  ]
}
```

### passage_comprehension

(`evidence`, `hints`, `feedback`, `walkthrough` omitted; they are required as in v1.)

```json
{
  "id": "q_read",
  "stage": 2,
  "bloom": "apply",
  "format": "passage_comprehension",
  "stem": {
    "display": "Why did Chidi leave early?",
    "speak": "Why did Chidi leave early?"
  },
  "passage_id": "p_market",
  "support_spans": [
    {
      "paragraph_id": "p1",
      "quote": "before the rain started"
    }
  ],
  "options": [
    {
      "id": "a",
      "display": "To get home before the rain",
      "speak": "To get home before the rain",
      "correct": true
    },
    {
      "id": "b",
      "display": "Because the market was closed",
      "speak": "Because the market was closed",
      "correct": false,
      "possible_interpretations": [
        "Possible: a specific slip."
      ]
    },
    {
      "id": "c",
      "display": "To meet his teacher",
      "speak": "To meet his teacher",
      "correct": false,
      "possible_interpretations": [
        "Possible: a specific slip."
      ]
    }
  ]
}
```

### cloze

(`evidence`, `hints`, `feedback`, `walkthrough` omitted; they are required as in v1.)

```json
{
  "id": "q_cloze",
  "stage": 2,
  "bloom": "apply",
  "format": "cloze",
  "stem": {
    "display": "Choose the word for gap one.",
    "speak": "Choose the word for gap one."
  },
  "passage_id": "p_market",
  "gap_id": "g1",
  "options": [
    {
      "id": "a",
      "display": "quickly",
      "speak": "quickly",
      "correct": true
    },
    {
      "id": "b",
      "display": "quick",
      "speak": "quick",
      "correct": false,
      "possible_interpretations": [
        "Possible: a specific slip."
      ]
    },
    {
      "id": "c",
      "display": "quicker",
      "speak": "quicker",
      "correct": false,
      "possible_interpretations": [
        "Possible: a specific slip."
      ]
    }
  ]
}
```

### error_correction

(`evidence`, `hints`, `feedback`, `walkthrough` omitted; they are required as in v1.)

```json
{
  "id": "q_concord",
  "stage": 2,
  "bloom": "apply",
  "format": "error_correction",
  "stem": {
    "display": "Find and correct the error: Each of the boys have a book.",
    "speak": "Find and correct the error. Each of the boys have a book."
  },
  "sentence": "Each of the boys have a book.",
  "error_text": "have",
  "correction": "has",
  "corrected_sentence": "Each of the boys has a book.",
  "options": [
    {
      "id": "a",
      "display": "has",
      "speak": "has",
      "correct": true
    },
    {
      "id": "b",
      "display": "having",
      "speak": "having",
      "correct": false,
      "possible_interpretations": [
        "Possible: a specific slip."
      ]
    },
    {
      "id": "c",
      "display": "had have",
      "speak": "had have",
      "correct": false,
      "possible_interpretations": [
        "Possible: a specific slip."
      ]
    }
  ]
}
```

### choose_option

(`evidence`, `hints`, `feedback`, `walkthrough` omitted; they are required as in v1.)

```json
{
  "id": "q_vector",
  "stage": 2,
  "bloom": "apply",
  "format": "choose_option",
  "stem": {
    "display": "Which of these is a vector quantity?",
    "speak": "Which of these is a vector quantity?"
  },
  "rationale": {
    "display": "Velocity has size and direction.",
    "speak": "Velocity has size and direction."
  },
  "options": [
    {
      "id": "a",
      "display": "Velocity",
      "speak": "Velocity",
      "correct": true
    },
    {
      "id": "b",
      "display": "Speed",
      "speak": "Speed",
      "correct": false,
      "possible_interpretations": [
        "Possible: a specific slip."
      ]
    },
    {
      "id": "c",
      "display": "Mass",
      "speak": "Mass",
      "correct": false,
      "possible_interpretations": [
        "Possible: a specific slip."
      ]
    }
  ]
}
```

