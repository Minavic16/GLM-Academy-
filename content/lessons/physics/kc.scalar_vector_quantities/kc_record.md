# KC record: kc.scalar_vector_quantities

Subject: physics

## Inventory row (parsed from the CDG)

```json
{
 "name": "Scalars & vector resolution",
 "domain": "Mechanics & Fluids",
 "prereq": [
  "kc.measurement_units_dimensions"
 ],
 "cross": [
  "kc.algebraic_expressions",
  "kc.trig_ratios_acute",
  "kc.pythagoras_theorem"
 ],
 "misc": "-",
 "needs": "units+vector_diagram",
 "priority": "high",
 "score": 57.3
}
```

## Exam-frequency priority

```json
{
 "priority": "high",
 "score": 57.3,
 "rank": 15,
 "jamb_rank": 8,
 "waec_rank": 29,
 "exam_share_pct": 2.39,
 "data_status": "counted",
 "evidence": "JAMB: 6 primary + 0 secondary of 183 items; WAEC: 1 primary + 0 secondary of 86 sub-part items",
 "rule_applied": null
}
```

## Lines in the CDG text that mention this KC (/home/user/pack/8212682b.txt)

```
 Physics (solid=ACCEPTED, dashed=PROPOSED)                                                     Math Prereq (23) Chemistry Prereq (3) NEW = added in v0.4 | Amber dashed edge = new claim
  electric_charges_basic          NEW   measurement_units_dimensions          scalar_vector_quantities        displacement_velocity             motion_graph_interpretation              linear_momentum             gravitation                          forced_vib
  Electric charges: chargi…             SI units & dimensions                 Scalars & vector resolut…       Displacement, velocity &…         Motion graph interpretat…                Linear momentum & conser…   Gravitation & orbital mo…            Forced vib

                                                                                                                                                                                   D
kc.scalar_vector_quantities               Mechanics & Fluids    tm.resolve_vectors                method.component_trig_resolution (measurement_units_dimensions,                  ACCEPTE
Scalars & vector resolution                                                                       algebraic_expressions, trig_ratios_acute, pythagoras_theorem)                    D
                                                                                                  method.parallelogram_scale_drawing (entry)
Prerequisite                                                     Dependent                                              Purpose                    Scope                        Origin     Status
kc.measurement_units_dimensions                                  kc.scalar_vector_quantities                            EXECUTE                    SPECIFIC_METHOD              DERIVED    ACCEPTED
kc.algebraic_expressions                                         kc.scalar_vector_quantities                            EXECUTE                    SPECIFIC_METHOD              DERIVED    ACCEPTED
kc.trig_ratios_acute                                             kc.scalar_vector_quantities                            EXECUTE                    SPECIFIC_METHOD              DERIVED    ACCEPTED
kc.measurement_units_dimensions                                  kc.scalar_vector_quantities                            EXECUTE                    SPECIFIC_METHOD              DERIVED    ACCEPTED
kc.algebraic_expressions                                         kc.scalar_vector_quantities                            EXECUTE                    SPECIFIC_METHOD              DERIVED    ACCEPTED
kc.trig_ratios_acute                                             kc.scalar_vector_quantities                            EXECUTE                    SPECIFIC_METHOD              DERIVED    ACCEPTED
kc.displacement_velocity                                         kc.motion_equations_constant_acceleration              EXECUTE                    SPECIFIC_TASK_MODEL          DERIVED    ACCEPTED
kc.algebraic_expressions                                         kc.scalar_vector_quantities                            EXECUTE                    SPECIFIC_METHOD              DERIVED    ACCEPTED
kc.trig_ratios_acute                                             kc.scalar_vector_quantities                            EXECUTE                    SPECIFIC_METHOD              DERIVED    ACCEPTED
kc.displacement_velocity                                         kc.motion_equations_constant_acceleration              EXECUTE                    SPECIFIC_TASK_MODEL          DERIVED    ACCEPTED
kc.displacement_velocity                                         kc.motion_graph_interpretation                         EXECUTE                    SPECIFIC_TASK_MODEL          DERIVED    ACCEPTED
kc.measurement_units_dimensions             kc.displacement_velocity                    UNDERSTAND   ALL_RELEVANT_METHODS   ASSERTED   ACCEPTED
kc.scalar_vector_quantities                 kc.displacement_velocity                    UNDERSTAND   ALL_RELEVANT_METHODS   ASSERTED   ACCEPTED
kc.gradient                                 kc.motion_graph_interpretation              EXECUTE      SPECIFIC_METHOD        DERIVED    ACCEPTED
kc.mensuration                              kc.motion_graph_interpretation              EXECUTE      SPECIFIC_METHOD        DERIVED    ACCEPTED
kc.motion_equations_constant_acceleration   kc.projectile_motion                        EXECUTE      SPECIFIC_METHOD        DERIVED    ACCEPTED
kc.scalar_vector_quantities                 kc.projectile_motion                        EXECUTE      SPECIFIC_METHOD        DERIVED    ACCEPTED
kc.trig_ratios_acute                        kc.projectile_motion                        EXECUTE      SPECIFIC_METHOD        DERIVED    ACCEPTED
kc.quadratic_roots                          kc.projectile_motion                        EXECUTE      SPECIFIC_METHOD        DERIVED    ACCEPTED
kc.newtons_laws                             kc.equilibrium_moments                      UNDERSTAND   ALL_RELEVANT_METHODS   ASSERTED   ACCEPTED
kc.scalar_vector_quantities                 kc.equilibrium_moments                      EXECUTE      SPECIFIC_METHOD        DERIVED    ACCEPTED
kc.trig_ratios_acute                        kc.equilibrium_moments                      EXECUTE      SPECIFIC_METHOD        DERIVED    ACCEPTED
kc.sine_rule                                kc.equilibrium_moments                      EXECUTE      SPECIFIC_METHOD        DERIVED    ACCEPTED
kc.newtons_laws                             kc.solid_friction                           UNDERSTAND   ALL_RELEVANT_METHODS   ASSERTED   ACCEPTED
kc.scalar_vector_quantities                 kc.solid_friction                           EXECUTE      SPECIFIC_METHOD        DERIVED    ACCEPTED
kc.solid_friction                           kc.simple_machines                          UNDERSTAND   SPECIFIC_METHOD        ASSERTED   ACCEPTED
Prerequisite                     Dependent                         Purpose      Scope                  Origin     Status
kc.standard_form                   kc.electrostatics_fields           EXECUTE      ALL_RELEVANT_METHODS   DERIVED    ACCEPTED
kc.scalar_vector_quantities        kc.electrostatics_fields           EXECUTE      SPECIFIC_METHOD        DERIVED    ACCEPTED
kc.electrostatics_fields           kc.capacitors_capacitance          UNDERSTAND   ALL_RELEVANT_METHODS   ASSERTED   ACCEPTED
kc.electrostatics_fields           kc.electric_cells_emf              UNDERSTAND   ALL_RELEVANT_METHODS   ASSERTED   ACCEPTED
kc.units_conversion                kc.measurement_units_dimensions        EXECUTE   SPECIFIC_METHOD        DERIVED   ACCEPTED
kc.pythagoras_theorem              kc.scalar_vector_quantities            EXECUTE   SPECIFIC_METHOD        DERIVED   ACCEPTED
kc.scalar_vector_quantities        kc.relative_velocity                   EXECUTE   SPECIFIC_TASK_MODEL    DERIVED   ACCEPTED
kc.displacement_velocity           kc.relative_velocity                   EXECUTE   SPECIFIC_TASK_MODEL    DERIVED   ACCEPTED
kc.pythagoras_theorem              kc.scalar_vector_quantities            EXECUTE   SPECIFIC_METHOD        DERIVED   ACCEPTED
kc.scalar_vector_quantities        kc.relative_velocity                   EXECUTE   SPECIFIC_TASK_MODEL    DERIVED   ACCEPTED
kc.displacement_velocity           kc.relative_velocity                   EXECUTE   SPECIFIC_TASK_MODEL    DERIVED   ACCEPTED
kc.simple_harmonic_motion          kc.forced_vibration_resonance          EXECUTE   SPECIFIC_TASK_MODEL    DERIVED   ACCEPTED
kc.semiconductor_electronics                    kc.transistor_amplification                                       EXECUTE                     SPECIFIC_TASK_MODEL   DERIVED   ACCEPTED
kc.scalar_vector_quantities                     kc.forces_types_free_body                                         EXECUTE                     SPECIFIC_TASK_MODEL   DERIVED   ACCEPTED · new
kc.mass_and_weight                              kc.forces_types_free_body                                         EXECUTE                     SPECIFIC_TASK_MODEL   DERIVED   ACCEPTED · new
kc.electrostatics_fields                        kc.electric_field_potential                                       EXECUTE                     SPECIFIC_TASK_MODEL   DERIVED   ACCEPTED · new
Measurement & vectors           Errors, accuracy, instruments (vernier, micrometer)                 J,W           measurement_errors_precision                                                          Covered
Measurement & vectors           Scalars & vectors: resultant, resolution                            J,W           scalar_vector_quantities                                                              Covered
Measurement & vectors           Relative velocity & relative motion                                 J,W           relative_velocity                                                                     Gap closed in v0.3
Measurement & vectors           Position, distance, displacement                                    J,W           displacement_velocity                                                                 Partial

Book 2   1 Scalars and Vectors                  Scalars, vectors, addition, resolution, components                          scalar_vector_quantities                  Covered
Book 2   2 Motion                               Velocity-time graph, uniformly accelerated motion, free fall                motion_equations_constant_acceleration    Covered
                                                                                                                            motion_graph_interpretation
```