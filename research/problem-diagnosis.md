# Research and problem diagnosis
## Reimagining hospital patient flow in Newfoundland and Labrador

Independent case study | Evidence cutoff: 21 December 2026

### Executive assessment

**The problem is real, varies considerably within the province, and cannot be solved by AI alone.** ALC occupies a substantial share of inpatient days. Existing discharge software and new transitional capacity address parts of the issue, but NL Health Services reports that its 2024–26 ALC length-of-stay goal was missed. The strongest proposed opportunity is to test whether earlier visibility of administrative barriers and coordination of available post-acute services can improve the current workflow, compared with simpler workflow changes. This is a testable recommendation, not a claim that the current platforms lack these functions or that an AI intervention has already demonstrated an effect in NL.

Source IDs below refer to the [source register](sources.md).

## 1. Define and measure the problem

ALC is a designation by the care team when the patient's required level of care no longer matches the acute-care setting. The patient may require other ongoing care and cannot necessarily go home immediately. CIHI's indicator divides ALC patient-days by total eligible hospital patient-days. It is not the percentage of patients with a delayed discharge, nor the fraction of days that software can eliminate. ALC criteria and the mix of patients and facilities affect measurements. [S01, S24]

### Latest available official workbook: 2025–26

The CIHI data file (created 27 August 2026) was downloaded and Table 1 was extracted directly. The province/territory series and all five NL zones are in [the derived dataset](../data/processed/alc_indicator_province_nl_zones.csv).

| Fiscal year | NL ALC patient-days (%) |
|---|---:|
| 2021–22 | 21.5 |
| 2022–23 | 23.5 |
| 2023–24 | 23.7 |
| 2024–25 | 23.2 |
| 2025–26 | 23.2 |

The latest value is up 1.7 percentage points from 2021–22 and unchanged from 2024–25. These are descriptive trends, not a causal before-and-after analysis of DischargeHUB or CorCare.

| Zone | 2021–22 (%) | 2025–26 (%) | Change (percentage points) |
|---|---:|---:|---:|
| Central | 33.0 | 38.6 | +5.6 |
| Western | 29.9 | 34.6 | +4.7 |
| Labrador–Grenfell | 30.2 | 26.0 | −4.2 |
| Eastern–Rural | 18.3 | 22.5 | +4.2 |
| Eastern–Urban | 12.6 | 11.2 | −1.4 |

Central exceeded Eastern–Urban by 27.4 points in the latest release (3.45 times its reported share). This variation makes a uniform province-wide intervention questionable. It does **not** demonstrate which zone is better managed; CIHI expressly cautions about comparisons due to service and case-mix differences. Absolute counts and patient-specific barriers are needed to allocate resources. [S01]

Selected province/territory results for 2025–26: PEI 25.2%, NL 23.2%, NB 20.8%, NS 18.8%, Ontario 16.5%, Alberta 14.9%, Saskatchewan 12.1%. No Canadian total appears in this workbook; an unweighted average of provincial percentages would be misleading. Quebec is not covered.

### Historical absolute burden

CIHI's November 2025 LTC context report described approximately 104,000 ALC patient-days in NL during 2023–24, equivalent to continuously occupying about 284 beds. That report used 24.3% in 2023–24 (Canada 16.9%) whereas the newer indicator workbook reports 23.7% for NL in the same year. Do not combine these releases as one series; the precise source of the difference was not verified. The absolute historical burden is retained only as a separately sourced scenario anchor, not extrapolated to 2025–26. [S01, S02]

CIHI's 2026 national ED-flow analysis reports a median inpatient stay of 24 days for the ALC-designated group admitted via ED, compared with four days for the overall ED-admitted cohort, in 2024–25. These are national cohort figures, not NL or a direct estimate of avoidable days. [S13]

## 2. Root causes: separate capacity from coordination

