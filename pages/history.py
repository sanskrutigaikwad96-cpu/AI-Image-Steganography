import io

import pandas as pd
import streamlit as st

from core.database import fetch_history


def render():
    st.title("📜 History")
    st.subheader("Stored operation log")

    num_rows = st.slider("Rows to show", 5, 50, 20)
    search = st.text_input("Search by filename or operation")
    operation_filter = st.selectbox("Filter by operation", ["All", "encode", "decode", "ai_steganalysis", "attack", "quality_analysis"], index=0)

    history = fetch_history(limit=100)

    if not history:
        st.info("No history entries available.")
        return

    df = pd.DataFrame(history)
    df["created_at"] = pd.to_datetime(df["created_at"], errors="coerce")

    if search:
        query = search.lower()
        df = df[df.apply(lambda row: query in str(row).lower(), axis=1)]

    if operation_filter != "All":
        df = df[df["operation"] == operation_filter]

    df = df.head(num_rows)

    if df.empty:
        st.info("No entries matched the current filters.")
        return

    st.dataframe(df)

    csv_buffer = io.StringIO()
    df.to_csv(csv_buffer, index=False)
    st.download_button(
        "Export CSV",
        data=csv_buffer.getvalue(),
        file_name="stegai_history.csv",
        mime="text/csv",
    )


render()
