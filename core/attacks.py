import io

import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

try:
    import cv2
except Exception:  # pragma: no cover - environment-dependent
    cv2 = None


def jpeg_compression(image: Image.Image, quality=80):
    if cv2 is not None:
        array = np.array(image.convert("RGB"))

        success, encoded = cv2.imencode(
            ".jpg",
            array,
            [cv2.IMWRITE_JPEG_QUALITY, quality]
        )

        if not success:
            raise ValueError("JPEG compression failed.")

        decoded = cv2.imdecode(encoded, cv2.IMREAD_COLOR)
        decoded = cv2.cvtColor(decoded, cv2.COLOR_BGR2RGB)

        return Image.fromarray(decoded)

    buffer = io.BytesIO()
    image.convert("RGB").save(buffer, format="JPEG", quality=quality)
    buffer.seek(0)
    return Image.open(buffer).convert("RGB")


def resize_image(image: Image.Image, scale=0.5):
    if cv2 is not None:
        array = np.array(image.convert("RGB"))
        h, w = array.shape[:2]

        resized = cv2.resize(array, (int(w * scale), int(h * scale)))
        return Image.fromarray(resized)

    width, height = image.size
    new_size = (max(1, int(width * scale)), max(1, int(height * scale)))
    return image.resize(new_size, Image.Resampling.BILINEAR)


def gaussian_noise(image: Image.Image, sigma=10):
    array = np.array(image.convert("RGB")).astype(np.float32)
    noise = np.random.normal(0, sigma, array.shape)

    noisy = np.clip(array + noise, 0, 255).astype(np.uint8)
    return Image.fromarray(noisy)


def blur_image(image: Image.Image, kernel_size=5):
    if cv2 is not None:
        array = np.array(image.convert("RGB"))
        blurred = cv2.GaussianBlur(array, (kernel_size, kernel_size), 0)
        return Image.fromarray(blurred)

    radius = max(0.5, kernel_size / 2.0)
    return image.filter(ImageFilter.GaussianBlur(radius=radius))


def brightness_adjust(image: Image.Image, factor=1.2):
    enhancer = ImageEnhance.Brightness(image.convert("RGB"))
    return enhancer.enhance(factor)


def apply_attack(image: Image.Image, attack: str, intensity: int):
    attack = attack.lower()

    if attack == "jpeg_compression":
        quality = max(10, 100 - intensity * 8)
        return jpeg_compression(image, quality)
    if attack == "resize":
        scale = max(0.2, 1.0 - intensity * 0.08)
        return resize_image(image, scale)
    if attack == "gaussian_noise":
        sigma = intensity * 4
        return gaussian_noise(image, sigma)
    if attack == "gaussian_blur":
        kernel = min(31, max(3, intensity * 2 + 1))
        return blur_image(image, kernel)
    if attack == "brightness":
        factor = 1.0 + (intensity * 0.1)
        return brightness_adjust(image, factor)

    raise ValueError(f"Unknown attack type: {attack}")