| Hypothesis | Supporting evidence | Potential response | What remains unknown |
|---|---|---|---|
| Limited appropriate long-term care and transitional beds | March 2026 provincial LTC queue: 489 people, including 160 in acute care; government announced additional Corner Brook capacity [S05, S11] | Expand appropriate placement capacity; track queue and service type | Actual wait duration, acuity, turnover, zone-specific denominators |
| Rising demand for care outside hospital | LTC supply rose from 2021–25 but did not keep up with population growth among age 75+; rate fell from 63.7 to 59.6 beds per 1,000 in that age group [S02] | Match community resources to local needs | Home care and LTC staffing levels, eligibility and demand forecast |
| Home support coordination and availability | Existing provincial home support program and DischargeHUB specifically target transition needs [S08, S10] | Make available service status and referral completion visible earlier | Service availability by area, status completeness, current bottleneck durations |
| Workflow timing and inconsistent designation | NLHS reports new ALC criteria materials and discharge pathways; Health Accord recommended standardized transition planning [S04, S07] | Better timestamp data, referral rules, daily structured reviews | Whether late referrals remain frequent after current initiatives |
| Complex patient needs and geography | Case mix, rural access and facility profiles vary; Canadian ALC literature identifies multiple downstream barriers [S03, S06, S14] | Segment services and evaluate equity | Local case mix, transport limitations, accessible care options, caregiver burden |

The March 2026 LTC queue contained 160 acute-care patients (32.7% of that queue). The count refers to one point in time, only LTC placement and only the queue reported to the committee. It is not the full ALC census. In October 2026, the province announced $21 million for 45 additional LTC spaces in Corner Brook, staged for 2027; that is capital scope and planned capacity, not a technology cost comparison. [S05, S11]

A local Quality of Care NL analysis from April 2025 reported 2023–24 ALC shares of 33.6% at Central Newfoundland Regional Health Centre and 43.2% at Western Memorial Regional Hospital alongside occupancy measures above 100%. This is useful historical corroboration of pressure, not proof that ALC causes all excess occupancy or that these sites currently lack particular features. Its standardized stay cost is not the marginal value of an ALC bed-day. [S06]

## 3. What NL Health Services already has

| Initiative | Documented current state | Implications for proposal |
|---|---|---|
| DischargeHUB | 2024 pilot at Health Sciences Centre and St. Clare's; 17 sites as of March 31, 2026; 626 referrals in 2025, including 584 home transitions and 40 other placements. NLHS planned seven further sites. [S04, S08] | Build on the existing referral workflow, not a competing app. Verify reach, workflows, data and whether proposed functionality already exists. The two remaining referrals are not characterized by the cited report. |
| CorCare | Province-wide launch April 25, 2026; shared digital record and transition support. NLHS reported training over 20,000 staff/providers by May. [S09] | Potential source of authorized operational data; no claims of verified interoperability, access, or a specific API. Avoid adding parallel data entry. |
| Standard ALC criteria and discharge facilitator | Materials, checklist and facilitator role introduced. [S04] | Start with a baseline audit and coordinator-led workflow. Coding changes could confound trends. |
| Transitional and ALC units | NLHS reported new capacity in several sites, including 50 ALC and 20 transitional beds at Chancellor Park and 12 ALC beds in Central. [S04] | Capacity initiatives must be treated as concurrent interventions, not ignored when assessing AI. |
| Care Coordination Centre | NLHS reported development of a province-wide centre for transfers and access. [S04] | Align with governance and existing roadmap; validate actual current implementation. |

### The most decision-relevant recent local result

NLHS's 2025–26 performance report states that its target for shorter ALC stays was not achieved: the reported average rose from 27.1 days in March 2024 to 28.8 days in March 2026 (+1.7 days; +6.3%). [S04, p. 51]

This is a stronger project anchor than historic complaints or assuming no innovation exists. It indicates persistent system-wide difficulty despite multiple initiatives. It does **not** show that DischargeHUB failed, since no controlled comparison or adjustment for referral volume, care capacity, coding changes or case mix is provided. It predates the province-wide CorCare launch, so it cannot evaluate CorCare's impact.

## 4. Research evidence: can better planning or AI help?

