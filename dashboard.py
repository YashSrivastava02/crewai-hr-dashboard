import streamlit as st
import pandas as pd
import requests
import os
from dotenv import load_dotenv
from crew_agents import run_crew_workflow

load_dotenv()
MCP_SERVER_URL = os.getenv("MCP_SERVER_URL", "http://localhost:8000")

st.title("HR Data Management & Analytics Dashboard")

uploaded_file = st.file_uploader("Upload HR Data (CSV or Excel)", type=["csv", "xlsx"])

if uploaded_file:
    file_path = f"temp_{uploaded_file.name}"
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    st.success("File uploaded successfully!")

    # Call Crew AI workflow
    report = run_crew_workflow(file_path)
    st.subheader("AI-Generated HR Insights & Recommendations")
    st.write(report)

    # Load and show data
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(file_path)
    else:
        df = pd.read_excel(file_path)
    st.subheader("Raw HR Data")
    st.dataframe(df)

    # Show department stats
    if "Department" in df.columns:
        stats = requests.post(
            f"{MCP_SERVER_URL}/employee_stats", json=df.to_dict()
        ).json()
        st.subheader("Department-wise Statistics")
        st.write(stats)

    st.download_button("Export Insights", data=str(report), file_name="hr_insights.txt")
