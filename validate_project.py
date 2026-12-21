from pathlib import Path
import pandas as pd

p = Path(__file__).resolve().parent / "data" / "sales_data.csv"
d = pd.read_csv(p)
required = {"Date","Product","Quantity","Price","Customer_ID","Region","Total_Sales"}
missing = required - set(d.columns)
assert not missing, f"Missing columns: {missing}"
assert len(d) > 0, "Dataset is empty"
for col in ["Quantity","Price","Total_Sales"]:
    d[col] = pd.to_numeric(d[col], errors="coerce")
assert d[["Quantity","Price","Total_Sales"]].notna().all().all(), "Invalid numeric values"
assert (d["Quantity"] >= 0).all() and (d["Total_Sales"] >= 0).all(), "Negative values found"
print(f"PASS: {len(d)} rows, {len(d.columns)} columns")
print(f"Revenue total: {d['Total_Sales'].sum():,.2f}")