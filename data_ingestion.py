import pandas as pd
from pathlib import Path

folder = Path(r"C:\Users\Admin\Documents\Mutual_Fund_Analytics\data\raw")

for file in folder.glob("*.csv"):
    print("\nFILE:", file.name)

    df = pd.read_csv(file)

    print("Shape:", df.shape)
    print("Data Types:")
    print(df.dtypes)

    print("First 5 Rows:")
    print(df.head())

    print("Missing Values:")
    print(df.isnull().sum())

    print("-" * 50)

print("Data ingestion completed!")