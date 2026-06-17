import streamlit as st
import requests

st.title("RAG Analytics Dashboard")

# Fetch analytics
analytics = requests.get("http://127.0.0.1:8000/analytics").json()

st.metric("Total Queries", analytics["total_queries"])
st.metric("Average Latency", f'{analytics["avg_latency"]} sec')
st.metric("Success Rate", f'{analytics["success_rate"]}%')
st.metric("Failed Queries", analytics["failed_queries"])