# Quantitative scenario analysis and financial decision framework

Independent case study | December 2026

**Decision question:** What incremental operational and financial value would AI-assisted discharge coordination need to demonstrate over a simpler rules/workflow intervention?

This is a conditional scenario model, not a forecast, trained prediction system, causal estimate or budget proposal. The rounded historical scale is observed; every intervention parameter, cost and distribution below is illustrative and must be verified before a real decision.

## 1. Baseline and scope

CIHI's November 2025 long-term care context report recorded approximately 104,000 ALC patient-days in Newfoundland and Labrador in 2023–24 (about 284 occupied-bed equivalents, as reported by CIHI). The separate latest indicator workbook reports 23.2% for 2025–26. Do not derive a current absolute count by combining those different data releases. See [sources S01–S02](sources.md) and [data provenance](../data/README.md).

ALC denotes patients needing a different level of care. It does not imply all stays are preventable or attributable to coordination.

![NL health zones](../figures/02_nl_zone_profiles.png)

## 2. Operational model

For historical illustrative base D = 104,000 ALC patient-days:

- a = proportion potentially addressable by coordination
- r = workflow reach (adoption, coverage and actionability)
- b = relative avoidance within the reached opportunity using improved rules/workflow
- e = incremental AI effect on reached days remaining after rules
- c = downstream capacity ceiling, expressed as a share of the historical base

Reached opportunity E = D × a × r; capacity ceiling K = D × c.

- Rules-only benefit B = min(E × b, K).
- Rules + AI benefit C = min(max(0, E × [b + (1 − b) × e]), K).
- Incremental AI contribution I = C − B.

This compares both interventions against the same opportunity and capacity constraints; no double counting of rule-based benefits. Negative incremental effects represent friction that erodes rules-only benefit. The ceiling is an illustrative proxy, not measured capacity or a queueing model.

### Reference illustration

| Input | Value | Status |
|---|---:|---|
| Historical annual ALC days | ~104,000 | CIHI 2023–24 context report |
| Addressable coordination share | 15% | Assumed |
| Workflow reach | 60% | Assumed |
| Rules effect within reached pool | 15% | Assumed |
| Incremental AI effect on residual pool | 8% | Assumed |
| Capacity ceiling as share of historical base | 2.5% | Assumed |

E = 9,360; K = 2,600. B = 1,404; C = 2,040.48; I = 636.48 conditional annual bed-days (approximately 1.74 average bed equivalents on a normalized 365-day year).

### Deterministic alternatives

| Scenario | Rules only | Rules + AI | Additional AI days |
|---|---:|---:|---:|
| Low opportunity | 78 | 108 | 30 |
| Reference illustration | 1,404 | 2,040 | 636 |
| High potential, saturated capacity | 4,160 | 4,160 | 0 |
| High potential, capacity headroom | 1,950 | 4,160 | 2,210 |
| Capacity constrained | 520 | 520 | 0 |
| No incremental AI effect | 1,404 | 1,404 | 0 |
| Implementation friction | 1,404 | 1,165 | −239 |

Rounded for communication. Figures are not predicted healthcare outcomes. See [scenario assumptions](../models/assumptions.json) and [unrounded outputs](../results/operational_scenarios.csv).

![Operational comparison](../figures/03_operational_scenarios.png)

Capacity may erase incremental AI value even when the addressable opportunity is large. This matters more than hypothetical model accuracy alone.

## 3. Monte Carlo exploration

50,000 draws, seed 42, independent triangular distributions for the five uncertain inputs. Low/mode/high values are analyst-chosen exploratory ranges, not empirical priors or confidence bounds.

| Output | 5th draw percentile | Median draw | 95th draw percentile |
|---|---:|---:|---:|
| Rules-only annual bed-days | 574 | 1,259 | 2,316 |
| Rules + AI annual bed-days | 755 | 1,539 | 2,736 |
| Incremental AI annual bed-days | 0 | 212 | 918 |

Calculate each paired incremental result before summarizing; subtracting the separate medians does not produce the median increment. Under these assumptions, 28.8% of draws have zero incremental benefit, 3.5% are negative, and 49.3% hit the combined capacity ceiling. These are proportions within the chosen assumption space, not probabilities of real-world success.

