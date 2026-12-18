import pandas as pd
import matplotlib.pyplot as plt

file_path = r"C:\Users\Admin\Documents\mutual_fund_analytics\data\raw\1788499983331-4389156d-02_nav_history.csv"

df = pd.read_csv(file_path)

df["date"] = pd.to_datetime(df["date"])
df = df.sort_values("date")

plt.figure(figsize=(12, 6))
plt.plot(df["date"], df["nav"])

plt.title("Mutual Fund NAV Trend")
plt.xlabel("Date")
plt.ylabel("NAV")
plt.grid(True)

plt.tight_layout()
plt.savefig("nav_trend.png")
plt.show()

print("NAV Analysis Completed!")