import pandas as pd

df = pd.read_csv("data/Fashion_Retail_Sales.csv")

print("Original dataset:", df.shape)

# Remove duplicate rows
df = df.drop_duplicates()

# Convert purchase date into datetime format
df["Date Purchase"] = pd.to_datetime(
    df["Date Purchase"], dayfirst=True, errors="coerce"
)

print("Cleaned dataset:", df.shape)
print(df.isnull().sum())

# Create dataset for sales analysis
sales_df = df.dropna(subset=["Purchase Amount (USD)"])

# Create dataset for rating analysis
rating_df = df.dropna(subset=["Review Rating"])

print("Sales records:", sales_df.shape)
print("Rating records:", rating_df.shape)
# Export cleaned datasets
sales_df.to_csv("data/cleaned_sales.csv", index=False)

rating_df.to_csv("data/cleaned_ratings.csv", index=False)

print("Cleaned datasets saved successfully!")