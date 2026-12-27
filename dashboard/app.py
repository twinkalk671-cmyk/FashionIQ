
import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np
import sys
from pathlib import Path
from sklearn.linear_model import LinearRegression

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from models.revenue_forecast import predict_revenue, evaluate_model
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import r2_score
def evaluate_model(monthly_sales):

    revenue = monthly_sales["Purchase Amount (USD)"].values

    if len(revenue) < 6:
        return None

    X = np.arange(len(revenue)).reshape(-1, 1)
    y = revenue

    # 80% training and 20% testing
    split = min(int(len(X) * 0.8), len(X) - 2)

    X_train = X[:split]
    X_test = X[split:]

    y_train = y[:split]
    y_test = y[split:]

    model = LinearRegression()
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    mae = mean_absolute_error(y_test, predictions)
    rmse = np.sqrt(mean_squared_error(y_test, predictions))
    r2 = r2_score(y_test, predictions)

    return mae, rmse, r2

# Configure dashboard
st.set_page_config(
    page_title="FashionIQ",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom KPI card styling
st.markdown("""
<style>
[data-testid="stMetric"] {
    background-color: #1C2733;
    border: 1px solid #D4AF37;
    border-radius: 12px;
    padding: 12px;
}

[data-testid="stMetricLabel"] {
    color: #D4AF37;
}

[data-testid="stMetricValue"] {
    color: #F5F5F5;
    font-size: 22px;
}
</style>
""", unsafe_allow_html=True)
# Load cleaned datasets

sales_df = pd.read_csv("data/cleaned_sales.csv")
rating_df = pd.read_csv("data/cleaned_ratings.csv")
sales_df["Date Purchase"] = pd.to_datetime(
    sales_df["Date Purchase"],
    format="ISO8601"
)

# Dashboard Filters
st.sidebar.header("Dashboard Filters")
# Date range filter
min_date = sales_df["Date Purchase"].min().date()
max_date = sales_df["Date Purchase"].max().date()

date_range = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)
payment_filter = st.sidebar.multiselect(
    "Select Payment Method",
    options=sales_df["Payment Method"].unique(),
    default=sales_df["Payment Method"].unique()
)

product_filter = st.sidebar.multiselect(
    "Select Products",
    options=sales_df["Item Purchased"].unique(),
    default=sales_df["Item Purchased"].unique()
)

# Apply filters before calculations
sales_df = sales_df[
    sales_df["Payment Method"].isin(payment_filter)
    & sales_df["Item Purchased"].isin(product_filter)
].copy()
# Apply date range filter
if len(date_range) == 2:
    start_date, end_date = date_range

    sales_df = sales_df[
        sales_df["Date Purchase"].dt.date.between(
            start_date, end_date
        )
    ]

# Dashboard heading

st.markdown("""
<h1 style="color:#D4AF37; font-size:48px;
letter-spacing:3px; margin-bottom:0;">
FashionIQ
</h1>
<p style="color:#94A3B8; font-size:16px;
letter-spacing:2px;">
FASHION RETAIL INTELLIGENCE & ANALYTICS
</p>
""", unsafe_allow_html=True)

st.divider()

# Handle empty filter results
if sales_df.empty:
    st.warning("No data available for selected filters.")
    st.stop()

# Calculate KPIs
total_transactions=len(sales_df) 
total_revenue = sales_df["Purchase Amount (USD)"].sum()
average_purchase = sales_df["Purchase Amount (USD)"].mean()
average_rating = sales_df["Review Rating"].mean()

# Display KPI cards
col1, col2, col3, col4= st.columns(4)

col1.metric("Recorded Revenue", f"${total_revenue:,.2f}")
col2.metric("Average Purchase", f"${average_purchase:,.2f}")
col3.metric("Average Rating", f"{average_rating:.2f}")
col4.metric("Total Transactions", f"{total_transactions:,}")
# Product revenue analysis
product_revenue = sales_df.groupby(
    "Item Purchased"
)["Purchase Amount (USD)"].sum().reset_index()

# Top 10 products
top_products = product_revenue.sort_values(
    "Purchase Amount (USD)",
    ascending=False
).head(10)

# Interactive bar chart
# Professional dashboard grid
chart_col1, chart_col2 = st.columns(2)
chart_col3, chart_col4 = st.columns(2)
fig = px.bar(
    top_products,
    x="Item Purchased",
    y="Purchase Amount (USD)",
    title="Top 10 Products by Revenue",
    color="Purchase Amount (USD)",
    color_continuous_scale=["#756021", "#D4AF37", "#F5E6A3"]
)
fig.update_coloraxes(showscale=False)
fig.update_layout(
    plot_bgcolor="#101820",
    paper_bgcolor="#101820",
    font_color="#F5F5F5",
    title_font_color="#D4AF37"
)
chart_col1.plotly_chart(fig, key="product_revenue")

# Monthly Revenue Trend

monthly_sales = sales_df.groupby(
    sales_df["Date Purchase"].dt.to_period("M")
)["Purchase Amount (USD)"].sum().reset_index()

monthly_sales["Date Purchase"] = monthly_sales[
    "Date Purchase"
].astype(str)
fig = px.line(
    monthly_sales,
    x="Date Purchase",
    y="Purchase Amount (USD)",
    title="Monthly Revenue Trend",
    markers=True
)

fig.update_traces(
    line=dict(color="#D4AF37", width=3),
    mode="lines+markers",
    marker=dict(size=8)
)

