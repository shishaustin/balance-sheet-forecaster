import numpy as np
import pandas as pd
from statsmodels.tsa.arima.model import ARIMA
from sklearn.linear_model import Ridge
import warnings
warnings.filterwarnings("ignore")


def forecast_arima(series: pd.Series, n_periods: int = 4) -> pd.Series:
    """Fit ARIMA(1,1,1) and forecast n_periods ahead."""
    model = ARIMA(series, order=(1, 1, 1))
    fit = model.fit()
    forecast = fit.forecast(steps=n_periods)
    future_index = pd.date_range(
        start=series.index[-1] + pd.offsets.QuarterBegin(1),
        periods=n_periods,
        freq="QS",
    )
    return pd.Series(forecast.values, index=future_index)


def forecast_trend_regression(series: pd.Series, n_periods: int = 4) -> pd.Series:
    """Fit a Ridge regression on time trend + lagged value and forecast."""
    X = np.column_stack([
        np.arange(len(series)),
        series.shift(1).fillna(method="bfill"),
        series.shift(2).fillna(method="bfill"),
    ])
    y = series.values
    model = Ridge(alpha=1.0)
    model.fit(X[2:], y[2:])

    forecasts = []
    history = list(series.values)
    for i in range(n_periods):
        t = len(series) + i
        x_new = np.array([[t, history[-1], history[-2]]])
        pred = model.predict(x_new)[0]
        forecasts.append(pred)
        history.append(pred)

    future_index = pd.date_range(
        start=series.index[-1] + pd.offsets.QuarterBegin(1),
        periods=n_periods,
        freq="QS",
    )
    return pd.Series(forecasts, index=future_index)


def forecast_all(df: pd.DataFrame, n_periods: int = 4) -> pd.DataFrame:
    """Forecast all columns using ARIMA. Returns a forecast DataFrame."""
    results = {}
    for col in df.columns:
        results[col] = forecast_arima(df[col], n_periods)
    return pd.DataFrame(results)
