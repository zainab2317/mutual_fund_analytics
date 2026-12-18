from pathlib import Path
import pandas as pd
import numpy as np

base_dir = Path(__file__).resolve().parents[1]

csv_path = base_dir / "data" / "raw" / "1788499983331-4389156d-02_nav_history.csv"

df = pd.read_csv(csv_path)

df.columns = df.columns.str.strip().str.lower()

df = df.rename(columns={
    "amfi code": "amfi_code",
    "date": "date",
    "nav": "nav"
})

df["date"] = pd.to_datetime(df["date"], errors="coerce")
df["nav"] = pd.to_numeric(df["nav"], errors="coerce")

df = df.dropna(subset=["amfi_code", "date", "nav"])

df = df.sort_values(["amfi_code", "date"])

df["daily_return"] = df.groupby("amfi_code")["nav"].pct_change()

risk = df.groupby("amfi_code")["daily_return"].agg(
    average_daily_return="mean",
    volatility="std"
)

risk["annualized_volatility"] = risk["volatility"] * np.sqrt(252)

output_path = base_dir / "data" / "processed" / "risk_metrics.csv"
output_path.parent.mkdir(parents=True, exist_ok=True)

risk.to_csv(output_path)

print("Risk Analysis Completed!")
print(risk.head())
print("File saved:", output_path)