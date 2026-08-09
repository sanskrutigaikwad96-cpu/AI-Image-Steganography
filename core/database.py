import sqlite3
from datetime import datetime

from config.settings import DB_PATH

DB_PATH.parent.mkdir(parents=True, exist_ok=True)


def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                operation TEXT,
                filename TEXT,
                payload_size INTEGER,
                encryption TEXT,
                mse REAL,
                psnr REAL,
                ssim REAL,
                ai_label TEXT,
                ai_confidence REAL,
                attack TEXT,
                notes TEXT,
                created_at TEXT
            )
            """
        )
        conn.commit()


def log_history(
    operation,
    filename=None,
    payload_size=None,
    encryption=None,
    mse=None,
    psnr=None,
    ssim=None,
    ai_label=None,
    ai_confidence=None,
    attack=None,
    notes=None,
):
    init_db()

    created_at = datetime.utcnow().isoformat(sep=" ", timespec="seconds")

    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            """
            INSERT INTO history (
                operation,
                filename,
                payload_size,
                encryption,
                mse,
                psnr,
                ssim,
                ai_label,
                ai_confidence,
                attack,
                notes,
                created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                operation,
                filename,
                payload_size,
                encryption,
                mse,
                psnr,
                ssim,
                ai_label,
                ai_confidence,
                attack,
                notes,
                created_at,
            ),
        )
        conn.commit()


def fetch_history(limit=50):
    init_db()

    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.execute(
            "SELECT id, operation, filename, payload_size, encryption, mse, psnr, ssim, ai_label, ai_confidence, attack, notes, created_at "
            "FROM history ORDER BY id DESC LIMIT ?",
            (limit,),
        )
        rows = cursor.fetchall()

    columns = [
        "id",
        "operation",
        "filename",
        "payload_size",
        "encryption",
        "mse",
        "psnr",
        "ssim",
        "ai_label",
        "ai_confidence",
        "attack",
        "notes",
        "created_at",
    ]

    return [dict(zip(columns, row)) for row in rows]
