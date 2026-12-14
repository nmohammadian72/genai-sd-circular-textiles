# UK Textiles Pact: Mechanism-Based Explanations

**Record status:** manuscript-derived explanation, not a verbatim historical GenAI response. See [evidence mapping](evidence_equation_result_mapping.csv) for equation labels and source keys.

## 1. Current-trend reference

The 2019-normalised 2024 volume, carbon and water indices are 117, 110 and 107. Under constant annual multipliers inferred from 2019–2024, the 2030 reference indices reach 141.26, 123.33 and 116.05. Carbon and water intensity indices fall to 87.31 and 82.16 (footprint index divided by volume index, multiplied by 100). Volume growth outweighs intensity improvements in this projection. This supports evaluating absolute impacts alongside intensity.

Reproduce: [reference notebook](../02_models/UK_reference_model.ipynb); [reference trajectory](../04_simulation_results/UK_reference_trajectory.csv).

## 2. Resale

A scenario adoption share of 0.10 multiplied by a reported displacement rate of 0.646 yields 0.0646, or 6.46% fewer new purchases relative to reference purchases. The model transfers this change to volume under its comparable-weight and supply-response assumptions. Linear interpolation of WRAP's footprint-specific response estimates at 5% and 10% replacement gives carbon and water reductions of 1.584% and 2.584%, respectively, relative to their 2030 reference footprints. The footprint response already reflects purchase displacement; it is not multiplied by an additional volume-reduction factor.

## 3. Durability and repair

Extending the lifetime of half the garments from 3.3 to 4.05 years gives a relative reduction in steady-state replacement demand of `0.5 * (1 - 3.3 / 4.05) = 0.09259259`. The 9.26% reduction is a replacement-only benchmark for volume. Separate WRAP response factors yield carbon and water reductions of 8% and 10% relative to the 2030 reference footprints. The explanation supports evaluation of lifetime-extension and repair interventions, with the stationary-stock and full-replacement assumptions retained.

## 4. Recycled fibre

At equal new-textile volume, increasing recycled content from 16% to 30% changes the virgin share from 84% to 70%. The relative reduction in the virgin-fibre demand proxy is `1 - 0.70 / 0.84 = 0.1666667`, or 16.67%. This is a material-composition mechanism, not a change in total volume. Carbon and water effects remain unquantified for this scenario.

Reproduce sections 2–4: [intervention notebook](../02_models/UK_intervention_model.ipynb); [intervention results](../04_simulation_results/UK_intervention_results.csv). All interventions are individual scenarios evaluated against a common reference, not a combined intervention.
