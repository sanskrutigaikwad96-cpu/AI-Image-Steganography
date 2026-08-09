import argparse
import random
from pathlib import Path

from PIL import Image

from core.crypto import encrypt_message
from core.steganography import embed_data
from utils.validators import validate_image


BASE_DIR = Path("data")
RAW_DIR = BASE_DIR / "raw"
SPLIT_CONFIG = {
    "train": 0.70,
    "validation": 0.15,
    "test": 0.15,
}
DEFAULT_PAYLOAD_SIZES = [256, 512, 1024, 2048, 4096]
DEFAULT_PASSWORD = "stegai-dataset-password"


def make_output_dirs():
    for split in SPLIT_CONFIG:
        (BASE_DIR / split / "cover").mkdir(parents=True, exist_ok=True)
        (BASE_DIR / split / "stego").mkdir(parents=True, exist_ok=True)


def split_sources(source_files, seed=42):
    random.Random(seed).shuffle(source_files)
    total = len(source_files)
    train_count = int(total * SPLIT_CONFIG["train"])
    validation_count = int(total * SPLIT_CONFIG["validation"])
    test_count = total - train_count - validation_count

    train_files = source_files[:train_count]
    validation_files = source_files[train_count:train_count + validation_count]
    test_files = source_files[train_count + validation_count:]

    return {
        "train": train_files,
        "validation": validation_files,
        "test": test_files,
    }


def load_sources():
    if not RAW_DIR.exists():
        raise FileNotFoundError(f"Raw images not found: {RAW_DIR.resolve()}")

    files = sorted(
        [p for p in RAW_DIR.iterdir() if p.is_file() and p.suffix.lower() in {".png", ".jpg", ".jpeg", ".bmp"}]
    )
    return files


def generate_payload(size):
    return random.randbytes(size)


def save_cover(image, path):
    image.save(path, format="PNG")


def generate_stego(image, payload, password, path):
    encrypted_payload = encrypt_message(payload, password)
    stego_image = embed_data(image, encrypted_payload, password)
    stego_image.save(path, format="PNG")


def create_dataset(payload_sizes, password, seed):
    source_files = load_sources()
    if not source_files:
        raise ValueError(f"No source images found in {RAW_DIR}")

    make_output_dirs()
    splits = split_sources(source_files, seed=seed)

    for split_name, files in splits.items():
        cover_dir = BASE_DIR / split_name / "cover"
        stego_dir = BASE_DIR / split_name / "stego"

        for idx, source_path in enumerate(files, start=1):
            try:
                with Image.open(source_path) as image_file:
                    image_file.verify()

                with Image.open(source_path) as image:
                    image = image.convert("RGB")

                    cover_name = f"cover_{idx:04d}.png"
                    cover_path = cover_dir / cover_name
                    save_cover(image, cover_path)

                    for payload_size in payload_sizes:
                        if payload_size <= 0:
                            continue

                        payload = generate_payload(payload_size)
                        stego_name = f"stego_{idx:04d}_{payload_size}B.png"
                        stego_path = stego_dir / stego_name

                        try:
                            generate_stego(image, payload, password, stego_path)
                        except ValueError as exc:
                            print(
                                f"Skipped stego variant {stego_name} for {source_path.name}: {exc}"
                            )
            except Exception as exc:
                print(f"Skipping {source_path}: {exc}")

    print("Dataset generation complete.")
    print("Split counts:")
    for split_name, files in splits.items():
        print(f"  {split_name}: {len(files)} source images")


def parse_args():
    parser = argparse.ArgumentParser(
        description="Generate a cover/stego dataset from raw images for StegaAI training."
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=42,
        help="Random seed for dataset split reproducibility."
    )
    parser.add_argument(
        "--password",
        default=DEFAULT_PASSWORD,
        help="Password used for encrypting generated payloads."
    )
    parser.add_argument(
        "--payload-sizes",
        nargs="+",
        type=int,
        default=DEFAULT_PAYLOAD_SIZES,
        help="Payload sizes in bytes to generate for each source image."
    )
    return parser.parse_args()


def main():
    args = parse_args()
    create_dataset(args.payload_sizes, args.password, args.seed)


if __name__ == "__main__":
    main()
