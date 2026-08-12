import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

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

# MySQL Database Configuration
MYSQL_CONFIG = {
    "host": os.getenv("MYSQL_HOST", "localhost"),
    "user": os.getenv("MYSQL_USER", "root"),
    "password": os.getenv("MYSQL_PASSWORD", "sanskruti@2008"),
    "database": os.getenv("MYSQL_DATABASE", "steganography_db"),
    "port": int(os.getenv("MYSQL_PORT", 3306)),
    "autocommit": True,
    "use_unicode": True,
    "charset": "utf8mb4",
}
