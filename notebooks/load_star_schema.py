import pandas as pd
import sqlite3
from pathlib import Path
from sqlalchemy import create_engine

base = Path(".")
processed = base / "data" / "processed"
db_path = base / "data" / "bluestock_mf.db"
schema_path = base / "sql" / "schema.sql"

nav = pd.read_csv(processed / "nav_history_cleaned.csv")
transactions = pd.read_csv(processed / "investor_transactions_cleaned.csv")
performance = pd.read_csv(processed / "scheme_performance_cleaned.csv")

nav["date"] = pd.to_datetime(nav["date"], errors="coerce")
transactions["transaction_date"] = pd.to_datetime(
    transactions["transaction_date"], errors="coerce"
)

nav["nav"] = pd.to_numeric(nav["nav"], errors="coerce")
transactions["amount_inr"] = pd.to_numeric(
    transactions["amount_inr"], errors="coerce"
)

nav = nav.dropna(subset=["amfi_code", "date", "nav"])
nav = nav[nav["nav"] > 0].drop_duplicates(
    subset=["amfi_code", "date"]
)

transactions = transactions.dropna(
    subset=["amfi_code", "transaction_date", "amount_inr"]
)
transactions = transactions[transactions["amount_inr"] > 0]

performance["amfi_code"] = pd.to_numeric(
    performance["amfi_code"], errors="coerce"
)
performance = performance.dropna(subset=["amfi_code"])
performance["amfi_code"] = performance["amfi_code"].astype(int)

nav["amfi_code"] = nav["amfi_code"].astype(int)
transactions["amfi_code"] = transactions["amfi_code"].astype(int)

funds = performance[
    [
        "amfi_code", "scheme_name", "fund_house", "category",
        "plan", "expense_ratio_pct", "risk_grade"
    ]
].drop_duplicates("amfi_code")

all_dates = pd.concat(
    [nav["date"], transactions["transaction_date"]]
).dropna().drop_duplicates().sort_values()

dates = pd.DataFrame({"full_date": all_dates.dt.strftime("%Y-%m-%d")})
dates["date_key"] = pd.to_datetime(dates["full_date"]).dt.strftime("%Y%m%d").astype(int)
dates["day"] = pd.to_datetime(dates["full_date"]).dt.day
dates["month"] = pd.to_datetime(dates["full_date"]).dt.month
dates["quarter"] = pd.to_datetime(dates["full_date"]).dt.quarter
dates["year"] = pd.to_datetime(dates["full_date"]).dt.year

conn = sqlite3.connect(db_path)
conn.executescript(schema_path.read_text(encoding="utf-8"))
conn.close()

engine = create_engine(f"sqlite:///{db_path}")

funds.to_sql("dim_fund", engine, if_exists="append", index=False)

dates[
    ["date_key", "full_date", "day", "month", "quarter", "year"]
].to_sql("dim_date", engine, if_exists="append", index=False)

fund_map = pd.read_sql(
    "SELECT fund_key, amfi_code FROM dim_fund", engine
)
date_map = pd.read_sql(
    "SELECT date_key, full_date FROM dim_date", engine
)

nav["full_date"] = nav["date"].dt.strftime("%Y-%m-%d")
nav_fact = nav.merge(fund_map, on="amfi_code").merge(
    date_map, on="full_date"
)
nav_fact = nav_fact[
    ["fund_key", "date_key", "nav"]
]
nav_fact.to_sql("fact_nav", engine, if_exists="append", index=False)

transactions["full_date"] = transactions[
    "transaction_date"
].dt.strftime("%Y-%m-%d")

transaction_fact = transactions.merge(
    fund_map, on="amfi_code"
).merge(date_map, on="full_date")

transaction_fact = transaction_fact[
    [
        "investor_id", "fund_key", "date_key",
        "transaction_type", "amount_inr", "state", "kyc_status"
    ]
]
transaction_fact.to_sql(
    "fact_transactions", engine, if_exists="append", index=False
)

performance_fact = performance.merge(fund_map, on="amfi_code")
performance_fact = performance_fact[
    [
        "fund_key", "return_1yr_pct", "return_3yr_pct",
        "return_5yr_pct", "benchmark_3yr_pct", "alpha",
        "beta", "sharpe_ratio", "sortino_ratio",
        "std_dev_ann_pct", "max_drawdown_pct"
    ]
]
performance_fact.to_sql(
    "fact_performance", engine, if_exists="append", index=False
)

aum_fact = performance.merge(fund_map, on="amfi_code")
aum_fact = aum_fact[["fund_key", "aum_crore"]]
aum_fact.to_sql("fact_aum", engine, if_exists="append", index=False)

tables = [
    "dim_fund", "dim_date", "fact_nav",
    "fact_transactions", "fact_performance", "fact_aum"
]

print("\nSTAR SCHEMA ROW COUNTS")
with engine.connect() as connection:
    for table in tables:
        count = connection.exec_driver_sql(
            f"SELECT COUNT(*) FROM {table}"
        ).scalar()
        print(table, ":", count)

print("\nSOURCE ROW COUNTS")
print("NAV:", len(nav))
print("Transactions:", len(transactions))
print("Performance:", len(performance))

engine.dispose()
print("\nSTAR SCHEMA DATA LOADING COMPLETED!")