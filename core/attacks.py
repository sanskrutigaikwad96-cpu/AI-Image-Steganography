import cv2
import numpy as np
from PIL import Image


def jpeg_compression(image: Image.Image, quality=80):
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


def resize_image(image: Image.Image, scale=0.5):
    array = np.array(image.convert("RGB"))
    h, w = array.shape[:2]

    resized = cv2.resize(array, (int(w * scale), int(h * scale)))
    return Image.fromarray(resized)


def gaussian_noise(image: Image.Image, sigma=10):
    array = np.array(image.convert("RGB")).astype(np.float32)
    noise = np.random.normal(0, sigma, array.shape)

    noisy = np.clip(array + noise, 0, 255).astype(np.uint8)
    return Image.fromarray(noisy)


def blur_image(image: Image.Image, kernel_size=5):
    array = np.array(image.convert("RGB"))
    blurred = cv2.GaussianBlur(array, (kernel_size, kernel_size), 0)
    return Image.fromarray(blurred)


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

    raise ValueError(f"Unknown attack type: {attack}")
