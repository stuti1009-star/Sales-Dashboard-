# Predictive Analytics Using Historical Data

Build a predictive model to forecast future trends from historical time-series data.

This project walks through a complete, runnable predictive-analytics pipeline:
cleaning historical data, engineering features, training both a **regression**
model and a **time-series** model, evaluating accuracy, and visualizing
predictions — including a 30-day future forecast.

## Key Features

- Regression modeling (Linear Regression & Random Forest) using time-based and lag features
- Time-series forecasting with a from-scratch, dependency-light **Holt-Winters (triple exponential smoothing)** model that captures trend + weekly seasonality
- Data cleaning & preprocessing: deduplication, missing-value interpolation, feature engineering (lags, rolling means, calendar features)
- Model evaluation with MAE, RMSE, and R²
- Visualizations: actual vs. predicted charts, model comparison bar chart, and a future forecast with confidence intervals

## Expected Outcome

Hands-on practice with predictive modeling, trend analysis, and data-driven
forecasting — the same workflow used for sales forecasting, demand planning,
and other business time-series problems.

## Project Structure

```
predictive-analytics-project/
├── data/
│   └── historical_data.csv       # Synthetic daily time-series (auto-generated on first run)
├── src/
│   ├── generate_data.py          # Synthetic data generator (trend + seasonality + noise)
│   ├── preprocessing.py          # Cleaning, feature engineering, train/test split
│   ├── regression_model.py       # Linear Regression & Random Forest models
│   ├── timeseries_model.py       # Custom Holt-Winters forecaster
│   └── visualize.py              # Plotting helpers (saved to outputs/)
├── outputs/                      # Generated charts (created after running main.py)
├── main.py                       # End-to-end pipeline entry point
├── requirements.txt
└── README.md
```

## Getting Started

### 1. Clone and set up

```bash
git clone https://github.com/<your-username>/predictive-analytics-project.git
cd predictive-analytics-project
python3 -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Run the pipeline

```bash
python main.py
```

This will:
1. Generate a synthetic historical dataset (if `data/historical_data.csv` doesn't already exist)
2. Clean the data and engineer features
3. Train Linear Regression, Random Forest, and Holt-Winters models
4. Print an evaluation table (MAE / RMSE / R²) to the console
5. Save all charts to `outputs/`

### 3. Use your own data

Replace `data/historical_data.csv` with your own dataset. It just needs two columns:

| date       | value |
|------------|-------|
| 2024-01-01 | 102.3 |
| 2024-01-02 | 98.7  |

Then re-run `python main.py`.

## Sample Output

**Model comparison (MAE / RMSE):**

![Model comparison](outputs/model_comparison.png)

**30-day future forecast:**

![Future forecast](outputs/future_forecast.png)

## Models Used

| Model | Type | Notes |
|---|---|---|
| Linear Regression | Regression | Baseline using time index, calendar, and lag features |
| Random Forest | Regression | Captures non-linear patterns in the same features |
| Holt-Winters | Time-series | Additive trend + weekly seasonality, implemented from scratch with numpy/pandas |

## Tech Stack

- Python 3.9+
- pandas, numpy
- scikit-learn (regression models & metrics)
- matplotlib (visualization)

## License

MIT — feel free to use this as a template for your own forecasting projects.
