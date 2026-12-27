import pandas as pd
df =pd.read_csv("data/Fashion_Retail_Sales.csv") 
print(df.head())


print(df.shape)
print(df.columns)
df.info()
print(df.describe())


print("Missing values:")
print(df.isnull().sum())
print("Duplicate rows:")
print(df.duplicated().sum())    