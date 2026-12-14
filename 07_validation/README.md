# Numerical Verification and Formula Provenance

This directory contains an independent numerical check of the exported simulation tables and a working formula-provenance register for the manuscript version dated 9 December 2026.

## Files

- `verify_results.py`: standard-library Python script that recalculates the five exported CSV tables from the repository inputs and checks them against the manuscript's reference results. It checks UK growth and intensity identities, intervention calculations and missing footprint values, all 48 EU monthly stock-flow records, capacity constraints, and the conditional stability threshold.
- `verification_report.txt`: captured output from executing the script on the prepared repository inputs and outputs.
- `formula_provenance.csv`: preliminary classification of all 30 labelled equations in the reviewed manuscript, plus the mechanism-based explanation framework. Each row specifies the basis and the outstanding scientific review.

## Run the checks

From the repository root, using Python 3:

```bash
python 07_validation/verify_results.py
```

The script uses the CSV files in `01_data` and `04_simulation_results`. It requires no additional Python libraries. To verify the notebooks themselves, execute the three notebooks in `02_models` and compare their newly exported CSV files with those in `04_simulation_results`.

## Interpretation and limitations

Passing these checks demonstrates numerical consistency with the specified equations, input files and reference outputs. It does not independently establish empirical validity, legal applicability, or correctness of the underlying evidence. The capacity threshold is conditional on the specified inflow and eligible destruction bound. The source keys in the provenance register are manuscript citation keys, not independently verified bibliographic records. A formula-by-formula author review of original sources, assumptions, units and model boundaries is required before release. Update this register against the final manuscript, including any unlabelled equations and later revisions.
