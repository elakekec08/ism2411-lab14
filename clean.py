import pandas as pd

# --- Exercise 1 ---
df = pd.read_csv("data/messy_sales.csv")

df.info()
print(df.isnull().sum())

# Problems with the data:
# 1. Customer ID is missing 362 values.
# 2. Unit Price needs to be a number instead of text.
# 3. Order Date is saved as text rather than a date.


# --- Exercise 2 ---
df.columns = df.columns.str.lower().str.replace(" ", "_")
print(df.columns.tolist()) 

# --- Exercise 3 ---
print("Shape before:", df.shape)

# Use the average quantity sold to fill in the missing values.
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())

# Drop rows without an order ID or date because they are needed for each order.
df = df.dropna(subset=["order_id", "order_date"])

print("Shape after:", df.shape)
print(df.isnull().sum()) 

# --- Exercise 4 --- 

# Change the order date from text to a date.
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
print("Invalid dates:", df["order_date"].isna().sum())

# Take out the dollar signs and commas so the prices can be used as numbers.
df["unit_price"] = df["unit_price"].str.replace("$", "", regex=False).str.replace(",", "", regex=False).astype(float)

# Make sure the quantity sold is a whole number.
df["quantity_sold"] = df["quantity_sold"].astype(int)

# Find the total revenue for each order.
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)

print(df.dtypes)