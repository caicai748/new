from bot.config import BotConfig


def main():
    config = BotConfig()

    print("target_chat:", config.target_chat)
    print("trigger_prefix:", repr(config.trigger_prefix))
    print("dry_run:", config.dry_run)
    print("deepseek_base_url:", config.deepseek_base_url)
    print("deepseek_model:", config.deepseek_model)
    print("deepseek_api_key exists:", bool(config.deepseek_api_key))


if __name__ == "__main__":
    main()