# 📊 Data Cleaning & Reporting Automation

Automate data cleaning and reporting workflows using Python. This project takes a messy, real-world-style dataset — with missing values, duplicate rows, and inconsistent formatting — and turns it into a clean dataset plus an automated HTML report with visual summaries.

## Key Features

- **Automated cleaning pipeline** (Python/pandas): strips whitespace, standardizes text casing, parses mixed date formats, removes duplicates, and imputes missing values using sensible per-column strategies (median for numeric, mode for categorical).
- **Handles messy real-world issues**: missing values, duplicate rows, inconsistent categorical labels (`"south"` vs `"SOUTH"` vs `"South "`), mixed date formats (`YYYY-MM-DD`, `DD/MM/YYYY`, `DD-Mon-YYYY`, etc.), and non-numeric junk in numeric columns.
- **Automated reporting**: generates a self-contained HTML report (`outputs/report.html`) with summary statistics and a full cleaning log.
- **Visual summaries**: bar charts comparing missing values and row counts before/after cleaning, distribution histograms, and a revenue-by-category breakdown — all generated automatically with matplotlib.
- **Reusable & configurable**: the `DataCleaner` and `ReportGenerator` classes work on any tabular CSV/Excel dataset, not just the bundled sample.
- **Notebook included**: `notebooks/exploration.ipynb` walks through the same pipeline step-by-step for exploration and teaching purposes.

## Expected Outcome

Understand data preprocessing, automation, and reporting efficiency: how to take raw, unreliable data and turn it into something trustworthy and presentable with a repeatable, auditable pipeline.

## Project Structure

```
data-cleaning-reporting-automation/
├── data/
│   └── raw_sales_data.csv          # Sample messy dataset (auto-generated)
├── src/
│   ├── data_cleaner.py             # DataCleaner class: the cleaning pipeline
│   ├── report_generator.py         # ReportGenerator class: HTML report + charts
│   └── main.py                     # CLI entry point tying it all together
├── notebooks/
│   └── exploration.ipynb           # Step-by-step walkthrough notebook
├── outputs/                        # Generated cleaned data, charts, and report.html
├── generate_sample_data.py         # Script that generates the messy sample dataset
├── requirements.txt
└── README.md
```

## Getting Started

### 1. Clone and install dependencies

```bash
git clone <your-repo-url>
cd data-cleaning-reporting-automation
pip install -r requirements.txt
```

### 2. Run the pipeline on the sample dataset

```bash
python src/main.py --input data/raw_sales_data.csv --output outputs/
```

This will:
1. Load the raw dataset from `data/raw_sales_data.csv`
2. Clean it (see the cleaning log printed to the console)
3. Save the cleaned dataset to `outputs/cleaned_sales_data.csv`
4. Generate `outputs/report.html` with charts and summary statistics

Open `outputs/report.html` in any browser to view the results.

### 3. Run it on your own data

```bash
python src/main.py --input path/to/your_file.csv --output outputs/
```

You may need to adjust the column names passed into `cleaner.run(...)` inside `src/main.py` to match your dataset's schema (date columns, numeric columns, text/categorical columns).

### 4. Explore interactively (optional)

```bash
jupyter notebook notebooks/exploration.ipynb
```

## How the Cleaning Pipeline Works

The `DataCleaner` class (`src/data_cleaner.py`) applies these steps in order:

1. **Strip whitespace** from all text columns and column headers.
2. **Standardize text casing** in categorical columns (e.g. Region, Category, SalesRep) so `"south"`, `"SOUTH"`, and `"South "` all become `"South"`.
3. **Coerce numeric columns** to proper numeric types, turning invalid entries into `NaN` for cleanup.
4. **Parse dates** from mixed formats into a single consistent datetime format.
5. **Remove duplicate rows** (exact duplicates, or based on a subset of key columns).
6. **Handle missing values automatically**:
   - Numeric columns → filled with the column median
   - Categorical columns → filled with the column mode
   - Rows that are still more than 50% empty after imputation are dropped
7. **Recompute derived columns** (e.g. `Revenue = Quantity × UnitPrice`) to guarantee internal consistency after cleaning.

Every action is logged in plain English (`cleaner.log`) so the whole process is auditable — this log is what powers the "Cleaning Actions Performed" section of the generated report.

## Automated Reporting

The `ReportGenerator` class (`src/report_generator.py`) produces:

- **`outputs/report.html`** — a self-contained report with:
  - Summary stat cards (rows before/after, missing values before/after)
  - The full cleaning log
  - Embedded charts
  - A full descriptive-statistics table of the cleaned data
- **`outputs/row_count_comparison.png`** — raw vs. cleaned row counts
- **`outputs/missing_values_comparison.png`** — missing values per column, before vs. after
- **`outputs/numeric_distributions.png`** — histograms of each numeric column
- **`outputs/revenue_by_category.png`** — total revenue broken down by category

## Extending to Excel / Power BI

This project is built around Python + pandas, but the same workflow maps directly onto other tools mentioned in the brief:

- **Excel**: the cleaned CSV (`outputs/cleaned_sales_data.csv`) can be opened directly in Excel, or the cleaning logic can be reimplemented with Power Query (Get & Transform) using the same steps: trim, standardize case, parse dates, remove duplicates, fill/impute missing values.
- **Power BI**: import `outputs/cleaned_sales_data.csv` as a data source and use Power Query's built-in transformations for cleaning; the charts in `outputs/report.html` can be recreated as Power BI visuals (bar charts, histograms) on top of the same cleaned dataset.

## Sample Dataset

`data/raw_sales_data.csv` is a synthetic sales dataset generated by `generate_sample_data.py`, intentionally seeded with:
- ~5% duplicate rows
- Missing values scattered across `Region`, `Category`, `Quantity`, `UnitPrice`, and `Revenue`
- Inconsistent text casing and whitespace in categorical fields
- Four different date formats mixed within the same column

Regenerate it (with a different random seed, or after editing the generator) with:

```bash
python generate_sample_data.py
```

## License

MIT — see [LICENSE](LICENSE).
