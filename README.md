# Reimagining Hospital Patient Flow in Newfoundland and Labrador

Independent consulting case study | Fawwaz Ibrahim | December 2026

**Research question:** How could AI-assisted discharge coordination reduce avoidable hospital discharge delays in Newfoundland and Labrador, and under what conditions would an intervention justify its cost?

**Status:** Research, conditional scenario modeling, proposed architecture, pilot design and executive presentation completed. This is not a commissioned engagement. No affiliation with NL Health Services or Deloitte is implied. No patient-level data or clinical decision-making is involved.

## Executive presentation

**[View the 12-slide case study (PDF)](presentation/executive_recommendation.pdf)** · [Download the editable PowerPoint with speaker notes](presentation/executive_recommendation.pptx)

The presentation summarizes the local evidence, proposed approach, illustrative operational and financial cases, risk controls and a stage-gated pilot roadmap.

## Start here

1. [Project brief](research/project-brief.md) — review the scope and acceptance criteria.
2. [Research and problem diagnosis](research/problem-diagnosis.md) — evidence, root causes, options and pilot direction.
3. [Research questions and evidence tracker](research/literature-review.md) — test the problem and competing hypotheses.
4. [Source register](research/sources.md) — verify data definitions and retrieve the latest releases.
5. [Analysis notebooks](notebooks/) — provincial benchmarking, exploratory scenario simulation and financial evaluation.
6. [Quantitative analysis and financial framework](research/quantitative-analysis.md) — scenario comparisons, Monte Carlo, sensitivity and incremental break-even.
7. [Solution architecture and options](design/solution-architecture.md) — rules first, optional aggregate forecast.
8. [Risk register](design/risk-register.md) — governance and proposed controls.
9. [Implementation roadmap](design/implementation-roadmap.md) — stage gates and outcome evaluation.
10. [Executive presentation (PDF)](presentation/executive_recommendation.pdf) — 10 executive slides and two appendices. See the [editable PowerPoint](presentation/executive_recommendation.pptx) for speaker notes and source citations.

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
- [x] Develop conditional scenario model, execute 50,000 assumption draws and test sensitivity
- [x] Develop illustrative incremental financial model and break-even analysis
- [ ] Validate intervention assumptions and costs (requires real engagement data)
- [x] Document conceptual solution architecture, pilot roadmap and risk register
- [x] Complete executive presentation

## Reproduce model and charts

```sh
python scripts/scenario_model.py
python scripts/generate_figures.py
python scripts/generate_design_figures.py
python -m unittest discover -s tests -v
```

The model compares rules-only improvements against rules plus AI. [Results](results/) and [charts](figures/) are committed; all intervention effects and cost inputs are illustrative.

## Data and ethics

Only public aggregate sources and explicitly labeled scenarios. Do not upload personal health information. A clinical team retains all decisions on discharge readiness; predictive tools would only support administrative coordination.
