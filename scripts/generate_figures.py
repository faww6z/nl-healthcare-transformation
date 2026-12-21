"""Create reproducible presentation-ready charts (data in results/)."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, PercentFormatter
from scenario_model import ROOT, load_assumptions, export_results

OUT = ROOT / "figures"
OUT.mkdir(exist_ok=True)
GREEN = "#247B4C"
DARK = "#162B30"
GRAY = "#94A3A8"
AMBER = "#C47733"
plt.rcParams.update({
    "font.size": 11, "axes.titlesize": 13, "axes.labelsize": 10,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.edgecolor": "#BCC8C8", "text.color": DARK, "axes.labelcolor": DARK,
    "xtick.color": DARK, "ytick.color": DARK, "figure.facecolor": "white"
})


def finish(fig, filename, source):
    fig.text(.03, .025, source, fontsize=8, color="#516368", va="bottom", wrap=True)
    fig.tight_layout(rect=(0.025,.09,.98,.98))
    fig.savefig(OUT / filename, dpi=180, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def generate():
    data = pd.read_csv(ROOT / "data/processed/alc_indicator_province_nl_zones.csv")
    nl = data[data.jurisdiction.eq("Newfoundland and Labrador")].sort_values("fiscal_year")
    zones = data[data.reporting_level.eq("Health region") & data.fiscal_year.eq("2025–2026")].sort_values("alc_percent")
    fig, ax = plt.subplots(figsize=(8.0,4.0))
    ax.plot(nl.fiscal_year, nl.alc_percent, color=GREEN, marker="o", lw=2.5)
    for i, y in enumerate(nl.alc_percent):
        ax.annotate(f"{y:.1f}%", (i,y), xytext=(0,10), textcoords="offset points", ha="center")
    ax.set(ylim=(0,30), ylabel="ALC patient-days (%)", title="NL's reported ALC share remains at 23.2%")
    ax.grid(axis="y", alpha=.20)
    finish(fig, "01_nl_alc_trend.png", "Source: CIHI ALC indicator workbook, August 2026; five fiscal years. Descriptive only.")

    fig, ax = plt.subplots(figsize=(8.0,4.4))
    labels = zones.jurisdiction.str.replace(" Zone (N.L.)", "", regex=False)
    bars = ax.barh(labels, zones.alc_percent, color=GREEN)
    ax.bar_label(bars, labels=[f"{v:.1f}%" for v in zones.alc_percent], padding=5)
    ax.set(xlim=(0,45), xlabel="ALC patient-days (%)", title="ALC share varies substantially across NL health zones")
    ax.grid(axis="x", alpha=.2)
    finish(fig, "02_nl_zone_profiles.png", "Source: CIHI, 2025–26. Differences in services and case mix limit direct performance comparison.")

    scenarios, draws, summary, sensitivity, finance, grid = export_results(load_assumptions())
    fig, ax = plt.subplots(figsize=(9,5.5))
    y = np.arange(len(scenarios))
    ax.barh(y-.17, scenarios.rules_released_days, height=.32, color=GRAY, label="Rules/workflow")
    ax.barh(y+.17, scenarios.combined_released_days, height=.32, color=GREEN, label="Rules + AI")
    ax.set_yticks(y, labels=scenarios.name)
    ax.invert_yaxis()
    ax.set(xlabel="Conditional annual bed-days released", title="Capacity constraints can erase AI's incremental benefit")
    ax.xaxis.set_major_formatter(FuncFormatter(lambda x,_: f"{x:,.0f}"))
    ax.legend(loc="upper center", bbox_to_anchor=(.5,-.14), ncol=2, frameon=False)
    ax.grid(axis="x",alpha=.2)
    finish(fig, "03_operational_scenarios.png", "Model: illustrative inputs; historical ~104,000 ALC days (2023–24). Not measured reductions or a forecast.")

    fig, ax = plt.subplots(figsize=(8.2,4.3))
    inc = draws.incremental_ai_days
    ax.hist(inc, bins=70, color=GREEN, alpha=.85)
    med = float(inc.median())
    ax.axvline(med, color=DARK, linestyle="--", label=f"Median assumption draw: {med:,.0f} days")
    ax.axvline(0, color=AMBER, lw=1.6, label="No incremental benefit")
    ax.set(xlabel="Additional bed-days released by AI vs rules", ylabel="Number of assumption draws",
           title="50,000 illustrative Monte Carlo draws include zero and negative outcomes")
    ax.legend(frameon=False, loc="upper right", fontsize=9)
    finish(fig,"04_incremental_ai_simulation.png","Independent triangular assumption ranges; not a probability forecast or confidence interval.")

    fig, ax = plt.subplots(figsize=(8.5,4.6))
    sorted_data = sensitivity.sort_values("result_span_days")
    label_map = {"addressable_share":"Addressable share","workflow_reach":"Workflow reach","rules_effect":"Rules effect",
                 "incremental_ai_effect":"Incremental AI effect","capacity_ceiling_share":"Capacity ceiling"}
    lo = sorted_data.min_grid_result_days
    hi = sorted_data.max_grid_result_days
    ref = float(sorted_data.reference_days.iloc[0])
    ax.barh(sorted_data.parameter.map(label_map), hi-lo, left=lo, color=GREEN, alpha=.82)
    ax.axvline(ref,color=DARK,linestyle="--",label=f"Reference: {ref:,.0f} days")
    ax.axvline(0,color=AMBER,lw=1)
    ax.set(xlabel="Additional annual bed-days vs rules",title="One-way sensitivity: incremental effect and capacity matter")
    ax.legend(frameon=False,loc="lower right")
    finish(fig,"05_one_way_sensitivity.png","All other inputs held at reference levels; ranges are arbitrary, with interior grid extrema retained.")

    table=grid.pivot(index="cash_realization_fraction",columns="unit_marginal_cash_cost_CAD",values="npv_CAD")/1000
    fig,ax=plt.subplots(figsize=(7.7,4.9))
    limit=max(abs(table.to_numpy().min()),abs(table.to_numpy().max()))
    im=ax.imshow(table.to_numpy(), cmap="RdYlGn", vmin=-limit, vmax=limit, aspect="auto")
    for i in range(len(table.index)):
        for j in range(len(table.columns)):
            v=table.iloc[i,j]
            ax.text(j,i,f"${v:,.0f}k",ha="center",va="center",fontsize=10,
                    color="white" if abs(v)/limit>.65 else DARK)
    ax.set_xticks(range(len(table.columns)), labels=[f"${x:,.0f}" for x in table.columns])
    ax.set_yticks(range(len(table.index)), labels=[f"{x:.0%}" for x in table.index])
    ax.set(xlabel="Avoidable cash cost per realized day (CAD)", ylabel="Cash realization fraction",
           title="3-year incremental AI NPV depends on realizable cost savings")
    fig.colorbar(im,ax=ax,label="NPV (CAD thousands)")
    finish(fig,"06_financial_sensitivity.png","Illustrative 636 incremental days/year; $100k setup, $50k/year, $25 community cost/day, 3% discount.")

if __name__=="__main__":
    generate()
