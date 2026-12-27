import json
import os
from datetime import datetime, timezone
import pandas as pd

# 1. Load Historical Curated Dataset (2010-Present)
csv_path = "data/cyberattacks_2010_2026.csv" if os.path.exists("data/cyberattacks_2010_2026.csv") else "cyberattacks_2010_2026.csv"
df = pd.read_csv(csv_path).fillna("Unknown")
df["year"] = pd.to_datetime(df["date"], errors="coerce").dt.year.fillna(2010).astype(int)
records = df.to_dict(orient="records")

# 2. Load Live Ransomware Victims Feed
rw_records = []
if os.path.exists("data/live_ransomware.csv"):
    df_rw = pd.read_csv("data/live_ransomware.csv").fillna("Unknown")
    df_rw["year"] = pd.to_datetime(df_rw["date"], errors="coerce").dt.year.fillna(datetime.now().year).astype(int)
    rw_records = df_rw.to_dict(orient="records")

# 3. Load Live CISA Exploited Vulnerabilities Feed
live_records = []
if os.path.exists("data/cisa_live_exploits.csv"):
    live_df = pd.read_csv("data/cisa_live_exploits.csv").fillna("Unknown")
    live_df["year"] = pd.to_datetime(live_df["dateAdded"], errors="coerce").dt.year.fillna(2024).astype(int)
    live_records = live_df.to_dict(orient="records")

# 4. Load Breaking Cybersecurity News Headlines
news_records = []
if os.path.exists("data/breaking_news.csv"):
    news_records = pd.read_csv("data/breaking_news.csv").fillna("").to_dict(orient="records")

all_years = (
    [r["year"] for r in records]
    + [r["year"] for r in rw_records]
    + [r["year"] for r in live_records]
    + [datetime.now().year]
)
max_year = max(all_years)
current_year = datetime.now(timezone.utc).year
last_updated = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
plotly_src = "https://" + "cdn.plot.ly" + "/plotly-2.35.2.min.js"

records_json = json.dumps(records).replace("</", "<\\/")
rw_json = json.dumps(rw_records).replace("</", "<\\/")
live_json = json.dumps(live_records).replace("</", "<\\/")
news_json = json.dumps(news_records).replace("</", "<\\/")

