import os
import pandas as pd
import plotly.express as px

csv_path = "data/cyberattacks_2010_2026.csv" if os.path.exists("data/cyberattacks_2010_2026.csv") else "cyberattacks_2010_2026.csv"
df = pd.read_csv(csv_path)

country_counts = df["country"].value_counts().reset_index()
country_counts.columns = ["Country", "Incidents"]

fig = px.choropleth(
    country_counts,
    locations="Country",
    locationmode="country names",
    color="Incidents",
    hover_name="Country",
    color_continuous_scale=px.colors.sequential.Reds,
    title="Global Cyberattacks & Major Incidents (2010–Present)"
)

fig.update_layout(
    geo=dict(showframe=False, showcoastlines=True, projection_type="equirectangular"),
    margin=dict(l=20, r=20, t=50, b=20)
)

fig.write_html("index.html", include_plotlyjs="cdn")
print("Interactive map saved to index.html")
