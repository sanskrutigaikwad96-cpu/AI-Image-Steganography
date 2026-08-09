import streamlit as st


def card(title: str, value: str, icon: str = None):
    if icon:
        st.markdown(f"### {icon} {title}")
    else:
        st.markdown(f"### {title}")

    st.markdown(f"#### {value}")
