import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from src.fetch_data import fetch_all_cities

COLOR_MAP = {
    "Good": "#00e400",
    "Moderate": "#ffff00",
    "Poor": "#ff7e00",
    "Unhealthy": "#ff0000",
    "Severe": "#8f3f97",
    "Hazardous": "#7e0023"
}

def get_category(aqi):
    if aqi <= 50: return "Good"
    elif aqi <= 100: return "Moderate"
    elif aqi <= 200: return "Poor"
    elif aqi <= 300: return "Unhealthy"
    elif aqi <= 400: return "Severe"
    else: return "Hazardous"

# --- PAGE CONFIG ---
st.set_page_config(
    page_title="India AQI Dashboard",
    page_icon="🌫️",
    layout="wide"
)

st.title("🌫️ Air Quality Index Dashboard — Major Indian Cities")
st.markdown("Real-time AQI data fetched live from WAQI API")

# --- FETCH OR LOAD DATA ---
col_btn, col_time = st.columns([1, 4])
with col_btn:
    refresh = st.button("🔄 Refresh Live Data")

if refresh:
    with st.spinner("Fetching live data..."):
        df = fetch_all_cities()
        df["Category"] = df["AQI"].apply(get_category)
        df = df.sort_values("AQI", ascending=False).reset_index(drop=True)
else:
    df = pd.read_csv("data/aqi_analyzed.csv")

# --- TOP METRICS ---
st.markdown("---")
col1, col2, col3, col4 = st.columns(4)
col1.metric("🏭 Most Polluted", df.iloc[0]["City"], f"AQI {df.iloc[0]['AQI']}")
col2.metric("🌿 Cleanest City", df.iloc[-1]["City"], f"AQI {df.iloc[-1]['AQI']}")
col3.metric("📊 Average AQI", f"{df['AQI'].mean():.1f}")
col4.metric("🏙️ Cities Tracked", len(df))

st.markdown("---")

# --- CHART 1: Bar Chart ---
st.subheader("AQI by City")
fig1 = px.bar(
    df,
    x="AQI", y="City",
    orientation="h",
    color="Category",
    color_discrete_map=COLOR_MAP,
    text="AQI"
)
fig1.update_layout(yaxis=dict(categoryorder="total ascending"), height=400)
st.plotly_chart(fig1, use_container_width=True)

# --- CHART 2 & 3 side by side ---
col_a, col_b = st.columns(2)

with col_a:
    st.subheader("Category Distribution")
    category_counts = df["Category"].value_counts().reset_index()
    category_counts.columns = ["Category", "Count"]
    fig2 = px.pie(
        category_counts,
        names="Category",
        values="Count",
        color="Category",
        color_discrete_map=COLOR_MAP
    )
    st.plotly_chart(fig2, use_container_width=True)

with col_b:
    st.subheader("AQI Ranking Table")
    df["Rank"] = df.index + 1
    df["Color"] = df["Category"].map(COLOR_MAP)
    st.dataframe(
        df[["Rank", "City", "AQI", "Category"]],
        use_container_width=True,
        hide_index=True
    )

# --- GAUGES ---
st.subheader("AQI Gauges")
fig3 = make_subplots(rows=2, cols=5, specs=[[{"type": "indicator"}]*5]*2)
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
fig3.update_layout(height=500)
st.plotly_chart(fig3, use_container_width=True)

# --- FOOTER ---
st.markdown("---")
st.markdown("Built with Python, Pandas, Plotly & Streamlit")