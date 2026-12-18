from pathlib import Path
import pandas as pd

base_dir = Path(__file__).resolve().parents[1]
raw_dir = base_dir / "data" / "raw"
processed_dir = base_dir / "data" / "processed"

processed_dir.mkdir(parents=True, exist_ok=True)

required_columns = [
    "investor_id",
    "transaction_date",
    "amfi_code",
    "transaction_type",
    "amount_inr",
    "state",
    "city",
    "city_tier",
    "age_group",
    "gender",
    "annual_income_lakh",
    "payment_mode",
    "kyc_status"
]

df = None

for file in raw_dir.glob("*.csv"):
    temp = pd.read_csv(file)
    temp.columns = temp.columns.str.strip().str.lower().str.replace(" ", "_")

    if all(col in temp.columns for col in required_columns):
        df = temp
        print("Using file:", file.name)
        break

if df is None:
    raise FileNotFoundError("Investor transactions CSV not found!")

df["transaction_date"] = pd.to_datetime(
    df["transaction_date"], errors="coerce"
)

df["amount_inr"] = pd.to_numeric(
    df["amount_inr"], errors="coerce"
)

df = df.dropna(subset=["transaction_date", "amount_inr"])

df["month"] = df["transaction_date"].dt.to_period("M").astype(str)

transaction_summary = df.groupby("transaction_type").agg(
    transaction_count=("investor_id", "count"),
    total_amount=("amount_inr", "sum"),
    average_amount=("amount_inr", "mean")
).reset_index()

state_analysis = df.groupby("state").agg(
    transaction_count=("investor_id", "count"),
    total_amount=("amount_inr", "sum")
).reset_index()

age_analysis = df.groupby("age_group").agg(
    transaction_count=("investor_id", "count"),
    total_amount=("amount_inr", "sum")
).reset_index()

monthly_transactions = df.groupby("month").agg(
    transaction_count=("investor_id", "count"),
    total_amount=("amount_inr", "sum")
).reset_index()

transaction_summary.to_csv(
    processed_dir / "transaction_summary.csv", index=False
)

state_analysis.to_csv(
    processed_dir / "investor_state_analysis.csv", index=False
)

age_analysis.to_csv(
    processed_dir / "investor_age_analysis.csv", index=False
)

monthly_transactions.to_csv(
    processed_dir / "monthly_transactions.csv", index=False
)

print("\nTransaction Summary:")
print(transaction_summary.head())

print("\nState Analysis:")
print(state_analysis.head())

print("\nAge Analysis:")
print(age_analysis.head())

print("\nMonthly Transactions:")
print(monthly_transactions.head())

print("\nInvestor Transaction Analysis Completed!")