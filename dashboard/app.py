# Fix import path (IMPORTANT)
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

# Imports
import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
from config import DB_URL

# DB connection
engine = create_engine(DB_URL)

# Page config
st.set_page_config(
    page_title="Live Data Insights Dashboard",
    layout="wide"
)

# Title
st.title("📊 Live Automated Data Insights Dashboard")
st.write("Real-time insights powered by automated data pipeline")

# Load data
try:
    insights = pd.read_sql("SELECT * FROM sales_insights ORDER BY id", engine)
    sales = pd.read_sql("SELECT * FROM sales", engine)
except Exception as e:
    st.error(f"Database connection error: {e}")
    st.stop()

# ---------------------------
# KPIs Section
# ---------------------------
st.subheader("📈 Key Business Metrics")

if insights.empty:
    st.warning("No insights available yet. Make sure the insight worker is running.")
else:
    insight_dict = dict(zip(insights["metric_name"], insights["metric_value"]))

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Revenue", f"${insight_dict.get('total_revenue', 'N/A')}")
    col2.metric("Total Orders", insight_dict.get("total_orders", "N/A"))
    col3.metric("Avg Order Value", f"${insight_dict.get('average_order_value', 'N/A')}")

    col4, col5 = st.columns(2)

    col4.metric("Top Product", insight_dict.get("top_product", "N/A"))
    col5.metric("Top Category", insight_dict.get("top_category", "N/A"))

    st.markdown("---")

    st.subheader("📋 Insights Table")
    st.dataframe(insights, use_container_width=True)

# ---------------------------
# Sales Data Section
# ---------------------------
st.subheader("📦 Sales Data")
st.dataframe(sales, use_container_width=True)

# ---------------------------
# Charts Section
# ---------------------------
if not sales.empty:
    st.markdown("---")
    st.subheader("📊 Visualizations")

    col1, col2 = st.columns(2)

    with col1:
        st.write("Revenue by Category")
        category_revenue = sales.groupby("category")["revenue"].sum()
        st.bar_chart(category_revenue)

    with col2:
        st.write("Revenue by Product")
        product_revenue = sales.groupby("product")["revenue"].sum()
        st.bar_chart(product_revenue)

# Footer
st.markdown("---")
st.caption("Automated Data Pipeline | Real-Time Insights | Built with Streamlit")