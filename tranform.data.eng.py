import pandas as pd

#reading the file
df = pd.read_csv("C:\data_engineering_bootcamp\data\sales.csv")
df.head()
df.info()
df.describe()
df["Gender"]