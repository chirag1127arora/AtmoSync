import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="AtmoSync Micro-Climate Arbitrage Analytics", layout="wide")

st.title("AtmoSync Micro-Climate Arbitrage Analytics Dashboard")
st.caption("Temperature excursion tracking, custody integrity & shipment risk scoring")

@st.cache_data
def load_data():
    master = pd.read_csv("atmosync_master_cleaned.csv", parse_dates=["read_at"])
    kpis = pd.read_csv("atmosync_shipment_kpis.csv")
    return master, kpis

master_df, kpi_df = load_data()

# Sidebar Filters
st.sidebar.header("Filters")
cargo_filter = st.sidebar.multiselect(
    "Select Cargo Type",
    options=kpi_df["cargo"].unique(),
    default=kpi_df["cargo"].unique()
)
risk_filter = st.sidebar.multiselect(
    "Risk Level",
    options=["Low", "Medium", "High"],
    default=["Low", "Medium", "High"]
)

filtered_kpis = kpi_df[
    (kpi_df["cargo"].isin(cargo_filter)) & (kpi_df["risk_level"].isin(risk_filter))
]
filtered_master = master_df[master_df["shipment_ref"].isin(filtered_kpis["shipment_ref"])]

# Top Metrics
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Shipments", len(filtered_kpis))
c2.metric("High Risk Shipments", int((filtered_kpis["risk_level"] == "High").sum()))
c3.metric("Avg Excursion (%)", f"{filtered_kpis['excursion_pct'].mean():.1f}%")
c4.metric("Anomalous Readings", int(filtered_master["is_anomaly"].sum()))

st.divider()

# Charts
col_left, col_right = st.columns(2)
with col_left:
    fig_risk = px.bar(
        filtered_kpis.sort_values("risk_score", ascending=False),
        x="shipment_ref",
        y="risk_score",
        color="risk_level",
        title="Shipment Risk Score Breakdown",
        color_discrete_map={"Low": "#2ca02c", "Medium": "#ff7f0e", "High": "#d62728"}
    )
    st.plotly_chart(fig_risk, use_container_width=True)

with col_right:
    fig_temp = px.scatter(
        filtered_master,
        x="read_at",
        y="temp_c",
        color=filtered_master["is_anomaly"].map({0: "Normal", 1: "Anomaly"}),
        title="Temperature Readings Over Time (Isolation Forest Anomalies)",
        hover_data=["shipment_ref", "cargo", "humidity_pct"]
    )
    fig_temp.add_hline(y=2.0, line_dash="dash", line_color="blue", annotation_text="Min Safe (2°C)")
    fig_temp.add_hline(y=8.0, line_dash="dash", line_color="red", annotation_text="Max Safe (8°C)")
    st.plotly_chart(fig_temp, use_container_width=True)

st.subheader("Shipment KPI Table")
st.dataframe(
    filtered_kpis[[
        "shipment_ref", "cargo", "pallets", "receiver_verdict",
        "avg_temp", "excursion_pct", "seal_broken_count", "risk_score", "risk_level"
    ]],
    use_container_width=True
)