![Incremental draw histogram](../figures/04_incremental_ai_simulation.png)

A one-at-a-time sensitivity grid around the reference model uses 201 evenly spaced points plus the exact reference input for each variable. It retains interior extrema to reflect capacity saturation. Incremental effect (−239 to 1,196 days) and capacity ceiling (0 to 636 days) materially change the result under these ranges. Addressability and reach can produce nonmonotone incremental benefits once rules exhaust capacity.

![One-way sensitivity](../figures/05_one_way_sensitivity.png)

The model does not include patient heterogeneity, dynamic queues, downstream correlations, staffing constraints by day or causal effect estimates.

## 4. Preliminary financial case

Evaluate the extra cost of AI over the improved rules/workflow approach, not the whole combined intervention.

Let I+ = max(I, 0); q = share of additional released bed-days that produce realizable avoidable cash; m = marginal cash cost per realized day; h = additional community-support cost proxy per incremental day; O = annual AI-specific operating costs; S = AI-specific setup costs.

- Gross cash = I+ × q × m.
- Annual incremental cash flow = I+ × (q × m − h) − O.
- NPV = −S + discounted annual cash flows over three years.
- Gross break-even cash per released day = h + (O + S / discounted annuity factor) / I+ (positive I only).

Reference assumptions: S = CAD 100,000; O = CAD 50,000/year; q = 25%; m = CAD 200; h = CAD 25; three years at 3% discount. These are illustrative, not procurement prices or measured costs. A standard cost per hospital stay is not a marginal cost per ALC day. Do not equate released capacity with cash savings.

| Reference result | Conditional value (CAD) |
|---|---:|
| Additional annual bed-days released | 636.48 days |
| Annual gross avoidable cash | 31,824 |
| Annual added community support proxy | −15,912 |
| Annual AI operating cost | −50,000 |
| Annual net operating cash | −34,088 |
| Year-one net cash incl. setup | −134,088 |
| Three-year discounted incremental NPV | −196,422 |
| Break-even gross avoided cash per additional released day | 159.10 |
| Break-even marginal avoided cost per realized day (at 25% realization) | 636.41 |

The illustrative reference case has negative NPV. At 50% realization and CAD 400 avoided cash per realized day, holding other assumptions constant, NPV is approximately +CAD 73,631. That is a conditional example, not an assertion that the cost or realization fraction is attainable.

![Financial sensitivity](../figures/06_financial_sensitivity.png)

The model assumes steady annual cash flow with no inflation, ramp-up or salvage value. Negative incremental days produce no credited savings but do not monetize additional losses; the model could understate negative-case financial effects. Noncash patient access, staff workload and safety outcomes remain separate, not assigned fictitious monetary values.

## 5. Decision and evidence required

- Validate the share of delays attributable to addressable coordination barriers within existing systems.
- Measure available safe discharge pathways, actual workflow reach and adoption.
- Use a rules/workflow improvement comparator, then prospective silent testing of AI and a supervised comparative pilot if justified.
- Estimate incremental AI effect from local pilot data, not a published AUC.
- Verify one-time and recurring incremental costs, cash realization and marginal community support costs; evaluate ramp-up, downside and uncertainty.
- Track balancing measures: readmissions, patient and caregiver experience, equity, clinical safety and staff burden. Clinical teams retain decisions.

**Conclusion:** process first, AI only if its incremental benefit is demonstrated. The model exists to identify what must be true and what should be measured, not to claim savings or recommend immediate procurement.

## Reproduction

Run from the repository root:

```sh
python scripts/scenario_model.py
python scripts/generate_figures.py
python -m unittest discover -s tests -v
```

- [Model assumptions and definitions](../models/README.md)
- [Operational scenarios](../results/operational_scenarios.csv)
- [Monte Carlo summary](../results/simulation_summary.csv)
- [Simulation diagnostics](../results/simulation_diagnostics.json)
- [One-way sensitivity](../results/one_way_sensitivity.csv)
- [Financial scenarios](../results/incremental_financial_scenarios.csv)
- [Financial sensitivity grid](../results/financial_sensitivity_grid.csv)
