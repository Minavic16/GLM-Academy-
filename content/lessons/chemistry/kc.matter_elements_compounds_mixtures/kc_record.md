# KC record: kc.matter_elements_compounds_mixtures

Subject: chemistry

## Inventory row (parsed from the CDG)

```json
{
 "name": "Elements, compounds, mixtures; physical vs chemical change",
 "domain": "Foundations & Matter",
 "prereq": [],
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
 "rank": 67,
 "jamb_rank": 52,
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
 "kc_id": "kc.matter_elements_compounds_mixtures",
 "name": "Elements, compounds, mixtures; physical vs chemical change",
 "domain": "Foundations & Matter",
 "subject": "chemistry",
 "exams": [
  "J",
  "W"
 ],
 "syllabus_refs": [
  "JAMB 1",
  "WAEC A2"
 ],
 "task_model": "tm.classify_matter_changes",
 "methods": [
  {
   "method_id": "method.element_compound_mixture_criteria",
   "prereqs": [],
   "entry": true
  },
  {
   "method_id": "method.physical_chemical_change_tests",
   "prereqs": [],
   "entry": true
  }
 ],
 "status": "PROPOSED",
 "priority": {
  "priority": "medium",
  "score": 4.4,
  "rank": 67,
  "jamb_rank": 52,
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
"dependent": "kc.kinetic_theory_matter",
"purpose": "UNDERSTAND",
"scope": "ALL_RELEVANT_METHODS",
"methods": [
"method.particle_model_states",
"method.brownian_motion_evidence"
],
"origin": "ASSERTED",
"status": "PROPOSED"
},
{
"prerequisite": "kc.matter_elements_compounds_mixtures",
"dependent": "kc.separation_purification",
"purpose": "UNDERSTAND",
"scope": "ALL_RELEVANT_METHODS",
"methods": [
"method.property_difference_to_technique",
"method.chromatogram_rf_reading"
],
"origin": "ASSERTED",
"status": "PROPOSED"
},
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
"prerequisite": "kc.matter_elements_compounds_mixtures",
"dependent": "kc.air_composition",
"purpose": "UNDERSTAND",
"scope": "ALL_RELEVANT_METHODS",
"methods": [
"method.air_as_mixture_evidence",
"method.oxygen_percentage_by_volume"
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