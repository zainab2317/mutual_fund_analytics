import pandas as pd
from pathlib import Path

folder = Path(r"C:\Users\Admin\Documents\Mutual_Fund_Analytics\data\raw")
file = list(folder.glob("*fund*master*"))[0]

df = pd.read_csv(file)

print("DATA LOADED SUCCESSFULLY")
print(df.head())
print("Shape:", df.shape)
print("Columns:", df.columns.tolist())
print("total rows:",len(df))
print("total columns:",len(df.columns))