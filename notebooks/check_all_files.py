import pandas as pd
from pathlib import Path

folder = Path(r"C:\Users\Admin\Documents\Mutual_Fund_Analytics\data\raw")

for file in folder.glob("*.csv"):
    df = pd.read_csv(file)
    print("File:", file.name)
    print("Total Rows:", len(df))
    print("Total Columns:", len(df.columns))
    print("----------------------")