html_template = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Global Cyberattack &amp; Real-Time Threat Tracker (2010–Latest)</title>
  <script src="{plotly_src}"></script>
  <style>
    body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; margin: 0; padding: 20px; background: #f8fafc; color: #0f172a; }}
    .container {{ max-width: 1280px; margin: auto; }}
    h1 {{ margin-bottom: 4px; }}
    .subtitle {{ color: #475569; margin-bottom: 14px; font-size: 14px; }}
    .controls {{ display: flex; flex-wrap: wrap; gap: 10px; align-items: center; background: #fff; padding: 15px; border-radius: 10px; box-shadow: 0 1px 3px rgba(0,0,0,0.1); margin-bottom: 16px; }}
    button, select, input {{ padding: 8px 12px; border-radius: 6px; border: 1px solid #cbd5e1; font-size: 14px; }}
    button {{ background: #2563eb; color: #fff; border: none; cursor: pointer; font-weight: 600; }}
    button:hover {{ background: #1d4ed8; }}
    button.secondary {{ background: #e2e8f0; color: #0f172a; }}
    button.secondary:hover {{ background: #cbd5e1; }}
    .export-group {{ display: flex; gap: 8px; margin-left: auto; }}
    button.export-csv {{ background: #059669; }}
    button.export-csv:hover {{ background: #047857; }}
    button.export-pdf {{ background: #7c3aed; }}
    button.export-pdf:hover {{ background: #6d28d9; }}
    .helper-banner {{ background: #eff6ff; border-left: 4px solid #2563eb; padding: 12px 16px; border-radius: 6px; margin-bottom: 16px; font-size: 14px; color: #1e3a8a; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 10px; }}
    #map {{ background: #fff; border-radius: 10px; padding: 10px; box-shadow: 0 1px 3px rgba(0,0,0,0.1); margin-bottom: 20px; height: 560px; }}
    .card {{ background: #fff; border-radius: 10px; padding: 16px; box-shadow: 0 1px 3px rgba(0,0,0,0.1); margin-bottom: 20px; overflow-x: auto; max-height: 480px; }}
    .card h3 {{ margin-top: 0; }}
    table {{ width: 100%; border-collapse: collapse; font-size: 14px; }}
    th, td {{ text-align: left; padding: 10px; border-bottom: 1px solid #e2e8f0; }}
    th {{ background: #f1f5f9; position: sticky; top: 0; z-index: 1; }}
    .badge {{ background: #fee2e2; color: #991b1b; padding: 2px 8px; border-radius: 999px; font-size: 12px; font-weight: 600; }}
    .badge-live {{ background: #fef3c7; color: #92400e; padding: 2px 8px; border-radius: 999px; font-size: 12px; font-weight: 600; }}
    a {{ color: #2563eb; text-decoration: none; }}
    a:hover {{ text-decoration: underline; }}
    footer {{ text-align: center; color: #475569; font-size: 13px; padding: 20px 10px 10px; border-top: 1px solid #e2e8f0; margin-top: 24px; }}
    @media print {{
      .controls, .helper-banner, #map {{ display: none !important; }}
      .card {{ max-height: none !important; overflow: visible !important; box-shadow: none !important; }}
    }}
  </style>
</head>
<body>
<div class="container">
  <h1>Global Cyberattack &amp; Real-Time Threat Tracker (2010–Latest)</h1>
  <div class="subtitle">Combines historical incidents (2010–present) with daily real-time ransomware leaks, CISA exploits, and breaking breach news &bull; Last updated: {last_updated}</div>

  <div class="controls">
    <button onclick="setPreset(2024, {max_year})">2024 – Latest</button>
    <button class="secondary" onclick="setPreset(2010, {max_year})">All Years (2010 – Latest)</button>
    <label>From: <select id="startYear" onchange="applyFilters()"></select></label>
    <label>To: <select id="endYear" onchange="applyFilters()"></select></label>
    <input type="text" id="searchBox" placeholder="Search country, target, group..." oninput="applyFilters()" />
    <button class="secondary" onclick="clearSearch()">Show All Countries</button>
    <div class="export-group">
      <button class="export-csv" onclick="downloadCSV()">Export Full Report (CSV)</button>
      <button class="export-pdf" onclick="window.print()">Print / Save PDF Report</button>
    </div>
  </div>

  <div class="helper-banner" id="helperBanner">
    <span><strong>Interactive Map Guide:</strong> Numbers on the map show total tracked attacks per country. <strong>Click any country</strong> to jump straight to its full incident list below.</span>
    <span id="activeFilterLabel" style="font-weight: 600;">Viewing: All Countries</span>
  </div>

  <div id="map"></div>

  <div class="card" id="rwCard">
    <h3 id="rwTitle">Real-Time Ransomware Victim Leaks (Live Feed)</h3>
    <table>
      <thead>
        <tr>
          <th>Date Discovered</th><th>Victim Organization</th><th>Country</th><th>Sector</th><th>Ransomware Group</th>
        </tr>
      </thead>
      <tbody id="rwBody"></tbody>
    </table>
  </div>

  <div class="card" id="newsCard">
    <h3 id="newsTitle">Breaking Cybersecurity Breach Headlines (Daily News Feed)</h3>
    <table>
      <thead>
        <tr>
          <th>Published</th><th>Source</th><th>Headline</th>
        </tr>
      </thead>
      <tbody id="newsBody"></tbody>
    </table>
  </div>

  <div class="card" id="historicalCard">
    <h3 id="tableTitle">Major Historical Cyber Incidents (2010–Present)</h3>
    <table>
      <thead>
        <tr>
          <th>Date</th><th>Target</th><th>Country</th><th>Sector</th><th>Attack Type</th><th>Threat Actor</th><th>Records Affected</th><th>Source</th>
        </tr>
      </thead>
      <tbody id="incidentBody"></tbody>
    </table>
  </div>

  <div class="card">
    <h3 id="liveTitle">Active Software Vulnerabilities Exploited in the Wild (CISA Daily Feed)</h3>
    <table>
      <thead>
        <tr>
          <th>Date Added</th><th>Vendor</th><th>Product</th><th>Vulnerability</th><th>Ransomware Use</th>
        </tr>
      </thead>
      <tbody id="liveBody"></tbody>
    </table>
  </div>

  <footer>
    &copy; {current_year} Alice M. Fisher. Created and maintained by Alice M. Fisher. Licensed under the <a href="https://github.com/alicemfisher58-bot/Global-Cyber-Attack-Tracking/blob/main/LICENSE" target="_blank">MIT License</a>.<br>
    Data aggregated from public disclosures, CISA, Ransomware.live, CSIS, CFR, EuRepoC, and Privacy Rights Clearinghouse.
  </footer>
</div>

<script>
  const incidents = {records_json};
  const rwFeed = {rw_json};
  const liveFeed = {live_json};
  const newsFeed = {news_json};
  const maxYear = {max_year};
  let filteredIncidents = [];

  const countryMap = {{
    "US": "USA",
    "United States": "USA",
    "United States of America": "USA",
    "UK": "United Kingdom",
    "GB": "United Kingdom",
    "CA": "Canada",
    "AU": "Australia",
    "DE": "Germany",
    "FR": "France",
    "IT": "Italy",
    "ES": "Spain",
    "BR": "Brazil",
    "IN": "India",
    "JP": "Japan",
    "KR": "South Korea",
    "UA": "Ukraine",
    "IR": "Iran",
    "CN": "China",
    "RU": "Russia",
    "NL": "Netherlands",
    "NO": "Norway",
    "IE": "Ireland",
    "SA": "Saudi Arabia",
    "AE": "United Arab Emirates",
    "UAE": "United Arab Emirates"
  }};

  function normalizeCountry(raw) {{
    const c = String(raw || "").trim();
    return countryMap[c] || c;
  }}

  const startSel = document.getElementById("startYear");
  const endSel = document.getElementById("endYear");
  for (let y = 2010; y <= maxYear; y++) {{
    startSel.add(new Option(y, y));
    endSel.add(new Option(y, y));
  }}

  function setPreset(start, end) {{
    startSel.value = start;
    endSel.value = end;
    applyFilters();
  }}

  function clearSearch() {{
    document.getElementById("searchBox").value = "";
    applyFilters();
  }}

  function applyFilters() {{
    const s = parseInt(startSel.value);
    const e = parseInt(endSel.value);
    const q = document.getElementById("searchBox").value.trim().toLowerCase();

    document.getElementById("activeFilterLabel").innerText = q
      ? "Filtered by: '" + document.getElementById("searchBox").value.trim() + "'"
      : "Viewing: All Countries";

    filteredIncidents = incidents.filter(r => {{
      const normC = normalizeCountry(r.country);
      const inRange = r.year >= s && r.year <= e;
      const matchText = !q || JSON.stringify(r).toLowerCase().includes(q) || normC.toLowerCase().includes(q);
      return inRange && matchText;
    }}).sort((a, b) => String(b.date).localeCompare(String(a.date)));

    const filteredRw = rwFeed.filter(r => {{
      const normC = normalizeCountry(r.country);
      const inRange = r.year >= s && r.year <= e;
      const matchText = !q || JSON.stringify(r).toLowerCase().includes(q) || normC.toLowerCase().includes(q);
      return inRange && matchText;
    }}).sort((a, b) => String(b.date).localeCompare(String(a.date)));

    const byCountry = {{}};
    filteredIncidents.forEach(r => {{
      const c = normalizeCountry(r.country);
      if (c && c !== "Global" && c !== "Multiple" && !c.includes("/")) {{
        if (!byCountry[c]) byCountry[c] = [];
        byCountry[c].push(r.date + ": " + r.target + " (" + r.attack_type + ")");
      }}
    }});
    filteredRw.forEach(r => {{
      const c = normalizeCountry(r.country);
      if (c && c !== "Unknown" && c.length > 1) {{
        if (!byCountry[c]) byCountry[c] = [];
        byCountry[c].push(r.date + ": " + r.victim + " [Live Ransomware: " + r.group + "]");
      }}
    }});

    const locations = Object.keys(byCountry);
    const zValues = locations.map(c => byCountry[c].length);
    const mapLabels = locations.map(c => c + " (" + byCountry[c].length + ")");

    const hoverTexts = locations.map(c => {{
      const list = byCountry[c].slice(0, 6).map(line => "• " + line).join("<br>");
      const extra = byCountry[c].length > 6 ? "<br><i>+ " + (byCountry[c].length - 6) + " more</i>" : "";
      return "<b>" + c + " — " + byCountry[c].length + " Total Incidents</b><br><i>Click country to view full list below</i><br><br>" + list + extra;
    }});

    const choroplethTrace = {{
      type: "choropleth",
      locationmode: "country names",
      locations: locations,
      z: zValues,
      text: hoverTexts,
      hoverinfo: "text",
      colorscale: "Reds",
      colorbar: {{ title: "Total Incidents", len: 0.75 }}
    }};

    const labelTrace = {{
      type: "scattergeo",
      locationmode: "country names",
      locations: locations,
      text: mapLabels,
      mode: "text",
      hoverinfo: "skip",
      textfont: {{ size: 11, color: "#0f172a", family: "Arial Black, Arial, sans-serif" }}
    }};

    Plotly.newPlot("map", [choroplethTrace, labelTrace], {{
      title: "Total Cyber Incidents by Country (" + s + " – " + (e === maxYear ? "Latest" : e) + ") — Click any country to view full list",
      geo: {{
        showframe: false,
        showcoastlines: true,
        coastlinecolor: "#94a3b8",
        showcountries: true,
        countrycolor: "#cbd5e1",
        showland: true,
        landcolor: "#f1f5f9",
        projection: {{ type: "natural earth" }}
      }},
      margin: {{ l: 10, r: 10, t: 50, b: 10 }}
    }}, {{ responsive: true }});

    document.getElementById("map").on("plotly_click", function(data) {{
      if (data && data.points && data.points.length > 0 && data.points[0].location) {{
        const clickedCountry = data.points[0].location;
        document.getElementById("searchBox").value = clickedCountry;
        applyFilters();
        const targetCard = filteredRw.length > 0 ? document.getElementById("rwCard") : document.getElementById("historicalCard");
        targetCard.scrollIntoView({{ behavior: "smooth", block: "start" }});
      }}
    }});

    document.getElementById("rwTitle").innerText = "Real-Time Ransomware Victim Leaks (" + filteredRw.length + " matching victims)";
    document.getElementById("rwBody").innerHTML = filteredRw.slice(0, 100).map(r =>
      "<tr><td>" + r.date + "</td><td><strong>" + r.victim + "</strong></td><td>" + normalizeCountry(r.country) +
      "</td><td>" + r.sector + "</td><td><span class='badge-live'>" + r.group + "</span></td></tr>"
    ).join("");

    const filteredNews = newsFeed.filter(r => !q || JSON.stringify(r).toLowerCase().includes(q));
    document.getElementById("newsTitle").innerText = "Breaking Cybersecurity Breach Headlines (" + filteredNews.length + " articles)";
    document.getElementById("newsBody").innerHTML = filteredNews.map(r =>
      "<tr><td>" + r.published + "</td><td><strong>" + r.source + "</strong></td><td><a href='" + r.link + "' target='_blank'>" + r.title + "</a></td></tr>"
    ).join("");

    document.getElementById("tableTitle").innerText = "Major Historical Cyber Incidents (" + filteredIncidents.length + " matching records)";
    document.getElementById("incidentBody").innerHTML = filteredIncidents.map(r =>
      "<tr><td>" + r.date + "</td><td><strong>" + r.target + "</strong></td><td>" + normalizeCountry(r.country) +
      "</td><td>" + r.sector + "</td><td><span class='badge'>" + r.attack_type + "</span></td><td>" + r.threat_actor +
      "</td><td>" + (Number(r.records_affected) > 0 ? Number(r.records_affected).toLocaleString() : "N/A") +
      "</td><td>" + (String(r.source_url).startsWith("http") ? "<a href='" + r.source_url + "' target='_blank'>Source</a>" : r.source_url) + "</td></tr>"
    ).join("");

    const filteredLive = liveFeed.filter(r => {{
      const inRange = r.year >= s && r.year <= e;
      const matchText = !q || JSON.stringify(r).toLowerCase().includes(q);
      return inRange && matchText;
    }}).slice(0, 50);

    document.getElementById("liveTitle").innerText = "Active Software Vulnerabilities Exploited in the Wild (Top " + filteredLive.length + " in range)";
    document.getElementById("liveBody").innerHTML = filteredLive.map(r =>
      "<tr><td>" + r.dateAdded + "</td><td><strong>" + r.vendorProject + "</strong></td><td>" + r.product +
      "</td><td>" + r.vulnerabilityName + "</td><td>" + r.knownRansomwareCampaignUse + "</td></tr>"
    ).join("");
  }}

  function downloadCSV() {{
    if (!filteredIncidents.length) return;
    const headers = ["date", "target", "country", "sector", "attack_type", "threat_actor", "records_affected", "source_url"];
    const rows = [headers.join(",")].concat(
      filteredIncidents.map(r => headers.map(h => '"' + String(r[h] ?? "").replace(/"/g, '""') + '"').join(","))
    );
    const blob = new Blob([rows.join(String.fromCharCode(10))], {{ type: "text/csv" }});
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = "cyberattacks_" + startSel.value + "_to_latest.csv";
    a.click();
  }}

  setPreset(2024, maxYear);
</script>
</body>
</html>
"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_template)

print("Updated dashboard with copyright footer saved to index.html")
