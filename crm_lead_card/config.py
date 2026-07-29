import os
from pathlib import Path

PACKAGE_DIR = Path(__file__).resolve().parent
DATA_DIR = PACKAGE_DIR / "data"
DEFAULT_DB_PATH = DATA_DIR / "leads.db"

PORT = int(os.getenv("CRM_LEAD_PORT", "8770"))
HOST = os.getenv("CRM_LEAD_HOST", "127.0.0.1")
DATABASE_URL = os.getenv(
    "CRM_LEAD_DATABASE_URL",
    f"sqlite:///{DEFAULT_DB_PATH.as_posix()}",
)
