# balance-sheet-forecaster

A Python toolkit for bank balance sheet forecasting. Generates time-series forecasts using ARIMA models, applies interest rate stress scenarios, and produces a scenario comparison dashboard.

Useful for treasury analysts, FP&A teams, and anyone studying how banks manage interest rate risk on their balance sheets.

> **Disclaimer:** For educational and research purposes only. All data is synthetic. See [DISCLAIMER.md](DISCLAIMER.md).

---

## What it does

- Generates a realistic synthetic bank balance sheet (deposits, loans, securities, NIM, NII)
- Runs ARIMA(1,1,1) forecasts 4 quarters ahead
- Applies 5 rate scenarios: base, +100bps, +200bps, -100bps, severe stress
- Outputs a scenario comparison table and a 4-panel chart

**Example output:**

```
Scenario              Deposits Q4     NIM Q4       NII Q4
----------------------------------------------------------
base               $       30.7B     3.33%  $      309M
rate_up_100        $       29.8B     3.48%  $      323M
rate_up_200        $       28.5B     3.63%  $      336M
rate_down_100      $       31.3B     3.18%  $      295M
stress             $       26.1B     3.78%  $      350M
```

![Balance sheet scenario chart](balance_sheet_forecast.png)

---

## Quickstart

```bash
git clone https://github.com/shishaustin/balance-sheet-forecaster.git
cd balance-sheet-forecaster
python -m venv .venv && source .venv/bin/activate
pip install pandas numpy statsmodels scikit-learn matplotlib
python demo.py
```

---

## Modules

| Module | What it does |
|--------|-------------|
| `forecaster/data.py` | Synthetic balance sheet generator (configurable size, seed) |
| `forecaster/models.py` | ARIMA and Ridge regression forecasters |
| `forecaster/scenarios.py` | Rate scenario definitions and application logic |

---

## Customise

Pass your own balance sheet size and tweak the scenario assumptions in `forecaster/scenarios.py`:

```python
from forecaster import generate_bank_balance_sheet, forecast_all, run_all_scenarios

hist = generate_bank_balance_sheet(n_quarters=20, balance_sheet_size_bn=400.0)
fcast = forecast_all(hist, n_periods=4)
scenarios = run_all_scenarios(fcast)
```

---

## Stack

Python 3.9+ · pandas · numpy · statsmodels · scikit-learn · matplotlib

---

## License

MIT — see [LICENSE](LICENSE). See [DISCLAIMER.md](DISCLAIMER.md) for full terms.
