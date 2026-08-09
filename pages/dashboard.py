import streamlit as st

from core.database import fetch_history


def render():
    st.title("📊 Dashboard")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Encryption", "AES-256-GCM")
    c2.metric("Steganography", "Adaptive LSB")
    c3.metric("AI Model", "CNN")
    c4.metric("Analysis", "PSNR / SSIM")

    st.markdown("---")
    st.subheader("System Pipeline")
    st.code(
        """
Cover Image
     ↓
Image Analysis
     ↓
Secret Message
     ↓
AES-256-GCM Encryption
     ↓
Adaptive Embedding
     ↓
Stego Image
     ↓
Quality Analysis
     ↓
CNN Steganalysis
        """
    )

    st.markdown("---")
    st.subheader("Recent Operation History")
    history = fetch_history(10)

    if history:
        for item in history:
            with st.expander(f"{item['operation']} — {item['created_at']}"):
                st.write(item)
    else:
        st.info("No history available yet.")


render()
