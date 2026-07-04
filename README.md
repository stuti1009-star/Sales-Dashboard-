# 📊 Sales & Revenue Analysis Dashboard

A fully interactive, browser-based sales analytics dashboard built with vanilla HTML, CSS, and JavaScript — no server or build step required.

![Dashboard Preview](https://img.shields.io/badge/Status-Live-00d4aa?style=flat-square) ![HTML](https://img.shields.io/badge/HTML5-orange?style=flat-square) ![CSS](https://img.shields.io/badge/CSS3-blue?style=flat-square) ![JS](https://img.shields.io/badge/JavaScript-yellow?style=flat-square) ![Chart.js](https://img.shields.io/badge/Chart.js-4.4-pink?style=flat-square)

---

## ✨ Features

| Feature | Details |
|---|---|
| **KPI Cards** | Total Revenue, Total Orders, Avg. Order Value, Top Product |
| **Revenue Trend** | Toggle between Line and Bar chart, per-month view |
| **Category Breakdown** | Doughnut chart by product category |
| **Top 5 Products** | Horizontal bar chart by revenue |
| **Profit vs Revenue** | Monthly side-by-side comparison |
| **Data Table** | Searchable, sortable, paginated (12 rows/page) |
| **CSV Import** | Upload your own `.csv` file — auto-detects columns |
| **CSV Export** | Download filtered data as CSV |
| **Filters** | Filter by Quarter (Q1–Q4) and Category |
| **Sample Data** | 56 rows across 4 quarters, 4 regions, 6 products |

---

## 🚀 Getting Started

### Option 1 — Open directly (no install needed)
```bash
git clone https://github.com/YOUR_USERNAME/sales-dashboard.git
cd sales-dashboard
# Just open index.html in your browser
open index.html          # macOS
start index.html         # Windows
xdg-open index.html      # Linux
```

### Option 2 — Live server (recommended for development)
```bash
# Using Python
python -m http.server 8080

# Or using Node.js
npx serve .
```
Then visit `http://localhost:8080`

---

## 📂 Project Structure

```
sales-dashboard/
├── index.html          # Main entry point
├── css/
│   └── style.css       # All styling (dark theme, responsive)
├── js/
│   └── dashboard.js    # Charts, filters, table, import/export logic
├── data/
│   └── sample.js       # Built-in sample dataset (56 rows)
└── README.md
```

---

## 📁 CSV Import Format

Upload any `.csv` file — the dashboard auto-detects column names. Supported column aliases:

| Dashboard Field | Accepted CSV Column Names |
|---|---|
| Month | `month`, `Month`, `date`, `Date`, `period` |
| Product | `product`, `Product`, `item`, `name` |
| Category | `category`, `Category`, `type`, `segment` |
| Region | `region`, `Region`, `area`, `location` |
| Orders | `orders`, `Orders`, `quantity`, `units` |
| Revenue | `revenue`, `Revenue`, `sales`, `amount` |
| Profit | `profit`, `Profit`, `margin` |

**Example CSV:**
```csv
month,product,category,region,orders,revenue,profit
Jan,Widget A,Software,North,120,60000,24000
Feb,Widget B,Hardware,South,85,42500,16000
```

---

## 🛠 Tech Stack

- **Chart.js 4.4** — All charts (line, bar, doughnut)
- **PapaParse 5.4** — CSV parsing
- **Vanilla JS** — No frameworks, no build step
- **CSS Variables** — Full dark theme, responsive layout

---

## 📸 Screenshots

> Load the sample data by clicking **"Load Sample"** to see all charts populated.

---

## 📝 License

MIT — free to use, modify, and distribute.
