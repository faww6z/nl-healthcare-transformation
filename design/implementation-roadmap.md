# Implementation and evaluation roadmap

Proposed 24-week discovery-to-decision outline, not a delivery promise. Timing depends on institutional approvals, local volumes, integration readiness, clinical safety review and availability of an appropriate comparator. No live implementation is part of the independent case study.

![Implementation roadmap](../figures/08_pilot_roadmap.png)

| Phase | Indicative weeks | Activities | Decision gate |
|---|---:|---|---|
| 1. Discovery and governance | 1–4 | Interview care coordinators, providers, service managers, patient partners, data owners; inventory existing features; define delay categories, available actions and data ownership; initiate privacy/security and clinical safety review | Confirm unmet need, accountable owners, lawful access and acceptable pilot scope. Stop if functionality already exists or no actionable gap. |
| 2. Establish baseline and rules | 5–12 | Collect 8 weeks of approved baseline information (extend if sparse); audit timestamps, case-mix and denominator definitions; configure existing workflow rules/reporting where possible; record concurrent initiatives and costs | Verify data completeness, capacity units, workload, outcome baselines and evaluation design. If rules resolve the problem, do not add AI. |
| 3. Shadow forecast and validate | 13–16 | Backtest approved aggregate historical data, compare naive/statistical challenger and uncertainty; shadow forecasts with no operational action; assess reliability, bias and service response feasibility | Clinical/operations, privacy and analytics leads approve accuracy, coverage, workload and actionability criteria. Otherwise retain rules. |
| 4. Supervised comparative pilot | 17–22 | Compare enhanced rules/workflow vs rules plus forecast with a concurrent comparison where feasible; monitor referral timeliness, ALC outcomes, safety, workload, equity and cost; maintain existing care decisions | Weekly safety reviews. Pause/rollback for privacy, safety, data-quality or material burden signals. Extend duration if underpowered. |
| 5. Evaluate and decide | 23–24 | Estimate incremental effects and uncertainty, review patient/staff feedback, verify actual marginal costs and realization; challenge assumptions and redo scenario model | Scale only if validated incremental value and acceptable safeguards; otherwise refine, retain rules or address physical capacity. |

## Site selection

Central and Western have relatively high reported ALC shares, but these shares are not adjusted performance rankings. Choose candidate units after confirming current absolute ALC volumes, case mix, delay attribution, home/transition service capacity, workflow similarity, leadership readiness and adequate comparator. An adult service with an existing referral workflow and actionable home-support requests is a reasonable discovery candidate; no facility is selected in this portfolio study.

## Evaluation design

The current local aggregate indicator cannot identify causal intervention effects. Use a staged rollout with concurrent rules-only comparator if feasible; a cluster-randomized or stepped-wedge rollout is preferable if operational and ethics teams approve and sufficient clusters exist. Otherwise use a controlled time-series or difference-in-differences approach only after testing pre-trend assumptions and considering interference. Avoid comparing a single short before/after period with unrelated sites.

- Unit and eligibility: prespecified clinically managed adult episodes with relevant support-referral pathway; intervention never changes the clinical definition of ALC.
- Define the primary operational outcome before pilot: ALC patient-days per eligible episode (or post-readiness waiting days under consistent definitions), with a treatment-policy analysis that includes eligible episodes even without ALC. Handle zeros, censoring, competing dispositions and follow-up consistently; consider appropriate time-to-event methods if warranted.
- Measure administrative lead time separately: elapsed time from documented service referral to confirmed arrangement for eligible tasks, including unresolved and cancelled statuses in prespecified reporting to limit completion bias.
- Model secondary counts and timing with appropriate distributions and robust/cluster-aware uncertainty; report absolute changes with intervals, not just relative improvements. Prespecify outcome hierarchy and missing-data plan.
- Baseline determines minimum meaningful effect, sample size, practical thresholds and duration. Do not assume 6 weeks is sufficient; expand or report the pilot as inconclusive.
- Record new beds, capacity changes, staffing, seasonality, coding, CorCare transition and other initiatives that could confound outcomes.
- Monitor cross-unit spillovers and patient destination/access disparities. Do not claim causality unless design and assumptions support it.

## Metric dictionary (proposed)

| Category | Metric | Operational definition / safeguard |
|---|---|---|
| Primary | ALC days per eligible episode | Sum of ALC-designated days / eligible episodes, including episodes with zero ALC days, with consistent follow-up and coding; no artificial early discharge |
| Process | Referral-to-confirmation lead time | Time from recorded referral to documented service arrangement; report distribution and unresolved/cancelled cases |
| Reach | Eligible referrals included | Workflows reached / eligible workflows; reconcile records |
| Forecast | Aggregate MAE / interval coverage / signed error | Compare prospective weekly counts to simple baseline and examine service/zone differences; no inference of individual readiness |
| Balancing | 7/30-day unplanned readmissions, safety incidents, patient/caregiver experience | Prespecify definitions and capture within authorized clinical review; do not treat a short, underpowered pilot as proof of safety |
| Workforce | Coordinator time and workload | Structured measurement and feedback, monitor additional burden |
| Equity | Service access and wait differences by group or geography | Use approved aggregation, suppression and appropriate context; investigate issues rather than punitive ranking |
| Economics | Incremental operating and implementation costs, marginal avoidable expenditure, capacity use | Separate actual cash impact, community resource costs and noncash capacity benefits; don't equate average stay cost with savings |

No predetermined numerical thresholds are justified by the current evidence. Set clinical, statistical, economic and safety criteria with stakeholders after baseline measurement.

## Operating model and responsibilities

| Role | Accountability |
|---|---|
| Executive sponsor and operations lead | Business objective, staffing, service capacity and scale/stop decision |
| Clinical lead and coordinators | Patient safety, workflow, readiness and oversight |
| Data owner and integration team | Approved access, interface verification, reconciliation and quality |
| Analytics team | Aggregate forecasts, comparison, versioning and monitoring |
| Privacy, security and ethics governance | Data authority, safeguards, human review, access and incident handling |
| Finance and evaluation team | Incremental costs and effects, attribution limits, evidence and decision gates |
| Patient/community partners | Experience, accessibility, equity and feasibility feedback |

No role title implies a real NL Health Services assignment or approval.
