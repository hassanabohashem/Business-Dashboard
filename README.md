# Business Performance Dashboard

Analyze revenue, profit and KPIs across regions, categories and segments with an interactive dashboard.

## Dataset
**Source (Kaggle):** https://www.kaggle.com/datasets/vivek468/superstore-dataset-final

Superstore retail orders: Order/Ship dates, Region, State, Category, Sub-Category, Segment, Sales, Quantity, Discount, Profit. Standard dataset for Power BI / Tableau / Streamlit dashboards.

A schema-accurate **sample dataset** is included in `data/` so the project runs immediately. To use the full real dataset:
```bash
pip install kaggle          # then add ~/.kaggle/kaggle.json
python data/download_data.py
```

## Model / Approach
No ML model. `analysis.py` computes KPIs and exports static charts; `app.py` is an interactive Streamlit dashboard.

## Project structure
```
06_business_dashboard/
├── data/
│   ├── superstore.csv
│   └── download_data.py
├── src/
│   ├── analysis.py
│   ├── app.py
├── models/          # trained model artifacts
├── outputs/         # plots, KPIs, reports
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup
```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## How to run
1. Compute KPIs + export static charts
   ```bash
   python src/analysis.py
   ```
2. Launch the interactive dashboard
   ```bash
   streamlit run src/app.py
   ```

### Power BI option
The original project was built in Power BI. To recreate it there, load `data/superstore.csv` into Power BI Desktop and build KPI cards (Total Sales, Profit, Margin), a Sales-by-Region map, a Sales/Profit-by-Category bar chart, and a Discount-vs-Profit scatter. The Streamlit `app.py` reproduces these visuals in Python.

## Notes
- Code is organized as importable modules under `src/` with a single responsibility each.
- Trained artifacts are written to `models/`; plots and reports to `outputs/`.
- The included sample data is synthetic and only meant to make the pipeline runnable end-to-end; metrics on the real Kaggle data will differ.
