# Reimagining Hospital Patient Flow in Newfoundland and Labrador

Independent consulting case study | Fawwaz Ibrahim | December 2026

**Research question:** How could AI-assisted discharge coordination reduce avoidable hospital discharge delays in Newfoundland and Labrador, and under what conditions would an intervention justify its cost?

**Status:** Research and problem diagnosis completed (public-source review); scenario modeling next, not a commissioned engagement. No affiliation with NL Health Services or Deloitte is implied. No patient-level data or clinical decision-making is involved.

## Start here

1. [Project brief](research/project-brief.md) — review the scope and acceptance criteria.
2. [Research and problem diagnosis](research/problem-diagnosis.md) — evidence, root causes, options and pilot direction.
3. [Research questions and evidence tracker](research/literature-review.md) — test the problem and competing hypotheses.
4. [Source register](research/sources.md) — verify data definitions and retrieve the latest releases.
5. [Analysis notebooks](notebooks/) — provincial benchmarking, exploratory scenario simulation and financial evaluation.
6. [Presentation outline](presentation/outline.md) — proposed ten-slide executive deck.

## Run locally

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
jupyter lab
```

Open the notebooks in numerical order. The scenario notebooks use illustrative assumptions only; they are not validated forecasts or estimates of realized savings. The refreshed indicator dataset includes five years to 2025–26 and five NL health zones. The historical CIHI context figures are a separate release and should not be joined to the new series.

## Deliverables and milestones

- [x] Draft project brief, research register and starter notebooks
- [x] Verify benchmark and collect recent public data
- [x] Investigate public evidence on existing workflows and alternatives to AI
- [ ] Confirm local process and integration details in a hypothetical pilot (not available in portfolio study)
- [ ] Validate assumptions and run sensitivity analysis
- [ ] Complete business case, risk register and executive presentation

## Data and ethics

Only public aggregate sources and explicitly labeled scenarios. Do not upload personal health information. A clinical team retains all decisions on discharge readiness; predictive tools would only support administrative coordination.
