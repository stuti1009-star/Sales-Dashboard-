"""
main.py
-------
End-to-end pipeline:
1. Generate/load historical data
2. Clean + preprocess + feature engineer
3. Train regression models (Linear Regression, Random Forest)
4. Train a time-series model (SARIMA)
5. Evaluate all models on the held-out test set
6. Visualize actual vs predicted, model comparison, and a future forecast
7. Print a summary report to the console
"""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent / "src"))

import pandas as pd
from generate_data import generate_historical_data
from preprocessing import load_data, clean_data, engineer_features, train_test_split_timeseries
from regression_model import (
    train_linear_regression,
    train_random_forest,
    predict,
    evaluate,
)
from timeseries_model import train_holt_winters, forecast
from visualize import plot_actual_vs_predicted, plot_forecast, plot_model_comparison

DATA_PATH = Path(__file__).resolve().parent / "data" / "historical_data.csv"


def main():
    print("=" * 60)
    print("PREDICTIVE ANALYTICS PIPELINE")
    print("=" * 60)

    # 1. Data
    if not DATA_PATH.exists():
        print("\n[1/6] No dataset found, generating synthetic historical data...")
        df_raw = generate_historical_data()
        DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
        df_raw.to_csv(DATA_PATH, index=False)
    else:
        print("\n[1/6] Loading existing dataset...")
        df_raw = load_data(DATA_PATH)
    print(f"      -> {len(df_raw)} rows from {df_raw['date'].min().date()} to {df_raw['date'].max().date()}")

    # 2. Clean + feature engineer
    print("\n[2/6] Cleaning and preprocessing...")
    df_clean = clean_data(df_raw)
    df_features = engineer_features(df_clean)
    train_df, test_df = train_test_split_timeseries(df_features, test_size=0.2)
    print(f"      -> Train: {len(train_df)} rows | Test: {len(test_df)} rows")

    # 3. Train regression models
    print("\n[3/6] Training regression models (Linear Regression, Random Forest)...")
    lr_model = train_linear_regression(train_df)
    rf_model = train_random_forest(train_df)

    lr_preds = predict(lr_model, test_df)
    rf_preds = predict(rf_model, test_df)

    # 4. Train Holt-Winters on the raw (non-featured) series
    print("\n[4/6] Training Holt-Winters time-series model...")
    raw_series = df_clean.set_index("date")["value"]
    ts_horizon = 30  # evaluate on a realistic short-term forecast horizon
    ts_train, ts_test = raw_series.iloc[:-ts_horizon], raw_series.iloc[-ts_horizon:]
    hw_fitted = train_holt_winters(ts_train)
    hw_preds, hw_lower, hw_upper = forecast(hw_fitted, steps=len(ts_test))

    # 5. Evaluate
    print("\n[5/6] Evaluating models on held-out test set...")
    results = {
        "Linear Regression": evaluate(test_df["value"], lr_preds),
        "Random Forest": evaluate(test_df["value"], rf_preds),
        "Holt-Winters": evaluate(ts_test.values, hw_preds),
    }

    print("\n      Model Performance:")
    print(f"      {'Model':<20}{'MAE':>10}{'RMSE':>10}{'R2':>10}")
    for name, m in results.items():
        print(f"      {name:<20}{m['MAE']:>10.3f}{m['RMSE']:>10.3f}{m['R2']:>10.3f}")

    # 6. Visualize
    print("\n[6/6] Generating visualizations in outputs/ ...")
    plot_actual_vs_predicted(
        test_df["date"], test_df["value"], rf_preds,
        "Random Forest: Actual vs Predicted", "rf_actual_vs_predicted.png"
    )
    plot_actual_vs_predicted(
        test_df["date"], test_df["value"], lr_preds,
        "Linear Regression: Actual vs Predicted", "lr_actual_vs_predicted.png"
    )
    plot_actual_vs_predicted(
        ts_test.index, ts_test.values, hw_preds,
        "Holt-Winters: Actual vs Predicted", "hw_actual_vs_predicted.png"
    )
    plot_model_comparison(results, "model_comparison.png")

    # Future forecast (30 days beyond the full dataset) using Holt-Winters on all data
    print("      -> Producing 30-day future forecast...")
    full_model = train_holt_winters(raw_series)
    future_preds, future_lower, future_upper = forecast(full_model, steps=30)
    future_dates = pd.date_range(
        start=raw_series.index[-1] + pd.Timedelta(days=1), periods=30, freq="D"
    )
    plot_forecast(
        raw_series.index[-90:], raw_series.values[-90:],
        future_dates, future_preds,
        future_lower, future_upper,
        "30-Day Future Forecast (Holt-Winters)", "future_forecast.png"
    )

    print("\nDone! Check the outputs/ folder for all charts.")
    print("=" * 60)


if __name__ == "__main__":
    main()
