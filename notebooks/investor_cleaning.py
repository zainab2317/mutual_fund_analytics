import pandas as pd
import os
from pathlib import Path

raw_folder = Path("data/raw")

files = [
    f for f in raw_folder.glob("*.csv")
    if "investor" in f.name.lower()
    and "transaction" in f.name.lower()
]

if not files:
    print("Investor CSV file not found!")
    print("Available CSV files:")
    for f in raw_folder.glob("*.csv"):
        print(f.name)
else:
    file_path = files[0]

    print("Selected File:", file_path)

    df = pd.read_csv(file_path)

    print("\nOriginal Shape:", df.shape)
    print("\nOriginal Data Types:")
    print(df.dtypes)
    print("\nMissing Values:")
    print(df.isnull().sum())
    print("\nDuplicate Rows:", df.duplicated().sum())

    df = df.drop_duplicates()

    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].apply(
            lambda x: x.strip() if isinstance(x, str) else x
        )

    df = df.dropna(how="all")

    os.makedirs("data/processed", exist_ok=True)

    output_path = "data/processed/investor_transactions_cleaned.csv"
    df.to_csv(output_path, index=False)

    print("\nInvestor Transactions Cleaning Completed!")
    print("Final Shape:", df.shape)
    print("\nFinal Missing Values:")
    print(df.isnull().sum())
    print("\nFinal Duplicate Rows:", df.duplicated().sum())
    print("\nSaved:", output_path)