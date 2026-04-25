from bot.config import BotConfig
from bot.llm_deepseek import DeepSeekBrain


def main():
    config = BotConfig()

    brain = DeepSeekBrain(
        api_key=config.deepseek_api_key,
        base_url=config.deepseek_base_url,
        model=config.deepseek_model,
        max_reply_chars=config.max_reply_chars,
    )

    reply = brain.generate_reply("只回复 pong")
    print("AI reply:", reply)


if __name__ == "__main__":
    main()