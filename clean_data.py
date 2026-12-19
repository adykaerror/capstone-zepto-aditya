df =  (pd.read_csv("data/raw_daily_sales.csv"))

# task1
df = df.drop_duplicates()

print(df["sku_id"].value_counts())
print(df.nunique())

# task2
df['sku_id'] = df['sku_id'].str.strip().str.upper()

print(df["sku_id"].value_counts())
print(df.nunique())

# task3
df ["price_inr"] = df["selling_price"].str.replace( r"[^0-9]","", regex=True).astype(int)

print(df["sku_id"].value_counts())
print(df.nunique())

# task4
df.loc[df["units_sold"] > 1000, "units_sold"] = ""

print(df["sku_id"].value_counts())
print(df.nunique())

#task 5 is getting fullfileed
