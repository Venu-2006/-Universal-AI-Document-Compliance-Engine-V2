import json
import os
import streamlit as st


def show():

    st.title("📜 Validation History")

    st.markdown("---")

    if not os.path.exists("history"):

        st.info("No validation history found.")

        return

    files = sorted(
        os.listdir("history"),
        reverse=True
    )

    files = [f for f in files if f.endswith(".json")]

    if not files:

        st.info("No validation history found.")

        return

    for file in files:

        path = os.path.join("history", file)

        with open(path, encoding="utf-8") as f:

            report = json.load(f)

        score = report.get("overall_score", "-")

        status = report.get("status", "-")

        stats = report.get("statistics", {})

        with st.expander(file):

            col1, col2, col3 = st.columns(3)

            col1.metric("Score", score)

            col2.metric("Status", status)

            col3.metric(
                "Rules",
                stats.get("total_rules", 0)
            )

            st.json(report)