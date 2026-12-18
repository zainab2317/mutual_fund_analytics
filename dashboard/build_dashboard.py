from pathlib import Path
import pandas as pd
import html

base_dir = Path(__file__).resolve().parents[1]
data_dir = base_dir / "data" / "processed"
output_file = Path(__file__).resolve().parent / "mutual_fund_dashboard.html"

datasets = {
    "Scheme Performance Analysis": "scheme_performance.csv",
    "Risk Analysis": "risk_metrics.csv",
    "Benchmark Analysis": "benchmark_analysis.csv",
    "Transaction Summary": "transaction_summary.csv",
    "Investor State Analysis": "investor_state_analysis.csv",
    "Investor Age Analysis": "investor_age_analysis.csv",
    "Monthly Transactions": "monthly_transactions.csv"
}

sections = ""

for title, filename in datasets.items():
    file_path = data_dir / filename

    sections += f"<section><h2>{html.escape(title)}</h2>"

    if file_path.exists():
        df = pd.read_csv(file_path)

        sections += f"<p>Total records: {len(df)}</p>"

        if df.empty:
            sections += "<p>No records available.</p>"
        else:
            sections += df.head(20).to_html(
                index=False,
                classes="data-table",
                border=0
            )
    else:
        sections += f"<p>File not found: {html.escape(filename)}</p>"

    sections += "</section>"

page = f"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Mutual Fund Analytics Dashboard</title>
<style>
body {{
    font-family: Arial, sans-serif;
    background: #f2f5fa;
    color: #24344d;
    margin: 0;
    padding: 25px;
}}
h1 {{
    color: #17365d;
}}
section {{
    background: white;
    padding: 20px;
    margin: 20px 0;
    border-radius: 10px;
    overflow-x: auto;
}}
.data-table {{
    width: 100%;
    border-collapse: collapse;
    font-size: 13px;
}}
.data-table th, .data-table td {{
    padding: 10px;
    border-bottom: 1px solid #ddd;
    text-align: left;
}}
.data-table th {{
    background: #eaf0f8;
}}
</style>
</head>
<body>
<h1>Mutual Fund Analytics Dashboard</h1>
<p>Capstone Project | Data Analytics</p>
{sections}
</body>
</html>
"""

output_file.write_text(page, encoding="utf-8")

print("Dashboard generated successfully!")
print("File location:", output_file)