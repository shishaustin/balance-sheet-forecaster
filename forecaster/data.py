import numpy as np
import pandas as pd
from datetime import date


def generate_bank_balance_sheet(
    n_quarters: int = 20,
    seed: int = 42,
    balance_sheet_size_bn: float = 50.0,
) -> pd.DataFrame:
    """Generate a realistic synthetic bank balance sheet time series."""
    rng = np.random.default_rng(seed)
    quarters = pd.date_range(
        end=date.today().replace(day=1),
        periods=n_quarters,
        freq="QS",
    )

    # Deposits: slow growth with rate-sensitive runoff pattern
    deposit_trend = np.linspace(0.55, 0.62, n_quarters) * balance_sheet_size_bn
    deposit_noise = rng.normal(0, 0.4, n_quarters).cumsum()
    deposits = deposit_trend + deposit_noise

    # Loans: grow with economic cycle
    loan_trend = np.linspace(0.38, 0.48, n_quarters) * balance_sheet_size_bn
    loan_noise = rng.normal(0, 0.25, n_quarters).cumsum()
    loans = np.clip(loan_trend + loan_noise, 0.3 * balance_sheet_size_bn, None)

    # Securities: buffer asset — inversely correlated with loan demand
    securities = balance_sheet_size_bn * 0.25 - (loans - loans.mean()) * 0.3
    securities = np.clip(securities, 0.1 * balance_sheet_size_bn, None)

    # Net interest margin: rate-sensitive
    base_nim = 0.025
    rate_effect = np.linspace(0, 0.008, n_quarters)
    nim_noise = rng.normal(0, 0.001, n_quarters)
    nim = base_nim + rate_effect + nim_noise

    # Net interest income
    avg_earning_assets = (loans + securities)
    nii = avg_earning_assets * nim / 4  # quarterly

    return pd.DataFrame(
        {
            "deposits_bn": deposits,
            "loans_bn": loans,
            "securities_bn": securities,
            "total_assets_bn": deposits * 1.08,
            "nim_pct": nim * 100,
            "nii_mm": nii * 1000,
        },
        index=quarters,
    )
