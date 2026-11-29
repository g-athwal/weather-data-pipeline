import sqlite3
import pandas as pd
import streamlit as st

st.set_page_config(page_title="US Weather Pipeline", layout="wide")
st.title("Multi-City Weather Telemetry Dashboard")

# Connect to SQLite database
conn = sqlite3.connect("us_weather.db")
df = pd.read_sql_query("SELECT * FROM city_weather", conn)
conn.close()

if df.empty:
    st.warning("No data found yet. Run pipeline.py first!")
    st.stop()

# Most recent reading for each city
latest_time = df["timestamp"].max()
latest_df = df[df["timestamp"] == latest_time].copy()

st.caption(f"Last updated: {latest_time} | Total records logged: {len(df)}")

# Interactive Map & Temperature Bar Chart side-by-side
col1, col2 = st.columns(2)

with col1:
    st.subheader("Tracked Cities Map")
    # Streamlit's st.map automatically looks for 'lat' and 'lon' columns
    st.map(latest_df[["lat", "lon"]])

with col2:
    st.subheader("Current Temperature (°F)")
    chart_data = latest_df.set_index("city")["temp_f"]
    st.bar_chart(chart_data)

# 4. City History Filter & Raw Data Table
st.subheader("Historical Trend by City")
selected_city = st.selectbox("Choose a city to inspect:", df["city"].unique())
city_history = df[df["city"] == selected_city].sort_values("timestamp")
st.line_chart(city_history.set_index("timestamp")["temp_f"])

st.subheader("Latest Readings Table")
st.dataframe(latest_df[["city", "temp_f", "humidity_pct", "wind_mph"]], use_container_width=True)
