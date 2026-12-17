# KC record: kc.measurement_units_dimensions

Subject: physics

## Inventory row (parsed from the CDG)

```json
{
 "name": "SI units & dimensions",
 "domain": "Measurement & Units",
 "prereq": [],
 "cross": [
  "kc.standard_form",
  "kc.indices_laws",
  "kc.units_conversion"
 ],
 "misc": "-",
 "needs": "units",
 "priority": "medium",
 "score": 45.3
}
```

## Exam-frequency priority

```json
{
 "priority": "medium",
 "score": 45.3,
 "rank": 21,
 "jamb_rank": 24,
 "waec_rank": 16,
 "exam_share_pct": 1.89,
 "data_status": "counted",
 "evidence": "JAMB: 3 primary + 0 secondary of 183 items; WAEC: 1 primary + 0 secondary of 86 sub-part items",
 "rule_applied": null
}
```

## Lines in the CDG text that mention this KC (/home/user/pack/8212682b.txt)

```
 Physics (solid=ACCEPTED, dashed=PROPOSED)                                                     Math Prereq (23) Chemistry Prereq (3) NEW = added in v0.4 | Amber dashed edge = new claim
  electric_charges_basic          NEW   measurement_units_dimensions          scalar_vector_quantities        displacement_velocity             motion_graph_interpretation              linear_momentum             gravitation                          forced_vib
  Electric charges: chargi…             SI units & dimensions                 Scalars & vector resolut…       Displacement, velocity &…         Motion graph interpretat…                Linear momentum & conser…   Gravitation & orbital mo…            Forced vib

KC ID & Name                              Domain                TaskModel                         Methods (OR) & Prereqs (AND)                                                    Status
kc.measurement_units_dimensions           Measurement & Units   tm.convert_and_check_units        method.si_prefix_conversion (standard_form, indices_laws, units_conversion)      ACCEPTE
SI units & dimensions                                                                             method.dimensional_homogeneity (indices_laws)
                                                                                                                                                                                   D
Prerequisite                                                     Dependent                                              Purpose                    Scope                        Origin     Status
kc.measurement_units_dimensions                                  kc.scalar_vector_quantities                            EXECUTE                    SPECIFIC_METHOD              DERIVED    ACCEPTED
kc.algebraic_expressions                                         kc.scalar_vector_quantities                            EXECUTE                    SPECIFIC_METHOD              DERIVED    ACCEPTED
kc.trig_ratios_acute                                             kc.scalar_vector_quantities                            EXECUTE                    SPECIFIC_METHOD              DERIVED    ACCEPTED
kc.newtons_laws                             kc.gravitation                              EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.standard_form                            kc.measurement_units_dimensions             EXECUTE      SPECIFIC_METHOD        DERIVED    ACCEPTED
kc.indices_laws                             kc.measurement_units_dimensions             EXECUTE      SPECIFIC_METHOD        DERIVED    ACCEPTED
kc.approximation_errors                     kc.measurement_errors_precision             EXECUTE      ALL_RELEVANT_METHODS   DERIVED    ACCEPTED
kc.standard_form                            kc.measurement_units_dimensions             EXECUTE      SPECIFIC_METHOD        DERIVED    ACCEPTED
kc.indices_laws                             kc.measurement_units_dimensions             EXECUTE      SPECIFIC_METHOD        DERIVED    ACCEPTED
kc.approximation_errors                     kc.measurement_errors_precision             EXECUTE      ALL_RELEVANT_METHODS   DERIVED    ACCEPTED
kc.measurement_units_dimensions             kc.displacement_velocity                    UNDERSTAND   ALL_RELEVANT_METHODS   ASSERTED   ACCEPTED
kc.approximation_errors                     kc.measurement_errors_precision             EXECUTE      ALL_RELEVANT_METHODS   DERIVED    ACCEPTED
kc.measurement_units_dimensions             kc.displacement_velocity                    UNDERSTAND   ALL_RELEVANT_METHODS   ASSERTED   ACCEPTED
kc.scalar_vector_quantities                 kc.displacement_velocity                    UNDERSTAND   ALL_RELEVANT_METHODS   ASSERTED   ACCEPTED
kc.gradient                                 kc.motion_graph_interpretation              EXECUTE      SPECIFIC_METHOD        DERIVED    ACCEPTED
kc.quadratic_roots                          kc.motion_equations_constant_acceleration   EXECUTE      SPECIFIC_METHOD        DERIVED    ACCEPTED
kc.measurement_units_dimensions             kc.mass_and_weight                          UNDERSTAND   ALL_RELEVANT_METHODS   ASSERTED   ACCEPTED
kc.motion_equations_constant_acceleration   kc.projectile_motion                        EXECUTE      SPECIFIC_METHOD        DERIVED    ACCEPTED
kc.scalar_vector_quantities                 kc.projectile_motion                        EXECUTE      SPECIFIC_METHOD        DERIVED    ACCEPTED
kc.linear_momentum                 kc.wave_particle_duality               EXECUTE   SPECIFIC_TASK_MODEL    DERIVED   ACCEPTED
kc.units_conversion                kc.measurement_units_dimensions        EXECUTE   SPECIFIC_METHOD        DERIVED   ACCEPTED
kc.pythagoras_theorem              kc.scalar_vector_quantities            EXECUTE   SPECIFIC_METHOD        DERIVED   ACCEPTED
kc.scalar_vector_quantities        kc.relative_velocity                   EXECUTE   SPECIFIC_TASK_MODEL    DERIVED   ACCEPTED

 PROPOSED     New external Math nodes             units_conversion and pythagoras_theorem from the Math CDG v0.5 (ACCEPTED there), used by measurement_units_dimensions and
                                                  scalar_vector_quantities.

Section                         Syllabus topic                                                      Exam          KC(s)                                                                                Status
Measurement & vectors           Measurements, units, dimensions                                     J,W           measurement_units_dimensions                                                          Partial
                                                                                                                                                                                                       Time as an interval and its
                                                                                                                                                                                                       measurement (WAEC) is
Book          Chapter                                        Sections seen                                            KC(s)                           Status
Book 1        1 Units and Measurements                       Units; length, volume, mass, time                        measurement_units_dimensions      Covered
                                                                                                                      measurement_errors_precision
Book     Chapter                                Sections seen                                                               KC(s)                                    Status
```