from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).parent / "data" / "retail_sales.csv"

def load_data(path=DATA_PATH):
    df = pd.read_csv(path)
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    for col in ["city", "customer_segment"]:
        df[col] = df[col].fillna("Unknown")
    return df.drop_duplicates(subset="order_id")

def calculate_kpis(df):
    return {
        "total_revenue": round(df["revenue"].sum(), 2),
        "total_profit": round(df["profit"].sum(), 2),
        "total_orders": int(df["order_id"].nunique()),
        "unique_customers": int(df["customer_id"].nunique()),
        "average_order_value": round(df["revenue"].sum()/max(df["order_id"].nunique(),1), 2),
    }

def monthly_sales(df):
    return df.set_index("order_date").resample("MS")["revenue"].sum().rename("revenue").reset_index()

def category_performance(df):
    return df.groupby("category",as_index=False).agg(
        revenue=("revenue","sum"),profit=("profit","sum"),orders=("order_id","nunique")
    ).sort_values("revenue",ascending=False)

def top_products(df,limit=10):
    return df.groupby("product",as_index=False).agg(
        revenue=("revenue","sum"),quantity=("quantity","sum")
    ).sort_values("revenue",ascending=False).head(limit)

if __name__ == "__main__":
    data=load_data()
    print("PROJECT KPI SUMMARY")
    for key,value in calculate_kpis(data).items(): print(f"{key}: {value}")
    print("\nCATEGORY PERFORMANCE")
    print(category_performance(data).to_string(index=False))
