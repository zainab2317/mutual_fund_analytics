import pandas as pd

file_path = "data/raw/1788499983331-4389156D-02_nav_history.csv"

df = pd.read_csv(file_path)

df["date"] = pd.to_datetime(df["date"], errors="coerce")

df["nav"] = pd.to_numeric(df["nav"], errors="coerce")

df = df.dropna(subset=["amfi_code", "date", "nav"])

df = df.drop_duplicates()

df = df.sort_values(["amfi_code", "date"])

output_path = "data/processed/nav_history_cleaned.csv"

df.to_csv(output_path, index=False)

print("NAV Cleaning Completed Successfully!")
print(df.dtypes)
print("Final Shape:", df.shape)
print("Missing Values:", df.isnull().sum())