import pandas as pd

#extract
df = pd.read_csv("C:\data_engineering_bootcamp\data\sales.csv")
print("RAW Data")
print(df.head())

#Transform

# Check for missing values
df.isnull().sum()

# Remove duplicates
df = df.drop_duplicates()

df["Amount"] = df["Price per Unit"] * df["Quantity"]

df["order_date"] = pd.to_datetime(df["Date"])

df.dropna(inplace=True)

# Aggregate example

summary = df.groupby("Product Category")["Amount"].sum().reset_index()

# Load
summary.to_csv("C:\data_engineering_bootcamp\data\product_SUM.csv", index=False)
print("ETL pipeline completed successfully")