
import streamlit as st
import pandas as pd
import json
from pathlib import Path

st.set_page_config(
    page_title="Mini SIEM Dashboard",
    page_icon="🔐",
    layout="wide"
)

LOG_FILE = Path("reports/login_events.csv")
ALERT_FILE = Path("reports/security_alerts.json")

st.title("🔐 Security Operations Dashboard")
st.caption("Mini SIEM | Authentication Monitoring")

# Load event data
if not LOG_FILE.exists() or not ALERT_FILE.exists():
    st.error("Reports not found. Run python3 main.py first.")
    st.stop()

events = pd.read_csv(LOG_FILE)

with ALERT_FILE.open("r", encoding="utf-8") as file:
    alerts = json.load(file)

# Summary metrics
total_events = len(events)
failed = (events["type"] == "FAILED_LOGIN").sum()
successful = (events["type"] == "SUCCESSFUL_LOGIN").sum()

critical = sum(
    alert["severity"] == "CRITICAL" for alert in alerts
)

high = sum(
    alert["severity"] == "HIGH" for alert in alerts
)

st.subheader("Security Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Events", total_events)
c2.metric("Failed Logins", int(failed))
c3.metric("Successful Logins", int(successful))
c4.metric("Security Alerts", len(alerts))

st.divider()

# Login analytics
left, right = st.columns(2)

with left:
    st.subheader("Authentication Activity")

    activity = pd.DataFrame({
        "Event": ["Failed Login", "Successful Login"],
        "Count": [int(failed), int(successful)]
    })

    st.bar_chart(
        activity.set_index("Event"),
        y="Count"
    )

with right:
    st.subheader("Alert Severity")

    severity_data = pd.DataFrame({
        "Severity": ["HIGH", "CRITICAL"],
        "Count": [high, critical]
    })

    st.bar_chart(
        severity_data.set_index("Severity"),
        y="Count"
    )

st.divider()

# IP monitoring
st.subheader("Source IP Monitoring")

if not events.empty:
    ip_activity = (
        events.groupby(["ip", "type"])
        .size()
        .unstack(fill_value=0)
        .reset_index()
    )

    st.dataframe(ip_activity, use_container_width=True)
else:
    st.info("No authentication events available.")

# Security alerts
st.subheader("🚨 Security Alerts")

if alerts:
    alert_df = pd.DataFrame(alerts)
    st.dataframe(alert_df, use_container_width=True)
else:
    st.success("No suspicious activity detected.")

# Event details
st.subheader("Authentication Event Details")
st.dataframe(events, use_container_width=True)

# Download reports
st.subheader("Export Reports")

col1, col2 = st.columns(2)

with col1:
    st.download_button(
        "Download Login Events CSV",
        data=LOG_FILE.read_bytes(),
        file_name="login_events.csv",
        mime="text/csv"
    )

with col2:
    st.download_button(
        "Download Security Alerts JSON",
        data=ALERT_FILE.read_bytes(),
        file_name="security_alerts.json",
        mime="application/json"
    )

st.caption("Mini SIEM | Educational cybersecurity project")
