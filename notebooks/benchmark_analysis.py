from pathlib import Path
import pandas as pd
import numpy as np

base_dir = Path(__file__).resolve().parents[1]

csv_path = base_dir / "data" / "raw" / "1788499982615-f9647ab2-10_benchmark_indices.csv"

df = pd.read_csv(csv_path)

df.columns = df.columns.str.strip().str.lower()

df["date"] = pd.to_datetime(df["date"], errors="coerce")
df["close_value"] = pd.to_numeric(df["close_value"], errors="coerce")

df = df.dropna(subset=["date", "index_name", "close_value"])

df = df.sort_values(["index_name", "date"])

df["daily_return"] = df.groupby("index_name")["close_value"].pct_change()

summary = df.groupby("index_name").agg(
    starting_value=("close_value", "first"),
    latest_value=("close_value", "last"),
    average_daily_return=("daily_return", "mean"),
    volatility=("daily_return", "std")
).reset_index()

summary["total_return_pct"] = (
    (summary["latest_value"] / summary["starting_value"] - 1) * 100
)

summary["annualized_volatility"] = summary["volatility"] * np.sqrt(252)

output_path = base_dir / "data" / "processed" / "benchmark_analysis.csv"
output_path.parent.mkdir(parents=True, exist_ok=True)

summary.to_csv(output_path, index=False)

print("Benchmark Analysis Completed!")
print(summary.head())
print("Saved to:", output_path)