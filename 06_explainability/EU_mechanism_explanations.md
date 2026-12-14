# EU Unsold Textiles: Mechanism-Based Explanations

**Record status:** manuscript-derived explanation, not a verbatim historical GenAI response. This illustrative retailer-level model uses monthly quantities and a one-month time step. Scenario inputs and legal context are distinguished in the [evidence mapping](evidence_equation_result_mapping.csv).

## 1. Return prevention

Monthly returns are `R = N*r*(1-a*f)`. With 10,000 purchases, a 20% reference return rate, 10% reduction in size-related returns, and an assumed size-related fraction of 50%, returns decline from 2,000 to 1,900 (5%). At unchanged routing share 0.56, unresolved inflow falls from 1,460 to 1,416 garments per month. Monthly destruction falls from 584 to 566.4, and final stock falls from 4,712 to 4,395.2 after 12 steps. Fractional garments are expected aggregate quantities.

## 2. Improved return management

Changing the effective routing share from 0.56 to 0.78 increases redistribution from 1,120 to 1,560 garments per month. Monthly unresolved inflow becomes `580 + 2000 - 1560 = 1020`. Monthly destruction is 408 and final unresolved stock is 1,544. This traces the stock reduction to a distinct upstream routing mechanism; the routing shares adapt reported eventual recovery outcomes to a monthly model.

## 3. Illustrative ESPR scenario

The reference unresolved inflow is 1,460 garments per month. The illustrative destruction factor of 0.05 yields an upper bound of 73 garments per month; with sufficient eligible garments and prioritised handling of 900 garments, the model realises that bound. The factor is a modelling assumption, not a legally permitted destruction percentage. Monthly destruction declines by 87.5% relative to 584 in the comparator. The balance `1460 - 900 - 73 = 487` explains stock accumulation, from 5,000 initially to 10,844 after 12 months. Restricting destruction therefore requires attention to alternative handling capacity.

## 4. Conditional capacity threshold

With the same inflow and realised destruction bound, minimum handling to prevent further accumulation is `1460 - 73 = 1387` garments/month. Additional capacity is 487 garments/month, or `487/900*100 = 54.111%`. This stabilises existing inventory rather than clearing it. If no destruction is realised, the corresponding analytical threshold is 1,460 garments/month (+62.222%). The thresholds are conditional operating requirements, not regulatory quotas or economically optimised investments.

## 5. Explanation and model revision

The initial screening comparison transferred identical proportional changes across indicators with different meanings. Human review identified the indicator-mapping inconsistency and prompted re-specification of variables, mechanisms and equations. The revised stock–flow model separates return prevention, redistribution, handling and destruction, and traces outcomes through garment conservation. See [human–AI workflow](../05_human_AI_workflow/) for the historical notebooks and revision documentation. These records describe the documented revision without reconstructing purported original prompts or feedback transcripts.

Reproduce: [EU notebook](../02_models/EU_stock_flow_model.ipynb); [scenario results](../04_simulation_results/EU_scenario_results.csv); [monthly flows](../04_simulation_results/EU_monthly_stock_flows.csv); [capacity threshold](../04_simulation_results/EU_capacity_threshold.csv).
