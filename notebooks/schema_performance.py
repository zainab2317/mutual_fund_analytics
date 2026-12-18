from pathlib import Path
import pandas as pd

base_dir = Path(__file__).resolve().parents[1]

csv_path = base_dir / "data" / "raw" / "1788499983331-4389156d-02_nav_history.csv"

df = pd.read_csv(csv_path)

df.columns = df.columns.str.strip().str.lower()

amfi_col = next(c for c in df.columns if "amfi" in c)
date_col = next(c for c in df.columns if "date" in c)
nav_col = next(c for c in df.columns if "nav" in c)

df[date_col] = pd.to_datetime(df[date_col], errors="coerce")
df[nav_col] = pd.to_numeric(df[nav_col], errors="coerce")

df = df.dropna(subset=[amfi_col, date_col, nav_col])
df = df.sort_values([amfi_col, date_col])

performance = df.groupby(amfi_col).agg(
    start_date=(date_col, "first"),
    latest_date=(date_col, "last"),
    starting_nav=(nav_col, "first"),
    latest_nav=(nav_col, "last")
).reset_index()

performance["total_return_pct"] = (
    (performance["latest_nav"] - performance["starting_nav"])
    / performance["starting_nav"] * 100
)

days = (performance["latest_date"] - performance["start_date"]).dt.days

performance["annualized_return_pct"] = (
    ((performance["latest_nav"] / performance["starting_nav"])
    ** (365.25 / days) - 1) * 100
).where(days > 0)

output_path = base_dir / "data" / "processed" / "scheme_performance.csv"
output_path.parent.mkdir(parents=True, exist_ok=True)

performance.to_csv(output_path, index=False)

print("Scheme Performance Analysis Completed!")
print(performance.head())
print("Saved to:", output_path)