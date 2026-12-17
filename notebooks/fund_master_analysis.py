import pandas as pd

fund_file = r"C:\Users\Admin\Documents\mutual_fund_analytics\data\raw\1788499983024-b042c300-01_fund_master.csv"

fund_df = pd.read_csv(fund_file)

print("TOTAL ROWS:", fund_df.shape[0])
print("TOTAL COLUMNS:", fund_df.shape[1])

print("\nCOLUMN NAMES:")
print(fund_df.columns.tolist())

print("\nFUND HOUSES:")
print(fund_df["fund_house"].unique())

print("\nCATEGORIES:")
print(fund_df["category"].unique())

print("\nSUB CATEGORIES:")
print(fund_df["sub_category"].unique())

print("\nRISK CATEGORIES:")
print(fund_df["risk_category"].unique())
nav_file = r"C:\Users\Admin\Documents\mutual_fund_analytics\data\raw\1788499983331-4389156d-02_nav_history.csv"

nav_df = pd.read_csv(nav_file)

print("\nNAV HISTORY COLUMNS:")
print(nav_df.columns.tolist())

print("\nNAV HISTORY TOTAL ROWS:", nav_df.shape[0])
print("NAV HISTORY TOTAL COLUMNS:", nav_df.shape[1])
print("\nFUND MASTER COLUMNS:")
print(fund_df.columns.tolist())

print("\nNAV HISTORY COLUMNS:")
print(nav_df.columns.tolist())
def get_amfi_codes(df):
    column = next(
        col for col in df.columns
        if str(col).lower().replace("_", "").replace(" ", "") == "amficode"
    )
    return set(
        df[column].dropna().astype(str).str.strip().str.replace(r"\.0$", "", regex=True)
    )

fund_codes = get_amfi_codes(fund_df)
nav_codes = get_amfi_codes(nav_df)

missing_codes = fund_codes - nav_codes

print("\nAMFI CODE VALIDATION")
print("Total Fund Master Codes:", len(fund_codes))
print("Total NAV Codes:", len(nav_codes))
print("Missing AMFI Codes:", len(missing_codes))
print("Missing Codes:", missing_codes)