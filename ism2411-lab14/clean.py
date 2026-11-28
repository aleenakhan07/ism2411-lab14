# Exercise 1:

import pandas as pd

df = pd.read_csv("data/messy_sales.csv")

df.info()
print(df.isnull().sum())

# Data quality issues:
#1. Customer ID has 362 missing values (about 7.5% of 4,800 rows).
#2. Region has 111 missing values (about 2.3%).
#3. Quantity Sold has 94 missing values (about 2%).
#4. Order ID has 31 missing values and Order Date has 25 missing values.


# Exercise 2:

df.columns = df.columns.str.lower().str.replace(" ", "_")
print(df.columns.tolist())


# Exercise 3:

print("Shape before:", df.shape)

# Order ID and Order Date identify each sale. A row without them can't be trusted or tracked, so I drop those rows.
df = df.dropna(subset=["order_id", "order_date"])

print("Shape after:", df.shape)

# Quantity Sold is a number with only a few missing values (about 2%).
# Filling with the mean keeps those rows without changing the average much.
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())

print(df.isnull().sum())


# Exercise 4:

# order_date: turn text into dates. Bad dates (like "TBD") become NaT.
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
print("Dates that became NaT:", df["order_date"].isnull().sum())

# unit_price: remove "$" and "," then convert to float.
df["unit_price"] = df["unit_price"].str.replace("$", "")
df["unit_price"] = df["unit_price"].str.replace(",", "")
df["unit_price"] = df["unit_price"].astype(float)

# quantity_sold: convert to whole numbers.
df["quantity_sold"] = df["quantity_sold"].astype(int)

# revenue: the new column for Lab 15 charts.
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)

print(df.dtypes)


# Exercise 5: 

print("Duplicate rows:", df.duplicated().sum())

df = df.drop_duplicates()

print("Shape after removing duplicates:", df.shape)


