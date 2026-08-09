from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_DIR = BASE_DIR / "models"
UPLOAD_DIR = BASE_DIR / "uploads"
OUTPUT_DIR = BASE_DIR / "outputs"

MODEL_PATH = MODEL_DIR / "steganalysis_cnn.pth"
DB_PATH = BASE_DIR / "history.db"
MAX_IMAGE_SIZE_MB = 20

SUPPORTED_FORMATS = [
    "png",
    "jpg",
    "jpeg",
    "bmp"
]

PBKDF2_ITERATIONS = 310_000
SALT_SIZE = 16
NONCE_SIZE = 12
