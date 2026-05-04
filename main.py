import streamlit as st
import os
import pandas as pd

# 1. Modular Imports (Ensure these files exist in your /src folder)
try:
    from src.data_gen import generate_synthetic_data
    from src.processor import ExpenseProcessor
    from src.visualizer import plot_category_pie, plot_monthly_trend
except ImportError as e:
    st.error(f"Import Error: Make sure your 'src' folder contains __init__.py and the correct .py files. Details: {e}")
    st.stop()

# 2. Data Integrity Guard
if not os.path.exists('data'):
    os.makedirs('data')

FILE_PATH = 'data/expenses.csv'

# Check if file is missing OR empty (0 bytes)
if not os.path.exists(FILE_PATH) or os.path.getsize(FILE_PATH) == 0:
    # If the file is missing/broken, create it fresh
    generate_synthetic_data()

# 3. Load Data through Processor
try:
    processor = ExpenseProcessor(FILE_PATH)
except Exception as e:
    st.error(f"Failed to process data: {e}")
    st.stop()

# 4. Streamlit UI Layout
st.set_page_config(page_title="Personal Finance Pro", layout="wide")

st.title("📊 Personal Expense Analytics Dashboard")
st.markdown("---")

# Sidebar Actions
st.sidebar.header("Control Panel")
if st.sidebar.button("🔄 Regenerate Data"):
    generate_synthetic_data()
    st.rerun()

# 5. Dashboard Metrics (KPIs)
kpis = processor.get_kpis()
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Expenses", f"₹{kpis['total_spend']:,.2f}")
c2.metric("Avg Transaction", f"₹{kpis['avg_spend']:,.2f}")
c3.metric("Highest Spend", f"₹{kpis['max_spend']:,.2f}")
c4.metric("Top Category", kpis['top_category'])

# 6. Visualizations
st.markdown("### Spending Insights")
col_left, col_right = st.columns(2)

with col_left:
    st.pyplot(plot_category_pie(processor.df))

with col_right:
    st.pyplot(plot_monthly_trend(processor.df))

# 7. Data Table
st.markdown("### 📝 Recent Transactions")
st.dataframe(processor.df.sort_values(by='Date', ascending=False).head(20), use_container_width=True)

st.sidebar.markdown("---")
st.sidebar.info("This project acts as proof of work for Python & Data Analysis skills.")