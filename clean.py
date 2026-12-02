# Self-Assessment

# 1. The hardest part for me is deciding what to do with missing
# values. Using the average is helpful, but it might not always
# be close to the original value. Knowing why the data is missing
# would help me decide what to do with it.

# 2. I think someone looking at my code for the first time would
# be able to understand it. I added comments throughout the code
# to explain the changes I made and the reasons behind them.

# 3. I was surprised to see 9999 listed as a quantity sold.
# It showed me how one wrong number can change the average
# and affect the overall results.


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

# --- Exercise 5 ---
print("Duplicate rows:", df.duplicated().sum())

# Get rid of repeated rows to avoid counting a sale more than once.
df = df.drop_duplicates()

print("Shape after removing duplicates:", df.shape) 

# --- Exercise 6 ---
print(df.describe())

# Negative revenue is normal because customers can return items.
# A quantity of 9999 seems too high and was probably entered by mistake.

# Remove the incorrect quantities so they don't affect the results.
df = df[df["quantity_sold"] != 9999] 

# --- Exercise 7 ---

# Export the cleaned data into a new CSV file for the next lab.
df.to_csv("data/clean_sales.csv", index=False)

# Open the new file to make sure the data was saved correctly.
clean_df = pd.read_csv("data/clean_sales.csv")
clean_df.info()

# Read the file again so Python recognizes the order dates as dates.
clean_df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
clean_df.info()