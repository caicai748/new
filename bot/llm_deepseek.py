from openai import OpenAI


class DeepSeekBrain:
    def __init__(
        self,
        api_key: str,
        base_url: str,
        model: str,
        max_reply_chars: int = 500,
    ):
        if not api_key:
            raise RuntimeError("没有读取到 DEEPSEEK_API_KEY，请检查 .env 文件。")

        self.model = model
        self.max_reply_chars = max_reply_chars
        self.client = OpenAI(
            api_key=api_key,
            base_url=base_url,
        )

    def generate_reply(self, user_text: str) -> str:
        system_prompt = (
            "你是一个私人微信 AI 助手。"
            "你的回复要简短、自然、克制，像正常微信聊天。"
            "不要营销，不要群发，不要诱导点击链接。"
            "如果对方请求违法、诈骗、骚扰、攻击、绕过平台限制、侵犯隐私，必须拒绝。"
            "如果信息不足，就简洁说明需要更多信息。"
            "回复不要以 /ai 开头，避免触发机器人循环。"
        )

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_text},
            ],
            stream=False,
        )

        text = response.choices[0].message.content or ""
        text = text.strip()

        if not text:
            text = "我收到了，但刚才没有生成有效回复。"

        if len(text) > self.max_reply_chars:
            text = text[:self.max_reply_chars] + "..."

        return text