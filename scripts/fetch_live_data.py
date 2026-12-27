import os
import xml.etree.ElementTree as ET
import pandas as pd
import requests

os.makedirs("data", exist_ok=True)
HEADERS = {"User-Agent": "Global-Cyber-Attack-Tracker/1.0"}

# 1. Fetch CISA Known Exploited Vulnerabilities (Daily Flaws)
try:
    cisa_url = "https://" + "www.cisa.gov" + "/sites/default/files/feeds/known_exploited_vulnerabilities.json"
    r = requests.get(cisa_url, headers=HEADERS, timeout=20)
    r.raise_for_status()
    vulns = r.json().get("vulnerabilities", [])
    df_cisa = pd.DataFrame(vulns)[
        ["dateAdded", "vendorProject", "product", "vulnerabilityName", "knownRansomwareCampaignUse"]
    ].sort_values(by="dateAdded", ascending=False)
    df_cisa.to_csv("data/cisa_live_exploits.csv", index=False)
    print(f"Saved {len(df_cisa)} CISA exploit records.")
except Exception as e:
    print(f"CISA feed warning: {e}")

# 2. Fetch Live Ransomware Victims (Real-Time Breach Leaks)
try:
    rw_url = "https://" + "api.ransomware.live" + "/v2/recentvictims"
    r = requests.get(rw_url, headers=HEADERS, timeout=20)
    r.raise_for_status()
    rw_data = r.json()
    rows = []
    for item in rw_data:
        rows.append({
            "date": str(item.get("discovered") or item.get("published") or "")[:10],
            "victim": item.get("victim") or item.get("post_title") or "Unknown",
            "country": item.get("country") or "Unknown",
            "sector": item.get("activity") or "Unknown",
            "group": item.get("group") or item.get("group_name") or "Unknown",
            "url": item.get("post_url") or item.get("website") or ""
        })
    df_rw = pd.DataFrame(rows).sort_values(by="date", ascending=False)
    df_rw.to_csv("data/live_ransomware.csv", index=False)
    print(f"Saved {len(df_rw)} live ransomware victim records.")
except Exception as e:
    print(f"Ransomware.live feed warning: {e}")

# 3. Fetch Breaking Cybersecurity Breach Headlines (BleepingComputer & The Record RSS)
feeds = [
    ("BleepingComputer", "https://" + "www.bleepingcomputer.com" + "/feed/"),
    ("The Record", "https://" + "therecord.media" + "/feed")
]
news_rows = []
for source_name, feed_url in feeds:
    try:
        r = requests.get(feed_url, headers=HEADERS, timeout=15)
        r.raise_for_status()
        root = ET.fromstring(r.content)
        for item in root.findall(".//item")[:15]:
            title = item.findtext("title") or ""
            link = item.findtext("link") or ""
            pub = item.findtext("pubDate") or ""
            news_rows.append({
                "source": source_name,
                "published": pub[:16],
                "title": title.strip(),
                "link": link.strip()
            })
    except Exception as e:
        print(f"RSS warning ({source_name}): {e}")

if news_rows:
    pd.DataFrame(news_rows).to_csv("data/breaking_news.csv", index=False)
    print(f"Saved {len(news_rows)} breaking breach headlines.")
