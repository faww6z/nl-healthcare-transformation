# Risk register and responsible AI controls

Proposed controls for a real pilot; not an assessment of NLHS's current security, compliance or clinical practice. Likelihood and consequence are illustrative workshop ratings (L/M/H = low/medium/high), not verified likelihoods. A clinical and privacy review must determine actual risks and residual acceptance before deployment.

| ID | Risk / impact | Initial L / C | Proposed controls | Stop / escalation trigger | Proposed owner |
|---|---|---|---|---|---|
| R1 | PHI exposure or reidentification in small counts | M/H | Data minimization, purpose/access review, preliminary and full privacy impact assessment, authorized aggregation/suppression, controlled exports and retention | Unapproved data access, small-cell disclosure, incident | Privacy custodian |
| R2 | Forecast treated as individual medical readiness or eligibility | M/H | Aggregate-only forecast and UI labels; no clinical recommendation, ranking or write-back; named human owner, staff training | Use for independent clinical decision or prioritizing individual access | Clinical safety lead |
| R3 | Wrong, stale or incomplete operational data | H/H | Validate schema and unit semantics, count reconciliation, metadata and freshness checks, outage fallback, alerts suppressed when stale | Failed reconciliation / breached freshness threshold | Integration owner |
| R4 | Forecast bias across rural/remote areas or smaller service groups | M/H | Assess error and bias by region/service, avoid false zero from missing data, aggregate where appropriate, patient/community input | Material systematic harm or unreviewed equity disparity | Analytics and equity leads |
| R5 | Inaccurate or overconfident forecast causes wasted staffing or missed service | M/H | Baseline comparator, time-based backtest, interval coverage, silent prospective testing, human planning review, monitoring | Error/coverage fails approved tolerance or planning harm signal | Model owner and care coordinator |
| R6 | Community capacity remains binding despite better forecasts | H/H | Report actual actionability and verified available services; maintain capacity interventions; stage gates compare incremental benefits | No feasible actions or no incremental improvement over rules | Operations executive |
| R7 | Duplicate features, duplicate data entry or vendor lock-in | M/M | Inventory current system functions and contracts; reuse views and platforms; verify authorized interfaces | Current tool already fulfills case; no safe integration path | Enterprise architecture owner |
| R8 | Alert burden, workload transfer or poor adoption | M/M | Co-design with coordinators, manage frequency, reason and acknowledgement, measure time and burden | Workload materially worsens or users do not trust/act on information | Change management lead |
| R9 | Authentication, access or service disruption | M/H | Approved identity, least privilege, access reviews and audit logging; tested fallback; controlled release/rollback | Unauthorized access, downtime or failed fallback | Security/operations lead |
| R10 | Confounded evaluation and exaggerated ROI | H/M | Pre-specified primary and balancing metrics; comparator, concurrent change log, case-mix and seasonal analysis; separate capacity from cash; disclose limitations | Cannot distinguish intervention from coding/bed expansion or other concurrent changes | Evaluation and finance leads |
| R11 | Drift after clinical or operational process change | M/M | Monitor input and outcome distributions by time/area; model-version registry; revalidation before changes | Sustained degradation or material source/workflow change | Model owner |
| R12 | Patient/caregiver preferences or accessibility overlooked | M/H | Include patient partners, service teams, affected communities; accessible communication and current care-team escalation | Reported patient safety/access concern requires review | Clinical/patient experience lead |

## Responsible AI decision rules

- Never decide clinical readiness, service eligibility or assign individual priority from an AI prediction.
- Keep the proposed functionality read-only and restrict to aggregate operational forecasting after data review.
- No data export to public AI services. Use only organization-approved environments and contracts.
- Log model versions, aggregate forecast data provenance, validation dates, access, review and fallback; avoid logging sensitive identifiers in model systems.
- Define thresholds and incident ownership before trial. Allow humans to disregard model outputs and raise concerns; suspend the model if patient safety, data quality, privacy or access is compromised.
- Include equity, patient and staff experience, service capacity and cost measures; do not measure success exclusively through fewer hospital days.

## Privacy and governance context

NL's Office of the Information and Privacy Commissioner describes PHIA as regulating custody, use and disclosure of health information and reasonable security measures. The office offers PIA resources and describes preliminary assessments as good practice. A privacy impact assessment is proposed as a pilot gate regardless of the minimum statutory requirements. November 2026 PHIA amendments were proposed; confirm current law, status, authority, approval and applicability with the organization's privacy/legal professionals before any data access. This case does not offer a legal compliance conclusion. [Source register S22, S27](../research/sources.md).

WHO guidance on health AI supports human control, safety, explainability, accountability, equity and ongoing evaluation. [S23](../research/sources.md). These controls reflect those principles but are not proof of regulatory compliance.
