import hashlib
import time
from typing import Optional

from bot.config import BotConfig


class BotPolicy:
    def __init__(self, config: BotConfig):
        self.config = config
        self.last_seen_hash: Optional[str] = None
        self.last_reply_at: float = 0.0
        self.reply_timestamps: list[float] = []

    def extract_latest_trigger(self, visible_texts: list[str]) -> Optional[str]:
        triggered = [
            text
            for text in visible_texts
            if text.startswith(self.config.trigger_prefix)
        ]

        if not triggered:
            return None

        return triggered[-1]

    def is_new_message(self, message: str) -> bool:
        current_hash = hashlib.sha256(message.encode("utf-8")).hexdigest()

        if current_hash == self.last_seen_hash:
            return False

        self.last_seen_hash = current_hash
        return True

    def can_reply_now(self) -> tuple[bool, str]:
        now = time.time()

        if now - self.last_reply_at < self.config.cooldown_seconds:
            return False, "冷却时间未结束"

        one_hour_ago = now - 3600
        self.reply_timestamps = [
            timestamp
            for timestamp in self.reply_timestamps
            if timestamp >= one_hour_ago
        ]

        if len(self.reply_timestamps) >= self.config.max_replies_per_hour:
            return False, "已达到每小时自动回复上限"

        return True, "允许回复"

    def mark_replied(self):
        now = time.time()
        self.last_reply_at = now
        self.reply_timestamps.append(now)