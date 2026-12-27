import json
import os
import pandas as pd

# 1. Load your historical dataset (2010-present)
csv_path = "data/cyberattacks_2010_2026.csv" if os.path.exists("data/cyberattacks_2010_2026.csv") else "cyberattacks_2010_2026.csv"
df = pd.read_csv(csv_path).fillna("Unknown")
df["year"] = pd.to_datetime(df["date"], errors="coerce").dt.year.fillna(2010).astype(int)

# 2. Load the live CISA exploited vulnerabilities feed (if available)
live_records = []
if os.path.exists("data/cisa_live_exploits.csv"):
    live_df = pd.read_csv("data/cisa_live_exploits.csv").fillna("Unknown")
    live_df["year"] = pd.to_datetime(live_df["dateAdded"], errors="coerce").dt.year.fillna(2024).astype(int)
    live_records = live_df.to_dict(orient="records")

records = df.to_dict(orient="records")
max_year = max([r["year"] for r in records] + [r["year"] for r in live_records] + [2026])

# 3. Build a clean, self-contained interactive dashboard webpage
html_template = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Global Cyberattack Tracker (2010–Latest)</title>
  <script src="https://plot.ly"></script>
  <style>
    body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; margin: 0; padding: 20px; background: #f8fafc; color: #0f172a; }}
    .container {{ max-width: 1200px; margin: auto; }}
    h1 {{ margin-bottom: 6px; }}
    .subtitle {{ color: #475569; margin-bottom: 20px; }}
    .controls {{ display: flex; flex-wrap: wrap; gap: 10px; align-items: center; background: #fff; padding: 15px; border-radius: 10px; box-shadow: 0 1px 3px rgba(0,0,0,0.1); margin-bottom: 20px; }}
    button, select, input {{ padding: 8px 12px; border-radius: 6px; border: 1px solid #cbd5e1; font-size: 14px; }}
    button {{ background: #2563eb; color: #fff; border: none; cursor: pointer; font-weight: 600; }}
    button:hover {{ background: #1d4ed8; }}
    button.secondary {{ background: #e2e8f0; color: #0f172a; }}
    button.secondary:hover {{ background: #cbd5e1; }}
    button.export {{ background: #059669; margin-left: auto; }}
    button.export:hover {{ background: #047857; }}
    #map {{ background: #fff; border-radius: 10px; padding: 10px; box-shadow: 0 1px 3px rgba(0,0,0,0.1); margin-bottom: 20px; height: 480px; }}
    .card {{ background: #fff; border-radius: 10px; padding: 16px; box-shadow: 0 1px 3px rgba(0,0,0,0.1); margin-bottom: 20px; overflow-x: auto; }}
    table {{ width: 100%; border-collapse: collapse; font-size: 14px; }}
    th, td {{ text-align: left; padding: 10px; border-bottom: 1px solid #e2e8f0; }}
    th {{ background: #f1f5f9; position: sticky; top: 0; }}
    .badge {{ background: #fee2e2; color: #991b1b; padding: 2px 8px; border-radius: 999px; font-size: 12px; font-weight: 600; }}
  </style>
</head>
