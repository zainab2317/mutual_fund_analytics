import pandas as pd
import os

folder = r"C:\Users\Admin\Documents\mutual_fund_analytics\data\raw"

for file in os.listdir(folder):
    if file.endswith(".csv"):
        df = pd.read_csv(os.path.join(folder, file))
        print("\nFILE:", file)
        print("COLUMNS:", df.columns.tolist())