import streamlit as st
import pandas as pd
from database import fetch_alerts

st.set_page_config(page_title="Dark Web Monitor", layout="wide")

st.title("🕶️ Dark Web Monitoring Dashboard")

data = fetch_alerts()

if not data:
    st.success("No alerts found.")
else:
    df = pd.DataFrame(data, columns=["ID", "Alert"])

    st.subheader("🚨 Recent Alerts")
    st.dataframe(df)

    # Keyword analysis
    keyword_counts = {}

    for alert in df["Alert"]:
        words = alert.split()
        for word in words:
            keyword_counts[word] = keyword_counts.get(word, 0) + 1

    chart_df = pd.DataFrame(
        keyword_counts.items(), columns=["Keyword", "Count"]
    )

    st.subheader("📊 Keyword Frequency")
    st.bar_chart(chart_df.set_index("Keyword"))