
import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")

class Config:
    SECRET_KEY = os.getenv(
        "SECRET_KEY",
        "pathguard-development-key-change-later"
    )

    DEBUG = True

    UPLOAD_FOLDER = BASE_DIR / "data" / "uploads"
    OUTPUT_FOLDER = BASE_DIR / "data" / "outputs"

    MAX_CONTENT_LENGTH = 100 * 1024 * 1024

    ALLOWED_IMAGE_EXTENSIONS = {"jpg", "jpeg", "png"}
    ALLOWED_VIDEO_EXTENSIONS = {"mp4", "avi", "mov"}

    DATABASE_PATH = BASE_DIR / "data" / "pathguard.db"
