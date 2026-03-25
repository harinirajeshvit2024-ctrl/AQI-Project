import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

df = pd.read_csv("data/aqi_analyzed.csv")

COLOR_MAP = {
    "Good": "#00e400",
    "Moderate": "#ffff00",
    "Poor": "#ff7e00",
    "Unhealthy": "#ff0000",
    "Severe": "#8f3f97",
    "Hazardous": "#7e0023"
}

df["Color"] = df["Category"].map(COLOR_MAP)

# --- CHART 1: Horizontal Bar Chart ranked worst to best ---
fig1 = px.bar(
    df,
    x="AQI",
    y="City",
    orientation="h",
    color="Category",
    color_discrete_map=COLOR_MAP,
    title="Current AQI of Major Indian Cities",
    text="AQI"
)
fig1.update_layout(yaxis=dict(categoryorder="total ascending"))
fig1.write_html("data/chart1_bar.html")
print("Chart 1 saved!")

# --- CHART 2: Pie chart of how many cities in each category ---
category_counts = df["Category"].value_counts().reset_index()
category_counts.columns = ["Category", "Count"]
fig2 = px.pie(
    category_counts,
    names="Category",
    values="Count",
    color="Category",
    color_discrete_map=COLOR_MAP,
    title="Distribution of Air Quality Categories"
)
fig2.write_html("data/chart2_pie.html")
print("Chart 2 saved!")

# --- CHART 3: AQI gauge for each city ---
fig3 = make_subplots(
    rows=2, cols=5,
    specs=[[{"type": "indicator"}]*5]*2
)
for i, row in df.iterrows():
    r = (i // 5) + 1
    c = (i % 5) + 1
    fig3.add_trace(go.Indicator(
        mode="gauge+number",
        value=row["AQI"],
        title={"text": row["City"]},
        gauge={
            "axis": {"range": [0, 500]},
            "bar": {"color": row["Color"]},
            "steps": [
                {"range": [0, 50], "color": "#00e400"},
                {"range": [50, 100], "color": "#ffff00"},
                {"range": [100, 200], "color": "#ff7e00"},
                {"range": [200, 300], "color": "#ff0000"},
                {"range": [300, 400], "color": "#8f3f97"},
                {"range": [400, 500], "color": "#7e0023"},
            ]
        }
    ), row=r, col=c)
fig3.update_layout(title="AQI Gauges for All Cities")
fig3.write_html("data/chart3_gauges.html")
print("Chart 3 saved!")

print("\nAll charts saved in data/ folder!")