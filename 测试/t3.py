from bot.wechat_ui import WeChatUIAdapter


def main():
    wechat = WeChatUIAdapter()
    wechat.connect()
    print("微信连接成功")

    wechat.open_chat("文件传输助手")
    print("已打开文件传输助手")

    wechat.dump_visible_texts()


if __name__ == "__main__":
    main()