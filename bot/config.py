import os
from dataclasses import dataclass
from pathlib import Path
from dotenv import load_dotenv


BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


def get_bool(name: str, default: bool = False) -> bool:
    value = os.getenv(name)

    if value is None:
        return default

    return value.strip().lower() in {"1", "true", "yes", "y", "on"}


@dataclass
class BotConfig:
    target_chat: str = os.getenv("TARGET_CHAT", "文件传输助手")
    trigger_prefix: str = os.getenv("TRIGGER_PREFIX", "/ai ")

    poll_interval_seconds: float = float(os.getenv("POLL_INTERVAL_SECONDS", "2.5"))
    cooldown_seconds: float = float(os.getenv("COOLDOWN_SECONDS", "15"))
    max_replies_per_hour: int = int(os.getenv("MAX_REPLIES_PER_HOUR", "20"))
    max_reply_chars: int = int(os.getenv("MAX_REPLY_CHARS", "500"))

    dry_run: bool = get_bool("DRY_RUN", True)

    deepseek_api_key: str = os.getenv("DEEPSEEK_API_KEY", "")
    deepseek_base_url: str = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com")
    deepseek_model: str = os.getenv("DEEPSEEK_MODEL", "deepseek-chat")