# Mechanism-Based Explainability and Traceability

This directory documents the links between policy evidence, model assumptions, equations, numerical results and conditional decision implications. The approach uses explicit model mechanisms and GenAI-assisted interpretation, as described in the manuscript. These records are reconstructed documentation of the manuscript and revised computational models, not original AI responses or an independently evaluated XAI algorithm.

## Files

- [UK mechanism explanations](UK_mechanism_explanations.md)
- [EU mechanism explanations](EU_mechanism_explanations.md)
- [Evidence-to-equation-to-result mapping](evidence_equation_result_mapping.csv)

## How to verify an explanation

1. Identify the mechanism and reference quantity in the mapping.
2. Consult the corresponding input record in [01_data](../01_data/) and the manuscript equation label.
3. Execute the referenced notebook in [02_models](../02_models/).
4. Compare the output with [04_simulation_results](../04_simulation_results/).
5. Check assumptions, denominators, and interpretation before using the result in decision-making.

The equation labels and source identifiers refer to the manuscript draft dated 9 December 2026. Numerical results are consistent with the manuscript-aligned notebook outputs. Primary-source verification, the final formula provenance audit and review of the final manuscript remain required before release. See [07_validation](../07_validation/).
