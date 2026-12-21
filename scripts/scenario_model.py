"""Conditional ALC capacity and incremental AI financial scenario model."""
import json
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
INPUT_KEYS = ("addressable_share", "workflow_reach", "rules_effect",
              "incremental_ai_effect", "capacity_ceiling_share")


def load_assumptions(path=ROOT / "models/assumptions.json"):
    config = json.loads(Path(path).read_text())
    assert config["baseline_alc_days"] > 0
    for key, distribution in config["operational_ranges"].items():
        low, mode, high = (distribution[k] for k in ("low", "mode", "high"))
        assert low <= mode <= high and low < high, key
        assert low >= (-1 if key == "incremental_ai_effect" else 0) and high <= 1, key
    return config


def capacity_model(baseline, **params):
    """Evaluate both options against a common reached pool and capacity ceiling.

    Positive incremental days = AI + rules benefit less rules benefit.
    Negative incremental days = reduced benefit relative to rules alone.
    Outputs are scenario arithmetic, not a causal estimate.
    """
    if not np.isfinite(baseline) or baseline < 0:
        raise ValueError("Baseline must be finite and non-negative")
    for key in INPUT_KEYS:
        value = np.asarray(params[key], dtype=float)
        if not np.isfinite(value).all() or np.any(value > 1) or np.any(value < (-1 if key == "incremental_ai_effect" else 0)):
            raise ValueError(f"Invalid {key}")
    reached = baseline * params["addressable_share"] * params["workflow_reach"]
    rules_uncapped = reached * params["rules_effect"]
    combined_uncapped = np.clip(rules_uncapped + (reached - rules_uncapped) * params["incremental_ai_effect"], 0, reached)
    ceiling = baseline * params["capacity_ceiling_share"]
    rules = np.minimum(rules_uncapped, ceiling)
    combined = np.minimum(combined_uncapped, ceiling)
    increment = combined - rules
    return {
        "reached_addressable_days": reached,
        "capacity_ceiling_days": ceiling,
        "rules_uncapped_days": rules_uncapped,
        "combined_uncapped_days": combined_uncapped,
        "rules_released_days": rules,
        "combined_released_days": combined,
        "incremental_ai_days": increment,
        "incremental_ai_bed_equivalents": increment / 365,
    }


def deterministic(config):
    records = []
    for scenario in config["deterministic_scenarios"]:
        params = {key: scenario[key] for key in INPUT_KEYS}
        records.append({**scenario, **capacity_model(config["baseline_alc_days"], **params)})
    return pd.DataFrame(records)


def simulate(config):
    rng = np.random.default_rng(config["metadata"]["seed"])
    num = config["metadata"]["draws"]
    inputs = {key: rng.triangular(**{
        "left": dist["low"], "mode": dist["mode"], "right": dist["high"], "size": num
    }) for key, dist in config["operational_ranges"].items()}
    return pd.DataFrame({**inputs, **capacity_model(config["baseline_alc_days"], **inputs)})


def discounted_cash_flow(incremental_days, setup_cost, annual_cost, realization, unit_cash_cost,
                         community_cost, years, discount_rate):
    """Incremental AI vs rules-only steady-state cash analysis.

    Costs from added community support apply to positive incremental release.
    Negative incremental days conservatively receive no cash saving, rather than
    assuming reversal of prior cost savings or that community cost disappears.
    """
    values = np.asarray([setup_cost, annual_cost, unit_cash_cost, community_cost], dtype=float)
    if not np.isfinite(values).all() or np.any(values < 0):
        raise ValueError("Costs must be finite and non-negative")
    if not 0 <= realization <= 1 or not 0 <= discount_rate or not isinstance(years, int) or years < 1:
        raise ValueError("Invalid finance inputs")
    positive_days = np.maximum(np.asarray(incremental_days), 0)
    gross_cash = positive_days * realization * unit_cash_cost
    added_community = positive_days * community_cost
    operating_net = gross_cash - added_community - annual_cost
    pv_factor = sum((1 + discount_rate) ** -year for year in range(1, years + 1))
    npv = -setup_cost + operating_net * pv_factor
    required_after_community_per_day = np.divide(
        setup_cost / pv_factor + annual_cost, positive_days,
        out=np.full_like(positive_days, np.nan, dtype=float), where=positive_days > 0)
    required_gross_per_released_day = required_after_community_per_day + community_cost
    required_per_realized_day = (required_gross_per_released_day / realization
                                 if realization > 0 else np.full_like(positive_days, np.nan, dtype=float))
    return {
        "annual_gross_avoidable_cash_CAD": gross_cash,
        "annual_added_community_cost_CAD": added_community,
        "annual_net_operating_cash_CAD": operating_net,
        "year_one_net_cash_CAD": operating_net - setup_cost,
        "npv_CAD": npv,
        "break_even_net_cash_per_incremental_day_CAD": required_after_community_per_day,
        "break_even_gross_cash_per_released_day_CAD": required_gross_per_released_day,
        "break_even_avoidable_cost_per_realized_day_CAD": required_per_realized_day,
    }


def finance_kwargs(config):
    f = config["financial_reference"]
    return dict(setup_cost=f["incremental_ai_setup_cost"],
                annual_cost=f["incremental_ai_annual_cost"],
                realization=f["cash_realization_fraction"],
                unit_cash_cost=f["avoidable_cash_cost_per_realized_day"],
                community_cost=f["added_community_cost_per_incremental_day"],
                years=f["years"], discount_rate=f["discount_rate"])


