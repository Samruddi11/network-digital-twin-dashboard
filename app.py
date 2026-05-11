import streamlit as st
import pandas as pd
import plotly.express as px

# Page setup
st.set_page_config(page_title="Network Digital Twin", layout="wide")

# UI Styling
st.markdown("""
<style>
.main {
    background-color: #0E1117;
    color: white;
}

h1, h2, h3 {
    color: #00FFAA;
}

[data-testid="metric-container"] {
    background-color: #1E1E1E;
    border: 1px solid #00FFAA;
    padding: 15px;
    border-radius: 12px;
}

.stAlert {
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

# Title
st.title("🌐 Network Digital Twin Dashboard")
st.markdown("---")

# Load CSV
df = pd.read_csv("data/network_kpi.csv")
df = df.sort_values("time_step")

# Show dataset
st.subheader("📂 NS3 Network Dataset")
st.dataframe(df)

st.markdown("---")

# Latest row
latest = df.iloc[-1]

# KPI Cards
st.subheader("📊 Current Network KPIs")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Latency", f"{latest['latency_ms']} ms")

with col2:
    st.metric("Packet Loss", f"{latest['packet_loss_percent']} %")

with col3:
    st.metric("Throughput", f"{latest['throughput_mbps']} Mbps")

with col4:
    st.metric("Utilization", f"{latest['utilization_percent']} %")

st.markdown("---")

# Graphs
st.subheader("📈 Network Performance Graphs")

sample_df = df.groupby("time_step", as_index=False)[
    ["latency_ms", "packet_loss_percent", "throughput_mbps", "utilization_percent"]
].mean()

fig1 = px.line(sample_df, x="time_step", y="latency_ms", title="Latency Over Time")
st.plotly_chart(fig1, use_container_width=True)

fig2 = px.line(sample_df, x="time_step", y="packet_loss_percent", title="Packet Loss Over Time")
st.plotly_chart(fig2, use_container_width=True)

fig3 = px.line(sample_df, x="time_step", y="throughput_mbps", title="Throughput Over Time")
st.plotly_chart(fig3, use_container_width=True)

fig4 = px.line(sample_df, x="time_step", y="utilization_percent", title="Utilization Over Time")
st.plotly_chart(fig4, use_container_width=True)

st.markdown("---")

# What-if analysis
st.subheader("🧠 What-If Analysis")

bandwidth = st.slider("Bandwidth (Mbps)", 10, 100, 50)
users = st.slider("Number of Active Users", 10, 500, 100)

predicted_latency = 100 - bandwidth + (users * 0.05)
predicted_packetloss = users / bandwidth

st.write("### Predicted Results")
st.error(f"Predicted Latency: {predicted_latency:.2f} ms")
st.warning(f"Predicted Packet Loss: {predicted_packetloss:.2f}%")

st.markdown("---")

# Alert Section
st.subheader("🚨 Network Status Alert")

if latest["utilization_percent"] > 80 or latest["packet_loss_percent"] > 2:
    st.error("⚠️ High congestion risk detected!")
else:
    st.success("✅ Network is running normally")

st.markdown("---")

st.success("✅ Network Digital Twin Dashboard Running Successfully")