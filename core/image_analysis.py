import numpy as np

from skimage.metrics import structural_similarity


def calculate_mse(original, stego):
    original = np.asarray(original).astype(np.float64)
    stego = np.asarray(stego).astype(np.float64)

    mse = np.mean((original - stego) ** 2)
    return float(mse)


def calculate_psnr(original, stego):
    mse = calculate_mse(original, stego)

    if mse == 0:
        return float("inf")

    max_pixel = 255.0
    psnr = 10 * np.log10((max_pixel ** 2) / mse)
    return float(psnr)


def calculate_ssim(original, stego):
    original = np.asarray(original)
    stego = np.asarray(stego)

    score = structural_similarity(
        original,
        stego,
        channel_axis=2,
        data_range=255
    )

    return float(score)


def analyze_image(original, stego):
    return {
        "mse": calculate_mse(original, stego),
        "psnr": calculate_psnr(original, stego),
        "ssim": calculate_ssim(original, stego)
    }
