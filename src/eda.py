import plotly.express as px

from turtle import st

import matplotlib.pyplot as plt
import seaborn as sns


import pandas as pd

sales_df = pd.read_csv("data/cleaned_sales.csv")
rating_df = pd.read_csv("data/cleaned_ratings.csv")

# Calculate business KPIs
total_revenue = sales_df["Purchase Amount (USD)"].sum()

average_purchase = sales_df["Purchase Amount (USD)"].mean()

average_rating = rating_df["Review Rating"].mean()

# Display KPIs
print("Recorded Revenue (USD):", round(total_revenue, 2))
print("Average Purchase (USD):", round(average_purchase, 2))
print("Average Rating:", round(average_rating, 2))
# Calculate revenue by product
product_revenue = sales_df.groupby(
    "Item Purchased"
)["Purchase Amount (USD)"].sum()

# Rank products by revenue
top_products = product_revenue.sort_values(
    ascending=False
).head(10)

print("\nTop 10 Products by Revenue:")
print(top_products)
# Convert date column into datetime
sales_df["Date Purchase"] = pd.to_datetime(
    sales_df["Date Purchase"], format="ISO8601"
)

# Extract year and month
sales_df["Month"] = sales_df["Date Purchase"].dt.to_period("M")

# Calculate monthly revenue
monthly_sales = sales_df.groupby(
    "Month"
)["Purchase Amount (USD)"].sum()

print("\nMonthly Sales Revenue:")
print(monthly_sales)
# Load original dataset
df = pd.read_csv("data/Fashion_Retail_Sales.csv")

# Count unique customers
total_customers = df["Customer Reference ID"].nunique()

# Calculate purchase frequency
customer_frequency = df.groupby(
    "Customer Reference ID"
).size()

# Identify repeat customers
repeat_customers = (customer_frequency > 1).sum()

print("\nTotal Customers:", total_customers)
print("Repeat Customers:", repeat_customers)
# Analyze payment method preferences
payment_analysis = df["Payment Method"].value_counts()

print("\nPayment Method Analysis:")
print(payment_analysis)
# Calculate average rating for each product
product_ratings = rating_df.groupby(
    "Item Purchased"
)["Review Rating"].mean()

# Rank products by customer satisfaction
top_rated_products = product_ratings.sort_values(
    ascending=False
).head(10)

print("\nTop 10 Highest Rated Products:")
print(top_rated_products.round(2))
# Visualize top 10 products by revenue
plt.figure(figsize=(10, 6))

top_products.plot(kind="bar", color="teal")

plt.title("Top 10 Products by Revenue")
plt.xlabel("Products")
plt.ylabel("Revenue (USD)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
# Visualize monthly revenue trends
plt.figure(figsize=(12, 6))

monthly_sales.plot(
    kind="line",
    marker="o",
    color="teal"
)

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue (USD)")
plt.grid(True)
plt.tight_layout()
plt.show()
# Payment Method Distribution
df["Payment Method"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%",
    figsize=(7, 7)
)

plt.title("Payment Method Distribution")
plt.ylabel("")
plt.tight_layout()
plt.show()
# Customer Rating Distribution
plt.figure(figsize=(8, 5))

rating_df["Review Rating"].plot(
    kind="hist",
    bins=10,
    color="purple",
    edgecolor="black"
)

plt.title("Customer Rating Distribution")
plt.xlabel("Review Rating")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()
# Payment Method Distribution
st.subheader("Payment Method Distribution")

fig = px.pie(
    sales_df,
    names="Payment Method",
    hole=0.4
)

st.plotly_chart(fig)
st.subheader("Payment Method Analysis")

payment_data = sales_df["Payment Method"].value_counts().reset_index()
payment_data.columns = ["Payment Method", "Count"]

fig = px.pie(
    payment_data,
    names="Payment Method",
    values="Count",
    hole=0.4
)

st.plotly_chart(fig)