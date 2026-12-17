# KC record: kc.atomic_models_history

Subject: chemistry

## Inventory row (parsed from the CDG)

```json
{
 "name": "Atomic models: Dalton, Thomson, Rutherford, Bohr, Millikan & Moseley",
 "domain": "Atomic Structure & Periodicity",
 "prereq": [
  "kc.matter_elements_compounds_mixtures"
 ],
 "cross": [],
 "misc": "-",
 "needs": "concept_mcq",
 "priority": "medium",
 "score": 4.4
}
```

## Exam-frequency priority

```json
{
 "priority": "medium",
 "score": 4.4,
 "rank": 68,
 "jamb_rank": 53,
 "waec_rank": null,
 "exam_share_pct": 0.29,
 "data_status": "counted",
 "evidence": "JAMB: 1 primary + 0 secondary of 179 items; WAEC: 0 primary + 0 secondary of 180 sub-part items",
 "rule_applied": "D1: raised low to medium because 19 high-priority KCs depend on it"
}
```

## Chemistry CDG v0.1 node (PROPOSED, built from third-party syllabus copies; alignment provisional)

```json
{
 "kc_id": "kc.atomic_models_history",
 "name": "Atomic models: Dalton, Thomson, Rutherford, Bohr, Millikan & Moseley",
 "domain": "Atomic Structure & Periodicity",
 "subject": "chemistry",
 "exams": [
  "J",
  "W"
 ],
 "syllabus_refs": [
  "JAMB 4",
  "WAEC A2"
 ],
 "task_model": "tm.attribute_atomic_discoveries",
 "methods": [
  {
   "method_id": "method.experiment_to_model_mapping",
   "prereqs": [
    "kc.matter_elements_compounds_mixtures"
   ],
   "entry": false
  }
 ],
 "status": "PROPOSED",
 "priority": {
  "priority": "medium",
  "score": 4.4,
  "rank": 68,
  "jamb_rank": 53,
  "waec_rank": null,
  "exam_share_pct": 0.29,
  "data_status": "counted",
  "evidence": "JAMB: 1 primary + 0 secondary of 179 items; WAEC: 0 primary + 0 secondary of 180 sub-part items",
  "rule_applied": "D1: raised low to medium because 19 high-priority KCs depend on it"
 }
}
```
## Claims touching this KC

```json
[
{
"prerequisite": "kc.matter_elements_compounds_mixtures",
"dependent": "kc.atomic_models_history",
"purpose": "UNDERSTAND",
"scope": "ALL_RELEVANT_METHODS",
"methods": [
"method.experiment_to_model_mapping"
],
"origin": "ASSERTED",
"status": "PROPOSED"
},
{
"prerequisite": "kc.atomic_models_history",
"dependent": "kc.atomic_number_isotopes",
"purpose": "UNDERSTAND",
"scope": "ALL_RELEVANT_METHODS",
"methods": [
"method.nuclide_notation_reading",
"method.isotope_comparison"
],
"origin": "ASSERTED",
"status": "PROPOSED"
}
]
```
## Misconceptions

```json
[]
```