fig.update_layout(
    plot_bgcolor="#101820",
    paper_bgcolor="#101820",
    font_color="#F5F5F5",
    title_font_color="#D4AF37"
)

fig.update_layout(
    paper_bgcolor="#101820",
    font_color="#F5F5F5",
    title_font_color="#D4AF37",
    showlegend=True
)
chart_col2.plotly_chart(fig, key="monthly_revenue")


# Payment Method Analysis
chart_col3.subheader("Payment Method Analysis")
payment_data = sales_df["Payment Method"].value_counts().reset_index()
payment_data.columns = ["Payment Method", "Count"]

fig_pie = px.pie(
    payment_data,
    names="Payment Method",
    values="Count",
    hole=0.55,
    color_discrete_sequence=[
        "#D4AF37",
        "#F5E6A3",
        "#94752B",
        "#64748B",
        "#CBD5E1"
    ]
)

fig_pie.update_traces(
    textinfo="percent",
    marker=dict(
        line=dict(color="#101820", width=3)
    )
)

fig_pie.update_layout(
    paper_bgcolor="#101820",
    font_color="#F5F5F5",
    title_font_color="#D4AF37"
)

chart_col3.plotly_chart(fig_pie, key="payment_method")


# Customer Rating Distribution
chart_col4.subheader("Customer Rating Distribution")

fig_hist = px.histogram(
    sales_df,
    x="Review Rating",
    nbins=10,
    color_discrete_sequence=["#D4AF37"]
)
fig_hist.update_layout(bargap=0.05)

fig_hist.update_layout(
    plot_bgcolor="#101820",
    paper_bgcolor="#101820",
    font_color="#F5F5F5",
    title_font_color="#D4AF37"
)

chart_col4.plotly_chart(fig_hist, key="customer_rating")

# Automated Business Insights

best_product = top_products.iloc[0]["Item Purchased"]

best_product_revenue = top_products.iloc[0]["Purchase Amount (USD)"]

preferred_payment = sales_df["Payment Method"].mode().iloc[0]

best_month=monthly_sales.loc[
     monthly_sales["Purchase Amount (USD)"].idxmax(),
    "Date Purchase"
]
revenue_contribution = (
    best_product_revenue / total_revenue * 100
    if total_revenue != 0 else 0
)
st.info(
    f"{best_product} contributes "
    f"{revenue_contribution:.2f}% of total revenue."
)

st.progress(
    min(1.0, max(0.0, revenue_contribution / 100))
)
revenue_contribution = (
    best_product_revenue / total_revenue * 100
    if total_revenue != 0 else 0
)

# Display business insights
st.divider()
st.subheader("Business Insights")

st.success(
    f"Highest revenue-generating product: {best_product} "
    f"(${best_product_revenue:,.2f})"
)

st.info(f"Most used payment method: {preferred_payment}")

st.info(f"Highest revenue month: {best_month}")

if average_rating < 3:
    st.warning("Customer satisfaction needs improvement.")
else:
    st.success("Average customer rating is at least 3.")

# Customer Satisfaction Analysis

ratings = sales_df["Review Rating"].dropna()

satisfied_percentage = (
    (ratings >= 4).mean() * 100
)

dissatisfied_percentage = (
    (ratings < 3).mean() * 100
)

st.subheader("Customer Satisfaction Analysis")

sat_col1, sat_col2 = st.columns(2)

sat_col1.metric(
    "Satisfied Customers (%)",
    f"{satisfied_percentage:.2f}%"
)

sat_col2.metric(
    "Dissatisfied Customers (%)",
    f"{dissatisfied_percentage:.2f}%"
)

# Monthly Revenue Growth Analysis

growth_data = monthly_sales.copy()

growth_data["Growth (%)"] = (
    growth_data["Purchase Amount (USD)"]
    .pct_change() * 100
)

st.subheader("Monthly Revenue Growth")

fig_growth = px.bar(
    growth_data,
    x="Date Purchase",
    y="Growth (%)",
    color_discrete_sequence=["#D4AF37"]
)

fig_growth.update_layout(
    plot_bgcolor="#101820",
    paper_bgcolor="#101820",
    font_color="#F5F5F5"
)

fig_growth.add_hline(y=0, line_color="#94A3B8")

st.plotly_chart(fig_growth, key="revenue_growth")

# Predictive Revenue Analytics

st.divider()
st.subheader("Revenue Forecasting")

predicted_revenue = predict_revenue(monthly_sales)

if predicted_revenue is not None:
    st.metric(
        "Predicted Next Month Revenue",
        f"${predicted_revenue:,.2f}"
    )
    st.caption("Estimated using Linear Regression")
else:
    st.warning("Insufficient historical data for prediction.")
    # Machine Learning Model Evaluation

st.subheader("Model Performance Evaluation")

results = evaluate_model(monthly_sales)

if results is not None:
    mae, rmse, r2 = results

    ml_col1, ml_col2, ml_col3 = st.columns(3)

    ml_col1.metric("MAE", f"${mae:,.2f}")
    ml_col2.metric("RMSE", f"${rmse:,.2f}")
    ml_col3.metric("R² Score", f"{r2:.4f}")
    if r2<0:
        st.warning("Forcast reliability is low.Predictions are exploratory and should not be used for business decisions.")
else:
    st.warning("Insufficient data for model evaluation.")
# Download filtered data
st.sidebar.download_button(
    label="Download Filtered Data",
    data=sales_df.to_csv(index=False),
    file_name="fashioniq_filtered_data.csv",
    mime="text/csv"
)