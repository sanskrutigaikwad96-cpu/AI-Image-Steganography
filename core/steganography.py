import hashlib

import numpy as np
from PIL import Image

MAGIC = b"STEG"
HEADER_SIZE = 8


def bytes_to_bits(data: bytes):
    bits = []

    for byte in data:
        for i in range(7, -1, -1):
            bits.append((byte >> i) & 1)

    return bits


def bits_to_bytes(bits):
    result = bytearray()

    for i in range(0, len(bits), 8):
        byte = 0

        for bit in bits[i:i + 8]:
            byte = (byte << 1) | bit

        result.append(byte)

    return bytes(result)


def calculate_texture(image_array):
    gray = np.mean(image_array[:, :, :3], axis=2).astype(np.float32)

    gx = np.abs(np.diff(gray, axis=1, prepend=gray[:, :1]))
    gy = np.abs(np.diff(gray, axis=0, prepend=gray[:1, :]))

    texture = gx + gy

    return texture


def generate_positions(image_array: np.ndarray, password: str):
    total = image_array.size

    seed_bytes = hashlib.sha256(password.encode("utf-8")).digest()
    seed = int.from_bytes(seed_bytes[:8], "big")

    rng = np.random.default_rng(seed)
    positions = np.arange(total, dtype=np.int64)
    rng.shuffle(positions)

    return positions


def get_embedding_positions(image_array: np.ndarray):
    texture = calculate_texture(image_array)
    flat_scores = texture.flatten()
    positions = np.argsort(flat_scores)[::-1]
    return positions


def create_payload(encrypted_data: bytes):
    header = MAGIC + len(encrypted_data).to_bytes(4, byteorder="big")
    return header + encrypted_data


def embed_data(image: Image.Image, encrypted_data: bytes, password: str):
    image = image.convert("RGB")
    array = np.array(image)

    payload = create_payload(encrypted_data)
    bits = bytes_to_bits(payload)

    positions = generate_positions(array, password)
    capacity = len(positions)

    if len(bits) > capacity:
        raise ValueError(
            f"Message too large. Required {len(bits)} bits, available {capacity} bits."
        )

    flat = array.flatten()

    for bit_index, bit in enumerate(bits):
        position = positions[bit_index]
        flat[position] = (flat[position] & 0xFE) | bit

    result = flat.reshape(array.shape)
    return Image.fromarray(result.astype(np.uint8))


def extract_data(image: Image.Image, password: str):
    image = image.convert("RGB")
    array = np.array(image)

    positions = generate_positions(array, password)
    flat = array.flatten()

    header_bits = [int(flat[positions[i]] & 1) for i in range(HEADER_SIZE * 8)]
    header = bits_to_bytes(header_bits)

    if header[:4] != MAGIC:
        raise ValueError("No valid StegaAI payload detected.")

    data_length = int.from_bytes(header[4:8], byteorder="big")
    total_bits = (HEADER_SIZE + data_length) * 8

    if total_bits > len(positions):
        raise ValueError("Payload length invalid or image corrupted.")

    bits = [int(flat[positions[i]] & 1) for i in range(total_bits)]
    payload = bits_to_bytes(bits)

    return payload[HEADER_SIZE:]
