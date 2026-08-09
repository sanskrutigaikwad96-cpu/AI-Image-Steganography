import io

import streamlit as st
from PIL import Image

from core.crypto import decrypt_message, encrypt_message
from core.image_analysis import analyze_image
from core.steganography import embed_data, extract_data
from core.database import log_history


def render():
    st.title("🔐 Encode / Decode")

    st.sidebar.subheader("Operation")
    mode = st.sidebar.radio("Mode", ["Encode message", "Decode message"])

    if mode == "Encode message":
        st.header("Encode a secret message into an image")
        cover_file = st.file_uploader("Upload a cover image", type=["png", "jpg", "jpeg", "bmp"])
        message = st.text_area("Secret message to hide")
        password = st.text_input("Password", type="password")
        output_name = st.text_input("Output filename", value="stego_output.png")

        if st.button("Encode"):
            if not cover_file or not message or not password:
                st.error("Cover image, message, and password are required.")
            else:
                cover_image = Image.open(cover_file).convert("RGB")
                payload = encrypt_message(message, password)
                stego_image = embed_data(cover_image, payload, password)
                metrics = analyze_image(cover_image, stego_image)

                buffer = io.BytesIO()
                stego_image.save(buffer, format="PNG")
                buffer.seek(0)

                st.success("Message encoded successfully.")
                st.image(stego_image, caption="Stego image", use_column_width=True)

                c1, c2, c3 = st.columns(3)
                c1.metric("MSE", f"{metrics['mse']:.6f}")
                c2.metric("PSNR", f"{metrics['psnr']:.2f} dB")
                c3.metric("SSIM", f"{metrics['ssim']:.4f}")

                st.download_button(
                    "Download Stego Image",
                    data=buffer.getvalue(),
                    file_name=output_name,
                    mime="image/png",
                )

                log_history(
                    operation="encode",
                    filename=output_name,
                    payload_size=len(payload),
                    encryption="AES-256-GCM",
                    mse=metrics["mse"],
                    psnr=metrics["psnr"],
                    ssim=metrics["ssim"],
                    notes="Encoded secret message into cover image",
                )

    else:
        st.header("Decode a hidden message from an image")
        stego_file = st.file_uploader("Upload a stego image", type=["png", "jpg", "jpeg", "bmp"])
        password = st.text_input("Password", type="password")

        if st.button("Decode"):
            if not stego_file or not password:
                st.error("Stego image and password are required.")
            else:
                stego_image = Image.open(stego_file).convert("RGB")
                try:
                    payload = extract_data(stego_image, password)
                    message = decrypt_message(payload, password)
                    st.success("Message decoded successfully.")
                    st.code(message)

                    log_history(
                        operation="decode",
                        filename=getattr(stego_file, "name", "uploaded_image"),
                        payload_size=len(payload),
                        encryption="AES-256-GCM",
                        notes="Decoded hidden message from stego image",
                    )
                except Exception:
                    st.error("Failed to decode. Check the image and password.")


render()
