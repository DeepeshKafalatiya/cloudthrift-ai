# app.py
import streamlit as st
from mock_data import get_aws_metrics
from analyzer import generate_optimization_report

# Setup the webpage layout
st.set_page_config(page_title="CloudThrift AI", page_icon="☁️", layout="wide")

st.title("☁️ CloudThrift AI: Cloud Cost Optimization Agent")
st.markdown("### *Stop wasting money on your AWS Cloud Infrastructure*")
st.markdown("---")

# Get our cloud data table
df = get_aws_metrics()

# Create two side-by-side sections on the screen
left_side, right_side = st.columns([2, 3], gap="large")

with left_side:
    st.subheader("📊 Live Infrastructure Health")
    
    # KPIs across the top
    m1, m2 = st.columns(2)
    m1.metric(label="Monitored Resources", value=len(df))
    m2.metric(label="Current Monthly Cost Runrate", value=f"${df['MonthlyCost'].sum():.2f}")
    
    st.write("#### Active Asset Log")
    st.dataframe(df, use_container_width=True)

with right_side:
    st.subheader("🤖 AI Agent Recommendations")
    st.write("Click below to pass telemetry metrics to the CloudThrift Engine.")
    
    # When this button is clicked, show the report
    if st.button("🚀 Run Cloud Analytics Optimizer", type="primary", use_container_width=True):
        with st.spinner("Analyzing CPU metrics and storage logs..."):
            df_string = df.to_string(index=False)
            report = generate_optimization_report(df_string)
            st.success("Analysis Complete!")
            st.markdown(report)