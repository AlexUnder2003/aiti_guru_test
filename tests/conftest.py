# Set env for Settings() before any app import (domain -> services -> config)
import os
import sys
from pathlib import Path

os.environ.setdefault("BANK_API_URL", "http://test-bank")
os.environ.setdefault("POSTGRES_DB", "test")
os.environ.setdefault("POSTGRES_USER", "test")
os.environ.setdefault("POSTGRES_PASSWORD", "test")
os.environ.setdefault("POSTGRES_HOST", "localhost")
os.environ.setdefault("POSTGRES_PORT", "5432")

root = Path(__file__).resolve().parent.parent
src = root / "src"
if src.exists() and str(src) not in sys.path:
    sys.path.insert(0, str(src))
