# Retail Sales & Customer Insights

An end-to-end Data Science portfolio project exploring retail transactions, cleaning data, calculating business KPIs, analyzing customer and product performance, and presenting results in an interactive Streamlit dashboard.

## Features
- 1,200 synthetic retail transactions from 2024–2025
- Data cleaning and duplicate handling with Pandas
- Revenue, profit, order, customer and average-order-value KPIs
- Monthly, category, product, city and customer-segment analysis
- Six SQL business-analysis queries
- Interactive dashboard with date, city and category filters
- Download filtered records as CSV

## Tech Stack
Python, Pandas, NumPy, SQL (SQLite-compatible), Streamlit, Plotly.

## Project Structure
```text
retail-sales-customer-insights/
├── app.py
├── analysis.py
├── sql_queries.sql
├── requirements.txt
├── README.md
└── data/
    └── retail_sales.csv
```

## Run Locally
Install Python 3.10+ and run:

```bash
pip install -r requirements.txt
streamlit run app.py
```

The dashboard normally opens at `http://localhost:8501`.

To print KPI summaries in the terminal:

```bash
python analysis.py
```

## SQL
Import `data/retail_sales.csv` into a SQL table named `retail_sales`, then run `sql_queries.sql`. The date formatting query uses SQLite syntax.

## Dataset Note
The included dataset is synthetic and intended for learning and portfolio demonstration. It does not contain real customer or company records.

## Future Improvements
- Customer cohort and repeat-purchase analysis
- Customer lifetime value estimates
- Time-series forecasting after validating assumptions
- Public dashboard deployment

## Author
Preet Pipaliya  
GitHub: [17Preet](https://github.com/17Preet)
