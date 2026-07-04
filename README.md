# 🛍️ Customer Segmentation Project

> Segment customers based on behaviour and demographics using KMeans clustering (scikit-learn).

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.3%2B-orange)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 📌 Project Overview

This project segments customers into distinct groups using **unsupervised machine learning (KMeans)**. Insights from segmentation help businesses tailor marketing strategies, improve retention, and personalise offers.

**Key capabilities:**
- Automated optimal cluster detection (Elbow + Silhouette methods)
- Interactive Jupyter Notebook for full EDA → modelling → visualisation
- Standalone Python script for quick pipeline execution
- Rich visual outputs saved to `outputs/`

---

## 📁 Project Structure

```
customer-segmentation/
├── data/
│   └── customers.csv              # Generated dataset (500 customers)
├── notebooks/
│   └── Customer_Segmentation_Analysis.ipynb   # Full interactive notebook
├── src/
│   ├── generate_data.py           # Synthetic data generator
│   └── segmentation.py            # Full ML pipeline
├── outputs/                       # Auto-created: charts + CSVs
├── docs/
│   └── project_report.md          # Detailed write-up
├── requirements.txt
└── README.md
```

---

## 🚀 Quick Start

### 1. Clone & install dependencies
```bash
git clone https://github.com/<your-username>/customer-segmentation.git
cd customer-segmentation
pip install -r requirements.txt
```

### 2. Generate the dataset
```bash
python src/generate_data.py
```

### 3. Run the full segmentation pipeline
```bash
python src/segmentation.py
```

### 4. Or explore interactively
```bash
jupyter notebook notebooks/Customer_Segmentation_Analysis.ipynb
```

---

## 📊 Features Used

| Feature | Description |
|---|---|
| `age` | Customer age |
| `annual_income` | Yearly income ($) |
| `annual_spending` | Yearly spending ($) |
| `visit_frequency` | Store/site visits per year |
| `online_purchases` | Online orders per year |
| `loyalty_years` | Years as a customer |

---

## 🔍 Methodology

1. **Data Generation** — Synthetic dataset with realistic distributions
2. **Preprocessing** — StandardScaler normalisation
3. **Optimal k** — Elbow method (inertia) + Silhouette score
4. **KMeans Clustering** — `sklearn.cluster.KMeans`
5. **PCA** — 2D projection for visual inspection
6. **Segment Profiling** — Mean feature values per cluster
7. **Export** — Segmented CSV + summary table

---

## 📈 Output Visualisations

| File | Description |
|---|---|
| `outputs/optimal_k.png` | Elbow + Silhouette curves |
| `outputs/pca_clusters.png` | 2D PCA scatter plot |
| `outputs/income_vs_spending.png` | Spending pattern by segment |
| `outputs/feature_comparison.png` | Normalised feature bar chart |
| `outputs/segment_distribution.png` | Pie chart of segment sizes |
| `outputs/customers_segmented.csv` | Full dataset with segment labels |
| `outputs/segment_summary.csv` | Mean stats per segment |

---

## 🧑‍💼 Segment Profiles (Example)

| Segment | Income | Spending | Visits | Loyalty |
|---|---|---|---|---|
| Loyal High-Spenders | High | High | Frequent | Long |
| Budget Shoppers | Low | Low | Occasional | Short |
| Young Explorers | Medium | Medium | Frequent | Short |
| Occasional Buyers | Medium | Low | Rare | Medium |

---

## 🛠️ Tech Stack

- **Python 3.9+**
- **scikit-learn** — KMeans, PCA, StandardScaler, silhouette_score
- **pandas / numpy** — Data manipulation
- **matplotlib / seaborn** — Visualisation
- **Jupyter Notebook** — Interactive analysis

---

## 📄 License

MIT — free to use, modify, and distribute.
