# Reimagining Hospital Patient Flow in Newfoundland and Labrador

Independent consulting case study | Fawwaz Ibrahim | December 2026

**Research question:** How could AI-assisted discharge coordination reduce avoidable hospital discharge delays in Newfoundland and Labrador, and under what conditions would an intervention justify its cost?

**Status:** Draft scope for review, not a commissioned engagement. No affiliation with NL Health Services or Deloitte is implied. No patient-level data or clinical decision-making is involved.

## Start here

1. [Project brief](research/project-brief.md) — review the scope and acceptance criteria.
2. [Research questions and evidence tracker](research/literature-review.md) — test the problem and competing hypotheses.
3. [Source register](research/sources.md) — verify data definitions and retrieve the latest releases.
4. [Analysis notebooks](notebooks/) — provincial benchmarking, exploratory scenario simulation and financial evaluation.
5. [Presentation outline](presentation/outline.md) — proposed ten-slide executive deck.

## Run locally

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
jupyter lab
```

Open the notebooks in numerical order. The scenario notebooks use illustrative assumptions only; they are not validated forecasts or estimates of realized savings. The initial benchmark records historical reported ALC percentages, not the latest available data.

## Deliverables and milestones

- [x] Draft project brief, research register and starter notebooks
- [ ] Verify benchmark and collect recent public data
- [ ] Investigate existing workflows and alternatives to AI
- [ ] Validate assumptions and run sensitivity analysis
- [ ] Complete business case, risk register and executive presentation

## Data and ethics

Only public aggregate sources and explicitly labeled scenarios. Do not upload personal health information. A clinical team retains all decisions on discharge readiness; predictive tools would only support administrative coordination.
