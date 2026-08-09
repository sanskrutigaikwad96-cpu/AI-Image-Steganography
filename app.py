import streamlit as st

st.set_page_config(page_title="StegaAI", page_icon="🔐", layout="wide")

st.markdown(
    """
    <style>
    .main {
        background-color: #070b16;
        color: #e5e7eb;
    }
    .stButton>button {
        background-color: #2563eb;
        color: white;
    }
    .stFileUploader div {
        background-color: #111827;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🔐 StegaAI")
st.write(
    "StegaAI is now organized as a multipage Streamlit application. Use the left sidebar to open dedicated pages for each workflow."
)

st.markdown("---")

st.subheader("Available pages")
st.markdown(
    """
- **Dashboard** — review system metrics, pipeline, and recent history
- **Encode / Decode** — encrypt messages, embed them into images, or recover hidden secrets
- **AI Steganalysis + Attack Lab** — classify images and simulate steganography attacks
- **History** — browse persistent operation logs
- **Quality Analysis** — compare original and stego image fidelity
    """
)

st.info("If you do not see the sidebar, open the Streamlit page menu and choose 'Show sidebar'.")
