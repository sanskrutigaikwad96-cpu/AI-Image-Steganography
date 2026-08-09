from PIL import Image

SUPPORTED = {"PNG", "JPEG", "BMP"}


def validate_image(uploaded_file):
    try:
        image = Image.open(uploaded_file)
        image.verify()

        uploaded_file.seek(0)
        image = Image.open(uploaded_file)

        if image.format not in SUPPORTED:
            raise ValueError("Unsupported image format.")

        return True

    except Exception as e:
        raise ValueError(f"Invalid image: {e}")
