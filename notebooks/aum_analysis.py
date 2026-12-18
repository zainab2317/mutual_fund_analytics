import pandas as pd
from pathlib import Path

file_path = Path(r"C:\Users\Admin\Documents\mutual_fund_analytics\data\raw\1788499984134-b0cbf625-03_aum_by_fund_house.csv")

print("Starting AUM Analysis...")

df = pd.read_csv(file_path)

print("AUM DATA LOADED SUCCESSFULLY")
print("Total Rows:", len(df))
print("Total Columns:", len(df.columns))
print(df.head())