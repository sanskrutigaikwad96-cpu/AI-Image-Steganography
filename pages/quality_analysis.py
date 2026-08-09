import streamlit as st
from PIL import Image

from core.image_analysis import analyze_image
from core.database import log_history


def render():
    st.title("📊 Quality Analysis")
    st.subheader("Compare original and stego images")

    original_file = st.file_uploader("Upload original cover image", type=["png", "jpg", "jpeg", "bmp"], key="original_quality")
    stego_file = st.file_uploader("Upload stego image", type=["png", "jpg", "jpeg", "bmp"], key="stego_quality")

    if original_file and stego_file:
        original = Image.open(original_file).convert("RGB")
        stego = Image.open(stego_file).convert("RGB")

        if original.size != stego.size:
            st.error("Original and stego images must have the same dimensions.")
            return

        metrics = analyze_image(original, stego)

        st.image([original, stego], caption=["Original", "Stego"], width=320)
        c1, c2, c3 = st.columns(3)
        c1.metric("MSE", f"{metrics['mse']:.6f}")
        c2.metric("PSNR", f"{metrics['psnr']:.2f} dB")
        c3.metric("SSIM", f"{metrics['ssim']:.4f}")

        log_history(
            operation="quality_analysis",
            filename=getattr(original_file, "name", "original_image"),
            mse=metrics["mse"],
            psnr=metrics["psnr"],
            ssim=metrics["ssim"],
            notes="Compared original and stego images for quality metrics",
        )


render()
