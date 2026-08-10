import streamlit as st
from PIL import Image

from ai.predict import load_model, predict
from config.settings import MODEL_PATH
from core.attacks import apply_attack
from core.image_analysis import calculate_mse, calculate_psnr, calculate_ssim
from core.database import log_history


def render_training_help():
    st.info(
        "The AI steganalysis model is not available yet. Generate a dataset with "
        "'python generate_dataset.py', train it with 'python ai/train.py', "
        "and then reload this page."
    )

ATTACKS = ["jpeg_compression", "resize", "gaussian_noise", "gaussian_blur", "brightness"]


@st.cache_resource
def get_model():
    if not MODEL_PATH.exists():
        return None
    return load_model(MODEL_PATH)


def render():
    st.title("🧪 AI Steganalysis + Attack Lab")
    st.sidebar.subheader("Analysis Mode")
    mode = st.sidebar.radio("Choose", ["AI Steganalysis", "Attack Lab"])

    model = get_model()

    if mode == "AI Steganalysis":
        st.header("Inspect an image with the steganalysis model")
        uploaded = st.file_uploader("Upload image", type=["png", "jpg", "jpeg", "bmp"])

        if uploaded:
            image = Image.open(uploaded).convert("RGB")
            st.image(image, caption="Uploaded image", use_column_width=True)

            if model is None:
                render_training_help()
            elif st.button("Analyze"):
                result = predict(image, model)
                label = result["label"]
                confidence = result["confidence"] * 100

                if label == "STEGO":
                    st.error("⚠ Stego image detected")
                else:
                    st.success("✓ Cover image detected")

                st.metric("Prediction confidence", f"{confidence:.2f}%")
                st.write("Probability score:", f"{result['probability']:.4f}")

                log_history(
                    operation="ai_steganalysis",
                    filename=getattr(uploaded, "name", "uploaded_image"),
                    ai_label=label,
                    ai_confidence=result["confidence"],
                    notes="AI steganalysis prediction",
                )

    else:
        st.header("Attack Laboratory")
        image_file = st.file_uploader("Upload image for attack", type=["png", "jpg", "jpeg", "bmp"])
        attack = st.selectbox("Attack type", ATTACKS)
        intensity = st.slider("Attack intensity", 1, 10, 5)

        if st.button("Run attack"):
            if not image_file:
                st.error("Image is required.")
            else:
                image = Image.open(image_file).convert("RGB")
                result = apply_attack(image, attack, intensity)
                st.image(result, caption=f"{attack} result", use_column_width=True)

                mse = calculate_mse(image, result)
                psnr = calculate_psnr(image, result)
                ssim = calculate_ssim(image, result)

                st.markdown("### Attack impact")
                col1, col2, col3 = st.columns(3)
                col1.metric("MSE", f"{mse:.4f}")
                col2.metric("PSNR", f"{psnr:.4f}")
                col3.metric("SSIM", f"{ssim:.4f}")

                log_history(
                    operation="attack",
                    filename=getattr(image_file, "name", "uploaded_image"),
                    attack=attack,
                    mse=mse,
                    psnr=psnr,
                    ssim=ssim,
                    notes=f"Attack {attack} intensity {intensity}",
                )


render()
