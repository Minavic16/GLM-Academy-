# KC record: kc.algebraic_expressions

Subject: mathematics

## Inventory row (parsed from the CDG)

```json
{
 "name": "Algebraic expressions & subst.",
 "domain": "Algebra",
 "prereq": [
  "kc.integer_arithmetic"
 ],
 "cross": [],
 "misc": "misc.binomial_expansion_freshman: Expanding (a+b)^2 as a^2 + b^2 instead of a^2 + 2ab + b^2.",
 "needs": "expr",
 "priority": "medium",
 "score": 3.4
}
```

## Exam-frequency priority

```json
{
 "priority": "medium",
 "score": 3.4,
 "rank": 74,
 "jamb_rank": 69,
 "waec_rank": null,
 "exam_share_pct": 0.22,
 "data_status": "counted",
 "evidence": "JAMB: 0 primary + 1 secondary of 176 items; WAEC: 0 primary + 0 secondary of 32 sub-part items",
 "rule_applied": "D1: raised low to medium because 12 high-priority KCs depend on it"
}
```

## Lines in the CDG text that mention this KC (/home/user/pack/a7057cfc.txt)

```

                                                                     algebraic_expressions            negative_fractional_indices      rates_applications                    inverse_joint_partial_variation                                    circle_angle_theorem
                                                                     Algebraic expressions & …        Negative & fractional in…        Rates: speed, density, w…             Inverse, joint & partial…                                          Basic circle angle t

KC ID & Name                           Domain     TaskModel                           Methods (OR) & Prereqs (AND)                                                  Status
kc.algebraic_expressions               Algebra    tm.handle_algebraic_expressions     method.like_term_collection_subst (integer_arithmetic)                         ACCEPTE
Algebraic expressions & subst.                                                                                                                                       D
kc.change_of_subject                   Algebra    tm.make_subject                     method.inverse_operation_isolation (algebraic_expressions,                     ACCEPTE
misc.quadratic_cancellation_loss                                         kc.quadratic_by_factorisation                    Dividing both sides by x and losing the x=0 root.
misc.binomial_expansion_freshman                                         kc.algebraic_expressions,                        Expanding (a+b)^2 as a^2 + b^2 instead of a^2 + 2ab + b^2.
                                                                         kc.completing_the_square

kc.integer_arithmetic                                                      kc.indices_laws                                       EXECUTE                     SPECIFIC_TASK_MODEL                  DERIVED               ACCEPTED
kc.algebraic_expressions                                                   kc.surds                                              EXECUTE                     SPECIFIC_TASK_MODEL                  DERIVED               ACCEPTED
Prerequisite                           Dependent                              Purpose      Scope                  Origin     Status
kc.indices_laws                        kc.surds                               UNDERSTAND   ALL_RELEVANT_METHODS   ASSERTED   ACCEPTED
kc.percentage_concept                  kc.simple_interest                     EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.algebraic_expressions               kc.factorisation_patterns              EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.integer_arithmetic                  kc.factorisation_patterns              EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.integer_arithmetic                  kc.binary_operations                   EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.integer_arithmetic                  kc.binary_operations                   EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.algebraic_expressions               kc.binary_operations                   EXECUTE      SPECIFIC_METHOD        DERIVED    ACCEPTED
kc.triangle_angle_properties           kc.loci_and_construction               EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.parallel_line_angles                kc.loci_and_construction               UNDERSTAND   ALL_RELEVANT_METHODS   ASSERTED   ACCEPTED
kc.ratio_proportion_rate               kc.data_representation                 EXECUTE      SPECIFIC_METHOD        DERIVED    ACCEPTED
kc.algebraic_expressions               kc.factorisation_quadratic_trinomial   EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.algebraic_expressions               kc.function_concept                    EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.algebraic_expressions               kc.quadratic_formula                   UNDERSTAND   ALL_RELEVANT_METHODS   ASSERTED   ACCEPTED
kc.algebraic_expressions               kc.factorisation_quadratic_trinomial   EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.algebraic_expressions               kc.function_concept                    EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.algebraic_expressions               kc.quadratic_formula                   UNDERSTAND   ALL_RELEVANT_METHODS   ASSERTED   ACCEPTED
kc.algebraic_expressions               kc.linear_equations_one_var            EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.algebraic_expressions               kc.function_concept                    EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.algebraic_expressions               kc.quadratic_formula                   UNDERSTAND   ALL_RELEVANT_METHODS   ASSERTED   ACCEPTED
kc.algebraic_expressions               kc.linear_equations_one_var            EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.algebraic_expressions               kc.simultaneous_linear_equations       EXECUTE      ALL_RELEVANT_METHODS   DERIVED    ACCEPTED
kc.algebraic_expressions               kc.quadratic_formula                   UNDERSTAND   ALL_RELEVANT_METHODS   ASSERTED   ACCEPTED
kc.algebraic_expressions               kc.linear_equations_one_var            EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.algebraic_expressions               kc.simultaneous_linear_equations       EXECUTE      ALL_RELEVANT_METHODS   DERIVED    ACCEPTED
kc.completing_the_square               kc.quadratic_formula                   UNDERSTAND   ALL_RELEVANT_METHODS   ASSERTED   ACCEPTED
kc.algebraic_expressions               kc.linear_equations_one_var            EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.algebraic_expressions               kc.simultaneous_linear_equations       EXECUTE      ALL_RELEVANT_METHODS   DERIVED    ACCEPTED
kc.completing_the_square               kc.quadratic_formula                   UNDERSTAND   ALL_RELEVANT_METHODS   ASSERTED   ACCEPTED
kc.factorisation_quadratic_trinomial   kc.quadratic_by_factorisation          EXECUTE      ALL_RELEVANT_METHODS   ASSERTED   ACCEPTED
kc.quadratic_formula                   kc.quadratic_roots                     EXECUTE      SPECIFIC_METHOD        DERIVED    ACCEPTED
kc.integer_arithmetic                  kc.algebraic_expressions               EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.integer_arithmetic                  kc.factorisation_quadratic_trinomial   EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.integer_arithmetic                  kc.linear_equations_one_var            EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.parallel_line_angles          kc.triangle_angle_properties      EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.algebraic_expressions         kc.gradient                       EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.algebraic_expressions         kc.trig_ratios_acute              EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.fraction_decimal_operations   kc.mean_ungrouped_data            EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.algebraic_expressions         kc.gradient                       EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.algebraic_expressions         kc.trig_ratios_acute              EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.fraction_decimal_operations   kc.mean_ungrouped_data            EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.algebraic_expressions         kc.differentiation_algebraic      EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.fraction_decimal_operations   kc.mean_ungrouped_data            EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.algebraic_expressions         kc.differentiation_algebraic      EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.function_concept              kc.differentiation_algebraic      UNDERSTAND   ALL_RELEVANT_METHODS   ASSERTED   ACCEPTED
kc.differentiation_algebraic     kc.rate_of_change                 EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.integer_arithmetic            kc.counting_principle             EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.algebraic_expressions         kc.distance_formula               EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.gradient                      kc.distance_formula               EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.linear_equations_one_var      kc.change_of_subject              EXECUTE      ALL_RELEVANT_METHODS   DERIVED    ACCEPTED
kc.linear_equations_one_var      kc.change_of_subject              EXECUTE      ALL_RELEVANT_METHODS   DERIVED    ACCEPTED
kc.algebraic_expressions         kc.change_of_subject              EXECUTE      ALL_RELEVANT_METHODS   DERIVED    ACCEPTED
kc.linear_equations_one_var      kc.linear_inequalities_analytic   EXECUTE      ALL_RELEVANT_METHODS   DERIVED    ACCEPTED
kc.algebraic_expressions         kc.completing_the_square          EXECUTE      ALL_RELEVANT_METHODS   DERIVED    ACCEPTED
kc.linear_equations_one_var      kc.linear_inequalities_analytic   EXECUTE      ALL_RELEVANT_METHODS   DERIVED    ACCEPTED
kc.algebraic_expressions         kc.completing_the_square          EXECUTE      ALL_RELEVANT_METHODS   DERIVED    ACCEPTED
kc.factorisation_patterns        kc.completing_the_square          UNDERSTAND   ALL_RELEVANT_METHODS   ASSERTED   ACCEPTED
kc.completing_the_square         kc.quadratic_roots                EXECUTE      SPECIFIC_METHOD        DERIVED    ACCEPTED
Prerequisite                           Dependent                             Purpose   Scope                 Origin    Status
kc.algebraic_expressions               kc.mensuration                        EXECUTE   SPECIFIC_METHOD       DERIVED   ACCEPTED
kc.fraction_decimal_operations         kc.mensuration                        EXECUTE   SPECIFIC_METHOD       DERIVED   ACCEPTED
kc.circle_angle_theorems               kc.loci_and_construction              EXECUTE   SPECIFIC_TASK_MODEL   DERIVED   ACCEPTED
kc.circle_angle_theorems               kc.loci_and_construction              EXECUTE   SPECIFIC_TASK_MODEL   DERIVED   ACCEPTED
kc.algebraic_expressions               kc.polynomial_operations              EXECUTE   SPECIFIC_TASK_MODEL   DERIVED   ACCEPTED
kc.polynomial_operations               kc.factor_remainder_theorems          EXECUTE   SPECIFIC_TASK_MODEL   DERIVED   ACCEPTED
kc.factorisation_quadratic_trinomial   kc.factor_remainder_theorems          EXECUTE   SPECIFIC_TASK_MODEL   DERIVED   ACCEPTED
kc.linear_equations_one_var            kc.circle_chords_tangents             EXECUTE   SPECIFIC_TASK_MODEL   DERIVED   ACCEPTED
kc.algebraic_expressions               kc.pythagoras_theorem                 EXECUTE   SPECIFIC_TASK_MODEL   DERIVED   ACCEPTED
kc.triangle_angle_properties           kc.pythagoras_theorem                 EXECUTE   SPECIFIC_TASK_MODEL   DERIVED   ACCEPTED
kc.fraction_decimal_operations         kc.midpoint_formula                   EXECUTE   SPECIFIC_TASK_MODEL   DERIVED   ACCEPTED
kc.counting_principle          kc.permutation_combination             EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.algebraic_expressions       kc.permutation_combination             EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.theoretical_probability     kc.compound_probability                UNDERSTAND   ALL_RELEVANT_METHODS   ASSERTED   ACCEPTED
kc.sets_operations             kc.compound_probability                UNDERSTAND   ALL_RELEVANT_METHODS   ASSERTED   ACCEPTED
kc.graphs_of_functions         kc.area_under_curve                    EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.algebraic_expressions       kc.vectors_plane                       EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.pythagoras_theorem          kc.vectors_plane                       EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.gradient                    kc.transformations_cartesian           EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.indices_laws                kc.integration_algebraic               EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.algebraic_expressions       kc.sequences_series                    EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.indices_laws                kc.sequences_series                    EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.linear_equations_one_var    kc.sequences_series                    EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.congruence_similarity           kc.geometric_proofs_riders         EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.algebraic_expressions           kc.plane_area_perimeter            EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.pythagoras_theorem              kc.plane_area_perimeter            EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.congruence_similarity           kc.similar_figures_solids          EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.sequences_series                kc.number_patterns_gp_infinity     EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.algebraic_expressions           kc.number_patterns_gp_infinity     EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.logical_reasoning               kc.logic_valid_arguments           EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.sets_operations                 kc.sets_cardinality_three_sets     EXECUTE      SPECIFIC_TASK_MODEL    DERIVED    ACCEPTED
kc.compound_interest_depreciation   kc.financial_arithmetic                EXECUTE   SPECIFIC_TASK_MODEL   DERIVED   ACCEPTED
kc.algebraic_expressions            kc.financial_arithmetic                EXECUTE   SPECIFIC_TASK_MODEL   DERIVED   ACCEPTED
kc.ratio_proportion_rate            kc.units_conversion                    EXECUTE   SPECIFIC_TASK_MODEL   DERIVED   ACCEPTED
kc.fraction_decimal_operations      kc.units_conversion                    EXECUTE   SPECIFIC_TASK_MODEL   DERIVED   ACCEPTED
kc.pythagoras_theorem               kc.trig_identities                     EXECUTE   SPECIFIC_TASK_MODEL   DERIVED   ACCEPTED
kc.algebraic_expressions            kc.trig_identities                     EXECUTE   SPECIFIC_TASK_MODEL   DERIVED   ACCEPTED
kc.factorisation_patterns           kc.cubes_and_expansion_factorisation   EXECUTE   SPECIFIC_TASK_MODEL   DERIVED   ACCEPTED
Prerequisite                                    Dependent                                                         Purpose                     Scope                                  Origin                Status
Prerequisite                                    Dependent                                                         Purpose                     Scope                                  Origin                Status
kc.algebraic_expressions                        kc.cubes_and_expansion_factorisation                              EXECUTE                     SPECIFIC_TASK_MODEL                    DERIVED               ACCEPTED
kc.grouped_data_measures                        kc.class_boundaries_assumed_mean                                  EXECUTE                     SPECIFIC_TASK_MODEL                    DERIVED               ACCEPTED
kc.data_representation                          kc.class_boundaries_assumed_mean                                  EXECUTE                     SPECIFIC_TASK_MODEL                    DERIVED               ACCEPTED
Algebra               3×3 matrices, determinants & matrix equations               J      matrices_3x3                         Gap → added (v0.4/v0.5)
Algebra               Algebraic expressions & substitution                        W      algebraic_expressions                Covered
Algebra               Forming equations from word problems                        W      formulating_equations                Gap → added (v0.4/v0.5)
Algebra               Change of subject                                           J,W    change_of_subject                    Covered
```