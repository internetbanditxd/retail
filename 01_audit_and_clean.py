# Step 1: data audit and cleaning
from pathlib import Path
import pandas as pd

RAW = Path("Online Retail.xlsx") 

df = pd.read_excel(RAW, dtype={"InvoiceNo": str, "StockCode": str, "CustomerID": "Int64"})
df["Description"] = df["Description"].astype("string").str.strip()

df.info()
print(df.describe().T)
print("\nMissing values:\n", df.isna().sum())
print("\nExact duplicate rows:", df.duplicated().sum())
print("Date range:", df["InvoiceDate"].min(), "to", df["InvoiceDate"].max())
print("\nMost negative quantities:\n", df.nsmallest(5, "Quantity"))
print("\nLargest quantities:\n", df.nlargest(5, "Quantity"))

clean = df.drop_duplicates().copy()

NON_PRODUCT = {"POST", "DOT", "M", "m", "C2", "D", "S", "B",
               "BANK CHARGES", "AMAZONFEE", "CRUK"}
clean["is_cancelled"] = clean["InvoiceNo"].str.startswith("C")
clean["is_non_product"] = clean["StockCode"].isin(NON_PRODUCT)
clean["is_sale"] = (~clean["is_cancelled"] & ~clean["is_non_product"]
                    & (clean["Quantity"] > 0) & (clean["UnitPrice"] > 0))
clean["is_return"] = (clean["is_cancelled"] & ~clean["is_non_product"]
                      & (clean["UnitPrice"] > 0))
clean["Revenue"] = clean["Quantity"] * clean["UnitPrice"]

gross = clean.loc[clean["is_sale"], "Revenue"].sum()
returns = clean.loc[clean["is_return"], "Revenue"].sum()
print(f"Rows: {len(df):,} -> {len(clean):,}")
print(f"Gross product sales: £{gross:,.0f}")
print(f"Returns/cancellations: £{returns:,.0f}")
print(f"Net: £{gross + returns:,.0f}")
no_id = clean.loc[clean["is_sale"] & clean["CustomerID"].isna(), "Revenue"].sum()
print(f"Share of gross sales with no CustomerID: {no_id / gross:.1%}")

clean.to_parquet("online_retail_clean.parquet", index=False)
