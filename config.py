"""Application configuration. Demo mode never invokes external AI services."""
import os
from pathlib import Path
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent
load_dotenv(ROOT / ".env")


def get_config(key, default=None):
    value = os.getenv(key)
    if value is not None:
        return value
    # Streamlit secrets are optional; core pipeline works outside Streamlit.
    try:
        import streamlit as st
        return str(st.secrets[key]) if key in st.secrets else default
    except Exception:
        return default


def key_value(name):
    value = (get_config(name, "") or "").strip()
    if not value or value.lower().startswith(("your_", "replace_", "paste_")):
        return None
    return value


def nonnegative_int(name, default):
    try:
        return max(0, int(get_config(name, str(default))))
    except (ValueError, TypeError):
        raise ValueError(f"{name} must be an integer") from None


GOOGLE_API_KEY = key_value("GOOGLE_API_KEY")
ANTHROPIC_API_KEY = key_value("ANTHROPIC_API_KEY")
MODEL_NAME = get_config("MODEL_NAME", "gemini-3.5-flash-lite").strip()
CLAUDE_MODEL = get_config("CLAUDE_MODEL", "claude-haiku-4-5-20251001").strip()
MODE = get_config("DRONE_MODE", "auto").strip().lower()
if MODE not in {"auto", "demo", "live"}:
    raise ValueError("DRONE_MODE must be auto, demo or live")
DEMO_MODE = MODE == "demo" or (MODE == "auto" and not GOOGLE_API_KEY)
MAX_TOKENS = 2048
ENABLE_CLAUDE_FALLBACK = (
    not DEMO_MODE and get_config("ENABLE_CLAUDE_FALLBACK", "false").strip().lower() == "true"
)
CLAUDE_MAX_REQUESTS = nonnegative_int("CLAUDE_MAX_REQUESTS", 10)
DATABASE_NAME = str(ROOT / ("drone_security_demo.db" if DEMO_MODE else "drone_security_live.db"))
NIGHT_START_HOUR = 22
NIGHT_END_HOUR = 6
LOITERING_THRESHOLD_SECONDS = 300
LOW_BATTERY_THRESHOLD = 15
RESTRICTED_AREAS = ["Server Room", "Restricted Zone", "Storage Area"]
SIMULATION_DELAY = 1
API_REQUEST_DELAY = 1
API_MAX_RETRIES = 3
API_RETRY_DELAY = 2
