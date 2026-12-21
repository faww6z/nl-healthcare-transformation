# Evidence for the executive deck

Draft claims for slides 2–5; verify final wording and footnotes against [source register](../research/sources.md).

| Slide | Proposed assertion-led headline | Visual / evidence |
|---|---|---|
| 2 — Executive summary | Test earlier discharge coordination before investing in new AI | Three facts: 23.2% province-wide ALC share (2025–26, S01); ALC LOS target missed (S04); current discharge and health record investments (S04, S09). Recommendation is conditional, not a measured intervention result. |
| 3 — Case for change | ALC pressure persists, with substantial variation by health zone | Five-year NL trend and horizontal bars of five zone shares (S01). Caption: descriptive profiles; CIHI cautions against direct performance comparison. Separate statistic: ~104,000 days in historical 2023–24 context release (S02); different vintage. |
| 4 — Diagnosis | Capacity constraints and coordination delays require different responses | Process diagram: admission/planning → clinical designation by care team → referral coordination → available destination/support → discharge. Potential administrative delays versus physical service constraints. March 2026 LTC queue: 160 of 489 in acute care (S05); do not equate LTC queue with all ALC. |
| 5 — Options | Improve existing workflows, then test incremental AI value | Compare process baseline, rule-based visibility and AI enhancement, with parallel capacity investment. DischargeHUB reached 17 sites as of March 2026 (S04); CorCare launched April 2026 (S09). Cochrane planning evidence (S15) and NS retrospective prediction research (S16) measure different outcomes. |

## Modeling-stage evidence (slides 7 and 8)

| Slide | Headline | Visual / evidence |
|---|---|---|
| 7 — Conditional operational impact | AI must outperform rules under the same downstream capacity constraints | [Scenario chart](../figures/03_operational_scenarios.png): reference additional 636 days, zero with saturated capacity, −239 with illustrative friction. [Assumption-draw histogram](../figures/04_incremental_ai_simulation.png): median 212 additional days across 50,000 illustrative draws, not an estimate of expected effect. |
| 8 — Financial business case | Incremental AI has a negative reference NPV under illustrative cost assumptions | [Financial sensitivity grid](../figures/06_financial_sensitivity.png): reference 3-year NPV −CAD 196,422; break-even avoided cash per incremental released day CAD 159.10. No local cost assumptions substantiated. |

## Design-stage evidence (slides 6, 9 and 10)

| Slide | Headline | Suggested visual and takeaway |
|---|---|---|
| 6 — Proposed solution | Use existing workflows first; test aggregate referral-demand forecasting only if there is an unmet need | [Concept architecture](../figures/07_solution_architecture.png). CorCare and DischargeHUB are existing investments (S08, S09, S25); candidate read-only flows require discovery. No individual predictions or write-back. |
| 9 — Responsible AI | Human oversight, data quality and actionability are go/no-go conditions | [Risk register](../design/risk-register.md): PHI exposure, false urgency, capacity constraints, bias, stale data, workload and integration overlap; propose privacy/security review and rollback (S22, S23, S27). |
| 10 — Implementation | Evaluate rules first and stage-gate AI through a proposed 24-week pilot | [Pilot timeline](../figures/08_pilot_roadmap.png). Approval/discovery, baseline, shadow test, supervised comparison, scale/refine/stop. Durations are planning assumptions, not commitments. |

No projected benefits presented as observed performance. The deck should show the independent case-study status and disclose that no local model or integrations were deployed.
