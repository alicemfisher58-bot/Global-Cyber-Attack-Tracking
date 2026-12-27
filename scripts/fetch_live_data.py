import os
import pandas as pd
import requests

URL = "https://cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json path"

response = requests.get(URL)
response.raise_for_status()
data = response.json()

df = pd.DataFrame(data["vulnerabilities"])
columns_to_keep = [
    "dateAdded", "vendorProject", "product",
    "vulnerabilityName", "knownRansomwareCampaignUse"
]
df_clean = df[columns_to_keep].sort_values(by="dateAdded", ascending=False)

os.makedirs("data", exist_ok=True)
df_clean.to_csv("data/cisa_live_exploits.csv", index=False)
print(f"Saved {len(df_clean)} live exploited
