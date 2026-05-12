import pandas as pd
import numpy as np


RATE_SCENARIOS = {
    "base": {"rate_shift_bps": 0, "deposit_runoff_pct": 0.0},
    "rate_up_100": {"rate_shift_bps": 100, "deposit_runoff_pct": -0.03},
    "rate_up_200": {"rate_shift_bps": 200, "deposit_runoff_pct": -0.07},
    "rate_down_100": {"rate_shift_bps": -100, "deposit_runoff_pct": 0.02},
    "stress": {"rate_shift_bps": 300, "deposit_runoff_pct": -0.15},
}

NIM_SENSITIVITY_PER_100BPS = 0.0015  # 15bps NIM impact per 100bps rate move


def apply_scenario(base_forecast: pd.DataFrame, scenario_name: str) -> pd.DataFrame:
    scenario = RATE_SCENARIOS[scenario_name]
    df = base_forecast.copy()
    rate_shift = scenario["rate_shift_bps"]
    deposit_runoff = scenario["deposit_runoff_pct"]

    df["deposits_bn"] = df["deposits_bn"] * (1 + deposit_runoff)
    nim_delta = (rate_shift / 100) * NIM_SENSITIVITY_PER_100BPS * 100
    df["nim_pct"] = df["nim_pct"] + nim_delta

    earning_assets = df["loans_bn"] + df["securities_bn"]
    df["nii_mm"] = earning_assets * (df["nim_pct"] / 100) / 4 * 1000

    return df


def run_all_scenarios(base_forecast: pd.DataFrame) -> dict:
    return {
        name: apply_scenario(base_forecast, name)
        for name in RATE_SCENARIOS
    }
