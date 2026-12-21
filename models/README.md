# Model assumptions

`assumptions.json` contains all adjustable scenario inputs. The **only observed numeric input** to the intervention model is the rounded historical 104,000 ALC patient-days (CIHI November 2025 context report, 2023–24, [S02](../research/sources.md)). All operational parameter ranges and costs are analyst-selected placeholders. They have not been derived from, or validated by, NL Health Services or external study effect sizes. The range endpoints are thought experiments rather than statistical bounds.

| Input | Meaning |
|---|---|
| addressable_share | Portion of ALC days associated with barriers that a new coordination intervention could potentially address (not all ALC days). |
| workflow_reach | Portion of those potential days reached through adoption, coverage and actionable workflow. |
| rules_effect | Fraction of reached addressable days avoided with a strengthened process/rules intervention compared with current operations. |
| incremental_ai_effect | Further fraction of reached days remaining after the rules intervention avoided through AI; negative values represent implementation friction eroding the rules benefit, not an estimated safety risk. |
| capacity_ceiling_share | Maximum fraction of the annual historical ALC-day base plausibly released after community, staffing and other constraints; not measured added bed supply. The same cap applies to both options. |
| incremental AI costs | AI-specific one-time setup and annual operating costs over the rules intervention; not procurement estimates. |
| cash realization fraction | Share of incremental released bed-days that could translate into genuinely avoidable spending, not merely reusable capacity. |
| avoidable cash cost per realized day | Marginal cash cost avoided per realized day, not the standardized full cost of a stay. |
| added community cost per incremental day | Illustrative net added cost of supporting transitions, applied across incremental released days; a simplifying proxy, not a cost per home-care day. |
| discount rate, horizon | Illustrative time-value assumptions and steady-state horizon. No inflation, ramp-up, residual value or real procurement evidence. |

Monte Carlo inputs use independent triangular distributions for sensitivity exploration, not empirical priors. Positive or negative results and proportions refer only to these chosen distributions. Correlated constraints and local heterogeneity may materially change results. Use the named deterministic capacity-constrained and friction cases to examine those limitations. Do not infer probability of success or confidence intervals.
