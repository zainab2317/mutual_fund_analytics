import requests
import pandas as pd
from pathlib import Path

folder = Path(r"C:\Users\Admin\Documents\Mutual_Fund_Analytics\data\raw")

schemes = {
    "SBI_Bluechip": "119551",
    "ICICI_Bluechip": "120503",
    "Nippon_Large_Cap": "118632",
    "Axis_Bluechip": "119092",
    "Kotak_Bluechip": "120841"
}

for name, code in schemes.items():
    url = f"https://api.mfapi.in/mf/{code}"

    response = requests.get(url, timeout=30)
    response.raise_for_status()

    data = response.json()
    df = pd.DataFrame(data["data"])

    output_file = folder / f"{name}_NAV.csv"
    df.to_csv(output_file, index=False)

    print(name, "Records:", len(df))
    print("Saved:", output_file)

print("All 5 schemes completed!")