The evidence distinguishes three effects: whether a model predicts well; whether staff use its output; and whether the workflow improves outcomes.

| Study | Design and reported finding | Decision implication and limitation |
|---|---|---|
| Cochrane discharge planning review (2022, S15) | 33 trials, 12,242 participants overall. In medical patients, pooled initial LOS difference −0.73 days (95% CI −1.33 to −0.12; 11 trials); readmission risk ratio 0.89 (95% CI 0.81–0.97; 17 trials). | Personalized planning is supported by moderate-certainty evidence. Not an AI effect or a measured NL ALC reduction. |
| Canadian ALC scoping review (2024, S14) | 35 papers describing varied patient populations, capacity constraints and consequences of delays. | Address structural barriers alongside logistics; no single pooled intervention effect. |
| Discharge prediction systematic review (2024, S17) | 101 papers on statistical and ML predictions of volume, timing and destination. | A conventional statistical baseline is warranted; prediction studies alone cannot establish operational benefit. |
| Nova Scotia ML study (2025, S16) | 362,497 historical records, 2015–22. Six-feature admission-only XGBoost/SMOTE model reported ROC AUC 0.94 in Table 4 (precision 0.71, F1 0.80). Three-feature version in Table 5 reported AUC 0.82 (recall 0.91). | Most directly relevant neighboring-province feasibility study; retrospective single-system/random split, diagnosis availability and temporal/generalization limits. Not evidence of fewer ALC days. |
| Discharge prediction implementation interviews (2023, S18) | 23 clinician interviews found limited uptake and identified transparency, onboarding and ongoing feedback needs. | The workflow and adoption matter as much as model performance. Qualitative single-implementation evidence. |
| Electronic discharge status tool (2021, S19) | Status assigned for about 85% of pilot patients; adjusted LOS was 3.7% lower but not statistically significant at 0.05 (p=0.06). | Digital visibility may help staff, but high usage is not proof of throughput improvements. Pre/post design. |
| Adelaide Score (2025, S20) | 2,968 admissions across 28-day intervention and prior-year control periods. Median LOS 2.9 vs 3.1 days, seven-day readmissions 5.0% vs 7.1%. | AI-assisted workflow shows promise, but historical comparison plus staffing/process changes prevents isolating AI effect; no transfer of effect or cost estimate to NL. |

The Nova Scotia study's abstract reports admission-only recall 0.91, while the full paper's six-feature Table 4 reports 0.93 and Table 5 reports 0.91 for three features. Quote the AUC and feature-specific table metrics explicitly instead of treating the abstract as a precise specification. AUC measures discrimination, not probability calibration, impact or accuracy of predicted days. Future models must test true feature availability at prediction time, use temporal validation, assess calibration and alert burden, and validate across zones. No patient-level dataset is available for this independent case study.

## 5. Strategic alternatives and proposed direction

**Hypothesis:** Given the existing tools and variation in capacity, focus on administrative barriers that are actionable before a patient is ready to leave. Treat long-term-care vacancies and available home support as constraints, not outputs that AI can create.

| Option | Concept | Potential value | Key dependency | Evidence assessment |
|---|---|---|---|---|
| A — Process first | Standard referral timing, daily review and clear ownership; optimize existing use of DischargeHUB | Low change burden; measurable reduction in late or incomplete coordination tasks | Staff and services available | Discharge planning evidence stronger than AI impact evidence |
| B — Rules and operational analytics | Status dashboard, overdue flags, counts of pending services, demand forecasting | Earlier visibility with transparent logic | Current data, reliable timestamps and workflow integration | Plausible; outcome effects uncertain |
| C — AI-assisted coordination | Compare predictive alerting or aggregate service-demand forecasting with option B; coordinators verify and act when feasible | Potential incremental lead time and planning value | Local validity, staff adoption, privacy, accessible community supply | Prediction feasible elsewhere; incremental NL benefit unverified |
| D — Capacity and workforce | Expand home, transitional, LTC and transport support where unmet | Addresses physical bottlenecks | Funding, staffing and time | Strong structural rationale; complementary rather than interchangeable |

