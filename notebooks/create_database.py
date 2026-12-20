import pandas as pd
import sqlite3
import os
import re
from pathlib import Path

processed_folder = Path("data/processed")
database_path = "data/mutual_fund.db"

os.makedirs("data", exist_ok=True)

conn = sqlite3.connect(database_path)

csv_files = list(processed_folder.glob("*.csv"))

print("Total CSV Files Found:", len(csv_files))

for file in csv_files:

    table_name = re.sub(
        r"[^a-zA-Z0-9_]",
        "_",
        file.stem.lower()
    )

    df = pd.read_csv(file, low_memory=False)

    df.to_sql(
        table_name,
        conn,
        if_exists="replace",
        index=False
    )

    print("\nLoaded:", file.name)
    print("Table:", table_name)
    print("Rows:", len(df))
    print("Columns:", len(df.columns))

conn.commit()

tables = pd.read_sql(
    "SELECT name FROM sqlite_master WHERE type='table'",
    conn
)

print("\nDatabase Tables:")
print(tables)

conn.close()

print("\nAll CSV Files Loaded Successfully!")
   