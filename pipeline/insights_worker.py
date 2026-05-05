import time
import pandas as pd
from sqlalchemy import create_engine, text
from config import DB_URL

# Create DB connection
engine = create_engine(DB_URL)

# Refresh interval (seconds)
REFRESH_SECONDS = 30


def update_insights():
    print("Fetching sales data...")

    # Read sales table
    df = pd.read_sql("SELECT * FROM sales", engine)

    if df.empty:
        print("No sales data found.")
        return

    print("Calculating insights...")

    # Compute metrics
    total_revenue = df["revenue"].sum()
    total_orders = df["order_id"].nunique()
    top_product = df.groupby("product")["revenue"].sum().idxmax()
    top_category = df.groupby("category")["revenue"].sum().idxmax()
    avg_order_value = total_revenue / total_orders

    # Convert values to safe types (IMPORTANT FIX)
    insights = [
        {
            "metric_name": "total_revenue",
            "metric_value": str(round(float(total_revenue), 2))
        },
        {
            "metric_name": "total_orders",
            "metric_value": str(int(total_orders))
        },
        {
            "metric_name": "top_product",
            "metric_value": str(top_product)
        },
        {
            "metric_name": "top_category",
            "metric_value": str(top_category)
        },
        {
            "metric_name": "average_order_value",
            "metric_value": str(round(float(avg_order_value), 2))
        }
    ]

    print("Updating insights table...")

    # Write to DB
    with engine.begin() as conn:
        # Clear old insights
        conn.execute(text("DELETE FROM sales_insights"))

        # Insert new insights
        conn.execute(
            text("""
                INSERT INTO sales_insights 
                (metric_name, metric_value, last_updated)
                VALUES 
                (:metric_name, :metric_value, NOW())
            """),
            insights
        )

    print("Insights updated successfully.\n")


def run_worker():
    print("Insight worker started...\n")

    while True:
        try:
            update_insights()
        except Exception as e:
            print("Error occurred:", e)

        print(f"Waiting {REFRESH_SECONDS} seconds...\n")
        time.sleep(REFRESH_SECONDS)


if __name__ == "__main__":
    run_worker()