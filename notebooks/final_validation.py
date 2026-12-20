import pandas as pd
from pathlib import Path

p = Path("data/processed")

nav = pd.read_csv(p / "nav_history_cleaned.csv")
inv = pd.read_csv(p / "investor_transactions_cleaned.csv")
perf = pd.read_csv(p / "scheme_performance_cleaned.csv")

print("1. NAV VALIDATION")
print("Rows:", len(nav))
print("Invalid dates:", pd.to_datetime(nav["date"], errors="coerce").isna().sum())
print("NAV <= 0:", (pd.to_numeric(nav["nav"], errors="coerce") <= 0).sum())
print("Duplicates:", nav.duplicated(["amfi_code", "date"]).sum())

print("\n2. INVESTOR VALIDATION")
print("Rows:", len(inv))
print("Invalid dates:", pd.to_datetime(inv["transaction_date"], errors="coerce").isna().sum())
print("Amount <= 0:", (pd.to_numeric(inv["amount_inr"], errors="coerce") <= 0).sum())
print("Transaction types:", inv["transaction_type"].unique())
print("KYC statuses:", inv["kyc_status"].unique())
print("Missing values:", inv.isna().sum().sum())

print("\n3. SCHEME PERFORMANCE VALIDATION")
print("Rows:", len(perf))

cols = [
    "return_1yr_pct", "return_3yr_pct", "return_5yr_pct",
    "benchmark_3yr_pct", "alpha", "beta", "sharpe_ratio",
    "sortino_ratio", "std_dev_ann_pct", "max_drawdown_pct",
    "expense_ratio_pct"
]

for col in cols:
    print(col, "Invalid numeric:", pd.to_numeric(perf[col], errors="coerce").isna().sum())

expense = pd.to_numeric(perf["expense_ratio_pct"], errors="coerce")
print("Expense ratio outside 0.1–2.5:", ((expense < 0.1) | (expense > 2.5)).sum())

print("\nVALIDATION COMPLETED")