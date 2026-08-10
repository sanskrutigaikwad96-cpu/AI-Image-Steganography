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
st.markdown(
    """
    StegaAI is a complete AI-powered image steganography platform that combines
    encryption, adaptive embedding, quality analysis, and CNN-based steganalysis in one workflow.
    """
)

st.markdown("---")

col1, col2, col3 = st.columns(3)
col1.metric("Core workflow", "Encode / Decode")
col2.metric("Security", "AES-256-GCM")
col3.metric("AI", "Steganalysis CNN")

st.markdown("---")

st.subheader("Available modules")
st.markdown(
    """
- **Dashboard** — review system metrics, pipeline status, and recent operation history
- **Encode / Decode** — encrypt messages, hide them in images, and recover secrets with a password
- **AI Steganalysis + Attack Lab** — classify images and simulate JPEG, noise, blur, resize, and brightness attacks
- **Quality Analysis** — compute MSE, PSNR, and SSIM between original and stego images
- **History** — inspect saved operations and export the log as CSV
    """
)

st.success("The application is ready for end-to-end demos: upload an image, encode a message, run AI analysis, and inspect quality metrics.")
st.info("If you do not see the sidebar, open the Streamlit page menu and choose 'Show sidebar'.")