Preferred approach: establish A as a baseline, test B as a transparent intervention and test C only if there is an unmet need and feasibility. Do not recommend procurement of a new AI platform before confirming existing functionality. Option D remains a parallel health-system decision. If B performs comparably to C or action capacity is unavailable, recommend simpler coordination or capacity investment instead.

### Consulting precedent (not proof)

Deloitte Canada described a Digital Teammate pilot with The Ottawa Hospital supporting campus information and pre-surgery questions. Its reported approach combined data integration, conversational tools and feedback. The engagement demonstrates relevance to hospital operations and patient experience, not an evaluated ALC prediction intervention. [S21] Use it to frame stakeholder adoption, bounded use cases and integration—not to borrow numerical benefits, claim affiliation or duplicate the product.

## 6. Data, pilot and risk plan

### Minimum authorized data to request for a real engagement

- Aggregate days and admissions by unit, case mix and zone; physical and staffed occupancy where relevant.
- De-identified linkage under approved governance: dates/times of readiness designation, referral creation, acknowledgement, service availability and completion, discharge or transfer, purpose of referral and documented delay reason.
- Staffing/availability of home, rehabilitation, transitional and LTC services; discharge destination and geography.
- Process performance, patient/caregiver feedback, adverse outcomes, staff time and economic cost categories.

No patient data is used or requested for this portfolio project. Interviews and audits would be proposed, not represented as done.

### Proposed evaluation

Start with a representative adult care unit or service where discharge staff can act on home support referrals; site choice requires current barrier and volume data. Central/Western are candidates for discovery, given historical and contemporary aggregate pressure, not automatic selection. Establish 8–12 weeks of baseline measurement (proposed planning period), audit delay reasons, map permissions and compare current workflow with a simple rules-based approach. If sufficient actionable cases remain, use a silent prospective evaluation of forecasts before staff-visible alerts.

Then use a supervised pilot with a concurrent comparator where feasible and prespecified adjustment for case mix, season, service supply, new beds, EHR/coding changes and time. No clinical readiness determination by model. Outcomes: ALC days per eligible episode and referral completion lead time; balancing measures include readmissions, patient experience, safety incidents, caregiver burden and disparities by geography/service needs. Avoid percentage-only success metrics: lower ALC share could be driven by a changing denominator or coding.

Define success thresholds and sample size after baseline and clinical review. Stop if data quality, safety, workload, equity or access conditions are inadequate. Measure incremental improvement over basic workflow, not just versus historical practice.

### Governance

For a real pilot, obtain institutional privacy/security review and confirm applicable PHIA requirements, proposed 2026 amendment status and any other relevant obligations before any data access. Keep data within approved systems, use least-privilege access, logging, documented retention, model versioning, human review and rollback. Involve patient partners, rural/remote communities and frontline discharge coordinators in design and evaluation. WHO's health-AI guidance supports human control, safety, transparency, accountability and equity. [S22, S23] This is a governance plan, not legal advice or a clinical protocol.

## 7. Handoff to quantitative modeling

Keep the historical ~104,000 annual ALC days as a distinct scale illustration. Define addressability, reduction among addressable delays, actual reach/adoption and community capacity constraints separately. For scenarios, multiply only the fraction of ALC days plausibly affected by process changes by the achieved relative reduction; include zero-impact and adverse operational scenarios. No published external AUC or LOS effect should become the NL effect size.

Report conditional bed-days released and average occupied-bed equivalents separately from cash savings. Use an implementation cost range and break-even analysis requiring avoidable marginal costs and the cost of added community supports. Do not multiply a standardized hospital-stay cost by bed-days. Available aggregate data cannot identify causal effects, the addressable fraction, service-specific costs or a verified financial return.

**Stage 2 conclusion:** Proceed with the quantitative scenario analysis, but keep the recommendation conditional. Strong sources justify investigating the problem; none establish the incremental effectiveness of a proposed AI enhancement in this province.
