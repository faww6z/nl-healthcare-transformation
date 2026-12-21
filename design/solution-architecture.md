# Proposed solution: discharge demand and coordination analytics

Independent case study | December 2026 | **Concept only — not an implemented system**

## 1. Decision and design principle

Should NL Health Services improve its existing discharge coordination workflow and test whether aggregate predictive analytics creates incremental value? Recommend discovery and a rules-first evaluation, not procurement of a replacement system. The [quantitative model](../research/quantitative-analysis.md) shows that the same downstream capacity ceiling can eliminate incremental AI benefit, and that the illustrative reference NPV is negative. The design must therefore compare a simpler intervention with a bounded forecasting enhancement.

**Do not build another discharge management application.** CorCare is a shared provincial health record; DischargeHUB publicly describes task management, service coordination and workflow automation. The provider describes features rather than confirming their configuration at NL sites. Actual availability, data access, APIs, integration, current coverage, function overlap and contractual rights must be verified in discovery. [S08–S09, S25 in the source register](../research/sources.md).

The distinct proposed capability, if a gap exists, is **aggregate discharge-support demand forecasting and capacity-gap visibility** for service coordinators. It does not predict individual discharge readiness, rank patients, allocate beds, make medical decisions or automatically alter records.

## 2. Options and decision matrix

The following is a provisional workshop scoring framework, not evidence of actual vendor performance. 1 = unfavorable, 5 = favorable. Weights reflect this case's objectives and can be revised after stakeholder input. Safety, lawful data access and actionability are mandatory gates regardless of score.

| Criterion | Weight | A: strengthen existing process | B: rules + reporting | C: B + aggregate AI forecast |
|---|---:|---:|---:|---:|
| Ability to address coordination delays | 25% | 3 | 4 | 4 |
| Feasibility and integration | 20% | 5 | 4 | 2 |
| Affordability and change effort | 20% | 5 | 4 | 2 |
| Safety, transparency and oversight | 20% | 5 | 5 | 3 |
| Adaptability / future planning | 15% | 2 | 3 | 5 |
| **Illustrative weighted score / 5** | **100%** | **4.05** | **4.05** | **3.15** |

Weights and scores are judgmental placeholders. The tie supports discovering whether existing workflow improvements alone are adequate before adding analytics. C's lower score is not a measured verdict against AI; its differentiated value and risks need validation. Physical capacity/workforce expansion remains a parallel intervention, not a fourth interchangeable software feature.

## 3. Future-state architecture

![Proposed architecture](../figures/07_solution_architecture.png)

```mermaid
flowchart TD
    A["Existing clinical record: CorCare"] --> C["Approved read-only feeds / validated aggregates"]
    B["Existing coordination: DischargeHUB"] --> C
    D["Community service availability"] --> C
    C --> E["Validation and reconciliation"]
    E --> F["Rules and aggregate reporting"]
    E --> G["Optional demand forecast"]
    F --> H["Coordinator review in approved workflow"]
    G --> H
    H --> I["Human actions in existing systems"]
    I --> J["Audit and outcome monitoring"]
```

Arrows represent hypothetical approved data flows, not deployed APIs or live integrations. Confirm whether the current systems already provide these views and use them instead where possible. Existing authoritative data remain in their source systems. A forecasting module would use only the minimum approved aggregate data. No direct model-to-clinical-record write path or new shadow task queue is proposed.

### Functional layers

| Layer | Proposed capability | Accountability |
|---|---|---|
| Existing record | Documented readiness and care decisions remain in CorCare | Clinical team |
| Existing workflow | Authorized referral initiation, task status, handoffs and communication stay within approved coordination channels | Discharge coordinator / service provider |
| Data preparation | Approved operational feeds, validation, duplicate detection, timestamp alignment, completeness, lineage | Data integration owner |
| Rules/reporting baseline | Aggregate overdue referral counts, outstanding service needs, service-availability gaps and status freshness; use existing functionality if present | Operations |
| Optional forecasting | Estimate next-week aggregate referral volumes by service group and zone; display prediction ranges, freshness and baseline comparison | Analytics lead |
| Human-reviewed action | Coordinator and community teams investigate gaps, adjust administrative plans when feasible, confirm service arrangements within existing systems | Operational owner |
| Oversight | Review access logs, data quality, forecast error, workload, outcomes, equity and incidents | Governance group |

Start with read-only, scheduled approved aggregate extracts or an approved reporting layer. Prefer an existing integration capability over custom middleware. HL7 FHIR Task is an example of a standard for representing work status, not evidence either local product exposes a particular resource or endpoint. Any FHIR version/profile or other interface would be confirmed with the local data and vendor owners. [S26](../research/sources.md).

## 4. Workflow before and after the proposed change

Current state is a **hypothesis for discovery**, not an observed internal process.

1. Care team documents readiness and service needs; patients and families remain involved.
2. Existing approved workflows initiate referrals to relevant supports and record task status.
3. Service providers communicate availability and unresolved barriers.
4. Coordinators confirm arrangements; clinical staff authorize discharge according to existing procedures.

