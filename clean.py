import pandas as pd

# Exercise 1
df = pd.read_csv("data/messy_sales.csv")

df.info()
print(df.isnull().sum())

# Problems with the data:
# 1. Customer ID is missing 362 values.
# 2. Unit Price needs to be a number instead of text.
# 3. Order Date is saved as text rather than a date.


# Exercise 2
df.columns = df.columns.str.lower().str.replace(" ", "_")
print(df.columns.tolist())