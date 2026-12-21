import sys
from pathlib import Path
import unittest
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"scripts"))
from scenario_model import capacity_model, discounted_cash_flow, deterministic, simulate, load_assumptions


class TestScenarioModel(unittest.TestCase):
    def setUp(self):
        self.params = dict(addressable_share=.15, workflow_reach=.6, rules_effect=.15,
                           incremental_ai_effect=.08, capacity_ceiling_share=.025)

    def test_reference_arithmetic(self):
        result = capacity_model(104000, **self.params)
        self.assertAlmostEqual(result["rules_released_days"], 1404)
        self.assertAlmostEqual(result["incremental_ai_days"], 636.48)
        self.assertAlmostEqual(result["combined_released_days"], 2040.48)

    def test_capacity_saturation(self):
        result = capacity_model(104000, **{**self.params, "capacity_ceiling_share": .005})
        self.assertAlmostEqual(result["rules_released_days"], 520)
        self.assertEqual(result["incremental_ai_days"], 0)

    def test_zero_effect_and_zero_reach(self):
        result = capacity_model(104000, **{**self.params, "incremental_ai_effect": 0})
        self.assertEqual(result["incremental_ai_days"], 0)
        result = capacity_model(104000, **{**self.params, "workflow_reach": 0})
        self.assertEqual(result["combined_released_days"], 0)

    def test_friction(self):
        result = capacity_model(104000, **{**self.params, "incremental_ai_effect": -.03})
        self.assertLess(result["incremental_ai_days"], 0)

    def test_simulation_reproducible_and_bounded(self):
        cfg = load_assumptions()
        a, b = simulate(cfg), simulate(cfg)
        np.testing.assert_array_equal(a.to_numpy(), b.to_numpy())
        self.assertTrue((a.combined_released_days <= a.reached_addressable_days+1e-8).all())
        self.assertTrue((a.combined_released_days <= a.capacity_ceiling_days+1e-8).all())
        self.assertTrue((a.combined_released_days >= 0).all())

    def test_break_even_identity(self):
        kw = dict(setup_cost=100000, annual_cost=50000, realization=.25, unit_cash_cost=200,
                  community_cost=25, years=3, discount_rate=.03)
        out = discounted_cash_flow(636.48, **kw)
        needed = float(out["break_even_avoidable_cost_per_realized_day_CAD"])
        breakeven = discounted_cash_flow(636.48, **{**kw, "unit_cash_cost": needed})
        self.assertAlmostEqual(float(breakeven["npv_CAD"]), 0)
        self.assertTrue(np.isnan(discounted_cash_flow(0, **kw)["break_even_gross_cash_per_released_day_CAD"]))
        self.assertTrue(np.isnan(discounted_cash_flow(636.48, **{**kw, "realization":0})["break_even_avoidable_cost_per_realized_day_CAD"]))
        self.assertLess(float(discounted_cash_flow(-10, **kw)["npv_CAD"]), 0)

    def test_input_validation(self):
        with self.assertRaises(ValueError):
            capacity_model(104000, **{**self.params, "workflow_reach": 1.5})

if __name__ == "__main__":
    unittest.main()