Proposed addition:

- Aggregate, time-stamped view of referrals due, overdue or lacking a confirmed service response, with visibility of capacity only where current data qualify.
- Daily coordinator review of delays by service category; route any action to existing approved workflow, not an automated patient decision.
- Weekly aggregate forecast of expected incoming referrals by service and region, viewed beside confirmed capacity/uncertainty.
- Optional forecast in shadow mode before being considered for operational use.
- Validate whether forecasting supplies useful lead time beyond the rule-based view and changes a feasible staffing or service-planning decision. If capacity cannot be changed, no incremental action is implied.

## 5. Minimum proposed data contract (not an accessible dataset)

| Field | Grain | Purpose / safeguard |
|---|---|---|
| week_start | Zone/service/week | ISO-week aggregation, consistent time zone |
| health_zone, service_group | Zone/service/week | Coarse service categories; merge/suppress low counts per approved policy |
| observed_new_referrals | Count | Forecast target; observed requests are not the same as unmet need |
| pending_referrals_at_cutoff | Count | Starting backlog, count point in time |
| due_referrals, overdue_referrals | Count | Define due date and status explicitly; no case-level data in model |
| completed_referrals | Count | Monitor process, with reopened/cancelled cases reconciled |
| confirmed_capacity | Count or service units | Only when definitions and units match demand; distinguish absent, zero and stale |
| extract_timestamp, source_system, quality_flag | Metadata | Lineage, missingness and freshness |

Do not join incompatible service units (e.g., equipment items vs staffing hours). Different service measures must remain separate. No names, demographic-level patient records, diagnoses, clinical text or direct/pseudonymous patient identifiers in the forecast dataset. Clinical/case-level evidence for evaluation would stay inside authorized custodial workflows with approved minimization and access. Small-cell counts may still reveal personal information; privacy team must set aggregation and suppression rules.

## 6. Analytics specification and evaluation

Target: weekly **new recorded discharge-support referrals** by service group and sufficiently populated geographic unit, at a one-to-two-week planning horizon. Count pending backlog separately; ensure historical requests are real and timestamped. Recorded demand is affected by referral behavior, available services and coding changes, so it is not true population need. Do not use future information or actual completions as features before they are known.

Champion/challenger:

1. Seasonal naive or recent median baseline (e.g., matching weekday/week if applicable).
2. Transparent statistical count model, such as Poisson or negative-binomial regression where support and dispersion justify it; evaluate calendar/lag effects and uncertainty.
3. Optional tree-based model only if enough data and better performance/actionability justify its complexity.

Train only on approved aggregate history. Use rolling-origin temporal validation, a held-out later period, and separate zone/service slices. Evaluate MAE, WAPE only when aggregate actuals are nonzero, empirical interval coverage, bias, and error by service and region. Use a paired comparison against naive or rules-only planning, not random train/test leakage. If data are too sparse, pool only with a justified hierarchy or retain the simple baseline. Avoid patient prediction or automated decisions.

Outputs: forecast referral count and interval, last refresh, observed backlog, confirmed capacity only when comparable, and an explicit flag if capacity is unknown/stale. No urgency or clinical appropriateness score. An approved senior operational reviewer decides whether any alert should be actioned. If forecast performance degrades, data go stale or errors exceed prespecified pilot tolerances, disable the forecast and fall back to existing processes.

Forecast accuracy is not the final outcome. Evaluate actual administrative lead time, ALC length of stay and balancing measures in a separate prospective workflow comparison using [pilot plan](implementation-roadmap.md). No model has been trained on NL records; the project provides a prospective design.

## 7. Operational requirements

- Identity and least privilege through approved organization controls; separate operational and analytics roles and environments.
- Logged read access, data/version lineage and auditable changes; approved retention, secure transport and storage, no external model endpoints or public dashboards.
- On feed failure: label stale data; suppress forecasts/alerts as appropriate; fall back to current workflow; reconcile backfill before resuming.
- Interface idempotence, timestamp and status checks, source-to-report count reconciliation; freeze decisions if data quality is insufficient.
- Confirm stakeholder ownership, service contacts, support plan, accessibility and workload before pilot launch.
- Use [risk register](risk-register.md) and pre-specified implementation gates. No AI decision on eligibility or discharge; no assumption that a prediction creates scarce services.

## 8. Questions to resolve with a real client

- What functions already exist in CorCare, DischargeHUB, the planned coordination centre and any existing reporting solution?
- Is recorded referral demand sufficiently complete and consistent? How are cancellations, repeated referrals, status changes and holidays recorded?
- Are services willing and able to adjust capacity in response to forecasts? Which unit of capacity is comparable to requests?
- Is there an administrative-delay cohort with sufficient volume for a paired or cluster evaluation? Who owns clinical and operational outcomes?
- What governance, procurement, approved environments, existing vendor licenses, data interfaces and support obligations apply?

If there is no unmet need, no safely authorized data, no useful operational action or no incremental benefit over basic reporting, do not introduce an additional AI module.