def summarize_simulation(draws):
    columns = ["rules_released_days", "combined_released_days", "incremental_ai_days", "incremental_ai_bed_equivalents"]
    out = draws[columns].quantile([.05, .5, .95]).T
    out.columns = ["p05_assumption_draw", "median_assumption_draw", "p95_assumption_draw"]
    out["mean_assumption_draw"] = draws[columns].mean()
    return out


def sensitivity_curves(config):
    """One-at-a-time grid around reference, including possible interior extrema."""
    ref = next(x for x in config["deterministic_scenarios"] if x["name"] == "Reference illustration")
    base = {key: ref[key] for key in INPUT_KEYS}
    rows = []
    for key, dist in config["operational_ranges"].items():
        grid = np.unique(np.r_[np.linspace(dist["low"], dist["high"], 201), base[key]])
        result = capacity_model(config["baseline_alc_days"], **{**base, key: grid})["incremental_ai_days"]
        rows.extend(dict(parameter=key, input_value=value, incremental_ai_days=days)
                    for value, days in zip(grid, result))
    return pd.DataFrame(rows)


def range_sensitivity(config):
    """Report sampled extrema instead of assuming monotonic response."""
    curves = sensitivity_curves(config)
    ref = next(x for x in config["deterministic_scenarios"] if x["name"] == "Reference illustration")
    base = {key: ref[key] for key in INPUT_KEYS}
    base_result = float(capacity_model(config["baseline_alc_days"], **base)["incremental_ai_days"])
    rows = []
    for key, curve in curves.groupby("parameter", sort=False):
        dist = config["operational_ranges"][key]
        lowest = curve.loc[curve.incremental_ai_days.idxmin()]
        highest = curve.loc[curve.incremental_ai_days.idxmax()]
        rows.append(dict(parameter=key, low_input=dist["low"], high_input=dist["high"],
                         low_input_result_days=curve.iloc[0].incremental_ai_days,
                         high_input_result_days=curve.iloc[-1].incremental_ai_days,
                         min_grid_result_days=lowest.incremental_ai_days,
                         max_grid_result_days=highest.incremental_ai_days,
                         input_at_max_grid_result=highest.input_value,
                         reference_days=base_result, result_span_days=highest.incremental_ai_days-lowest.incremental_ai_days))
    return pd.DataFrame(rows).sort_values("result_span_days", ascending=False)


def financial_grid(config, days):
    f = finance_kwargs(config)
    rows = []
    for fraction in config["financial_sensitivity"]["cash_realization_fractions"]:
        for unit in config["financial_sensitivity"]["avoidable_cash_costs_per_realized_day"]:
            kwargs = {**f, "realization": fraction, "unit_cash_cost": unit,
                      "community_cost": config["financial_sensitivity"]["added_community_cost_per_day"]}
            out = discounted_cash_flow(days, **kwargs)
            rows.append(dict(cash_realization_fraction=fraction, unit_marginal_cash_cost_CAD=unit,
                             incremental_ai_days=days, npv_CAD=float(out["npv_CAD"])))
    return pd.DataFrame(rows)


def export_results(config, output=ROOT / "results"):
    output.mkdir(parents=True, exist_ok=True)
    scenarios = deterministic(config)
    draws = simulate(config)
    summary = summarize_simulation(draws)
    finance = scenarios[["name", "incremental_ai_days"]].copy()
    for key, value in discounted_cash_flow(scenarios.incremental_ai_days.to_numpy(), **finance_kwargs(config)).items():
        finance[key] = value
    ref = scenarios.loc[scenarios.name.eq("Reference illustration"), "incremental_ai_days"].iloc[0]
    grid = financial_grid(config, ref)
    sensitivity = range_sensitivity(config)
    scenarios.to_csv(output/"operational_scenarios.csv", index=False, float_format="%.6f")
    summary.to_csv(output/"simulation_summary.csv", float_format="%.6f")
    sensitivity.to_csv(output/"one_way_sensitivity.csv", index=False, float_format="%.6f")
    sensitivity_curves(config).to_csv(output/"one_way_sensitivity_curves.csv", index=False, float_format="%.6f")
    finance.to_csv(output/"incremental_financial_scenarios.csv", index=False, float_format="%.6f")
    grid.to_csv(output/"financial_sensitivity_grid.csv", index=False, float_format="%.6f")
    diagnostics = {
        "seed": config["metadata"]["seed"],
        "draws": len(draws),
        "share_of_assumption_draws_capacity_capped_combined": float((draws.combined_uncapped_days > draws.capacity_ceiling_days).mean()),
        "share_of_assumption_draws_zero_increment": float(np.isclose(draws.incremental_ai_days, 0).mean()),
        "share_of_assumption_draws_negative_increment": float((draws.incremental_ai_days < -1e-8).mean()),
        "interpretation": "Fractions of arbitrary assumption-space draws, not empirical probabilities."
    }
    (output/"simulation_diagnostics.json").write_text(json.dumps(diagnostics, indent=2)+"\n")
    return scenarios, draws, summary, sensitivity, finance, grid


if __name__ == "__main__":
    export_results(load_assumptions())
    print("Wrote operational scenarios, Monte Carlo summary, sensitivity and financial results.")
