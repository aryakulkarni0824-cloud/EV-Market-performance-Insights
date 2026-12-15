# Cleans ev_market_train.csv the same way as the Data Preparation Log.
# Usage: python clean_data.py   (put this file next to ev_market_train.csv)
import pandas as pd
df = pd.read_csv("ev_market_train.csv")
print("Rows before:", len(df))
df = df.drop_duplicates("vehicle_id", keep="first")          # 1 duplicate vehicle_id
df["high_sales_flag"] = df["annual_sales_units"] > 100000     # flag, do not delete
df["efficiency_outlier_flag"] = df["efficiency_wh_per_km"] > 1000
print("Rows after:", len(df))
print("Missing values:\n", df.isna().sum()[lambda s: s > 0])
print("Total annual sales:", df["annual_sales_units"].sum())
df.to_csv("cleaned_ev_market_train.csv", index=False)
print("Saved cleaned_ev_market_train.csv")
