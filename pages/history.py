import streamlit as st
import pandas as pd

from core.database import fetch_history


def render():
    st.title("📜 History")
    st.subheader("Stored operation log")

    num_rows = st.slider("Rows to show", 5, 50, 20)
    history = fetch_history(limit=num_rows)

    if not history:
        st.info("No history entries available.")
        return

    df = pd.DataFrame(history)
    df["created_at"] = pd.to_datetime(df["created_at"])
    st.dataframe(df)


render()
