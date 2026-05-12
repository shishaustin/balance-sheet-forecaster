#!/usr/bin/env python3
"""
balance-sheet-forecaster demo
Generates a synthetic bank balance sheet, runs ARIMA forecasts,
applies rate scenarios, and outputs a summary + chart.
"""
import warnings
warnings.filterwarnings("ignore")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import pandas as pd

from forecaster import generate_bank_balance_sheet, forecast_all, run_all_scenarios

print("=" * 60)
print("  Balance Sheet Forecaster — Demo")
print("=" * 60)

# Generate historical data
print("\n[1] Generating synthetic bank balance sheet (20 quarters)...")
hist = generate_bank_balance_sheet(n_quarters=20, balance_sheet_size_bn=50.0)
print(f"    Period: {hist.index[0].date()} to {hist.index[-1].date()}")
print(f"    Latest deposits: ${hist['deposits_bn'].iloc[-1]:.1f}B")
print(f"    Latest loans:    ${hist['loans_bn'].iloc[-1]:.1f}B")
print(f"    Latest NIM:      {hist['nim_pct'].iloc[-1]:.2f}%")
print(f"    Latest NII:      ${hist['nii_mm'].iloc[-1]:.0f}M (quarterly)")

# Forecast
print("\n[2] Running ARIMA(1,1,1) forecasts — 4 quarters ahead...")
fcast = forecast_all(hist, n_periods=4)
print(f"    Forecast deposits Q4: ${fcast['deposits_bn'].iloc[-1]:.1f}B")
print(f"    Forecast NII Q4:      ${fcast['nii_mm'].iloc[-1]:.0f}M")

# Scenarios
print("\n[3] Applying rate scenarios...")
scenarios = run_all_scenarios(fcast)
print(f"    {'Scenario':<18} {'Deposits Q4':>14} {'NIM Q4':>10} {'NII Q4':>12}")
print(f"    {'-'*58}")
for name, df in scenarios.items():
    print(f"    {name:<18} ${df['deposits_bn'].iloc[-1]:>11.1f}B  "
          f"{df['nim_pct'].iloc[-1]:>7.2f}%  ${df['nii_mm'].iloc[-1]:>9.0f}M")

# Plot
print("\n[4] Generating chart...")
fig, axes = plt.subplots(2, 2, figsize=(12, 8))
fig.suptitle("Bank Balance Sheet Forecast — Scenario Analysis", fontsize=14, fontweight="bold")

colors = {"base": "#2563eb", "rate_up_100": "#16a34a", "rate_up_200": "#15803d",
          "rate_down_100": "#dc2626", "stress": "#7c3aed"}

def plot_metric(ax, metric, ylabel, title):
    ax.plot(hist.index, hist[metric], color="black", linewidth=2, label="Historical")
    ax.axvline(x=hist.index[-1], color="gray", linestyle="--", linewidth=0.8)
    for name, df in scenarios.items():
        combined = pd.concat([hist[[metric]].tail(1), df[[metric]]])
        ax.plot(combined.index, combined[metric], linewidth=1.5,
                linestyle="--", label=name, color=colors[name], alpha=0.8)
    ax.set_title(title)
    ax.set_ylabel(ylabel)
    ax.yaxis.set_major_formatter(mticker.FormatStrFormatter("%.1f"))
    ax.grid(axis="y", alpha=0.3)
    ax.legend(fontsize=7)

plot_metric(axes[0, 0], "deposits_bn", "$B", "Deposits")
plot_metric(axes[0, 1], "loans_bn", "$B", "Loans")
plot_metric(axes[1, 0], "nim_pct", "%", "Net Interest Margin")
plot_metric(axes[1, 1], "nii_mm", "$M", "Net Interest Income (Quarterly)")

plt.tight_layout()
output_path = "balance_sheet_forecast.png"
plt.savefig(output_path, dpi=150, bbox_inches="tight")
print(f"    Chart saved to: {output_path}")

print("\n[Done] Balance sheet forecast complete.")
print("=" * 60)
