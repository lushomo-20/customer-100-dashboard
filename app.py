from pathlib import Path

import pandas as pd
import streamlit as st

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "customers-100-cleaned.csv"
RAW_PATH = BASE_DIR / "data" / "customers-100.csv"

st.set_page_config(page_title="Customer 100 Dashboard", layout="wide")

@st.cache_data
def load_data() -> pd.DataFrame:
    path = DATA_PATH if DATA_PATH.exists() else RAW_PATH
    df = pd.read_csv(path).fillna(0)
    if "Subscription Date" in df.columns:
        df["Subscription Date"] = pd.to_datetime(df["Subscription Date"], errors="coerce")
    return df

df = load_data()

st.title("Customer 100 Dashboard")

metric_cols = st.columns(4)
metric_cols[0].metric("Customers", f"{len(df):,}")
metric_cols[1].metric("Countries", f"{df['Country'].nunique():,}")
metric_cols[2].metric("Cities", f"{df['City'].nunique():,}")
metric_cols[3].metric("Companies", f"{df['Company'].nunique():,}")

countries = sorted(df["Country"].dropna().astype(str).unique())
selected_countries = st.multiselect("Country", countries, default=countries[:10])
filtered = df[df["Country"].astype(str).isin(selected_countries)] if selected_countries else df

left, right = st.columns(2)

with left:
    st.subheader("Customers by Country")
    country_counts = filtered["Country"].value_counts().head(15)
    st.bar_chart(country_counts)

with right:
    st.subheader("Subscriptions Over Time")
    timeline = (
        filtered.dropna(subset=["Subscription Date"])
        .assign(Month=lambda x: x["Subscription Date"].dt.to_period("M").dt.to_timestamp())
        .groupby("Month")
        .size()
        .rename("Customers")
    )
    st.line_chart(timeline)

st.subheader("Customer Records")
st.dataframe(filtered, use_container_width=True, hide_index=True)
