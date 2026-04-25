from bot.config import BotConfig
from bot.runner import PrivateWeChatAIBot


def main():
    config = BotConfig()
    bot = PrivateWeChatAIBot(config)
    bot.start()


if __name__ == "__main__":
    main()