import time
import traceback

from bot.config import BotConfig
from bot.llm_deepseek import DeepSeekBrain
from bot.policy import BotPolicy
from bot.wechat_ui import WeChatUIAdapter


class PrivateWeChatAIBot:
    def __init__(self, config: BotConfig):
        self.config = config

        self.wechat = WeChatUIAdapter()
        self.policy = BotPolicy(config)
        self.brain = DeepSeekBrain(
            api_key=config.deepseek_api_key,
            base_url=config.deepseek_base_url,
            model=config.deepseek_model,
            max_reply_chars=config.max_reply_chars,
        )

    def start(self):
        self._print_startup_info()

        print("正在连接微信...")
        self.wechat.connect()

        print(f"正在打开目标聊天：{self.config.target_chat}")
        self.wechat.open_chat(self.config.target_chat)

        print("启动完成。首次打印当前窗口可读取文本。")
        self.wechat.dump_visible_texts()

        print("机器人进入轮询状态。按 Ctrl+C 退出。\n")

        while True:
            try:
                self.tick()
                time.sleep(self.config.poll_interval_seconds)

            except KeyboardInterrupt:
                print("\n收到退出指令，机器人已停止。")
                break

            except Exception:
                print("\n[错误] 主循环异常：")
                traceback.print_exc()
                time.sleep(3)

    def tick(self):
        visible_texts = self.wechat.read_visible_texts()
        latest_message = self.policy.extract_latest_trigger(visible_texts)

        if latest_message is None:
            return

        if not self.policy.is_new_message(latest_message):
            return

        can_reply, reason = self.policy.can_reply_now()

        print("发现触发消息：")
        print(latest_message)
        print(f"是否允许回复：{can_reply}，原因：{reason}")

        if not can_reply:
            return

        user_text = latest_message.removeprefix(self.config.trigger_prefix).strip()

        if not user_text:
            print("触发消息为空，跳过。")
            return

        reply = self.brain.generate_reply(user_text)

        print("\n========== AI 生成回复 ==========")
        print(reply)
        print("================================\n")

        if self.config.dry_run:
            print("[DRY RUN] 当前是测试模式，不会真实发送。\n")
            return

        self.wechat.send_text(reply)
        self.policy.mark_replied()
        print("已发送回复。\n")

    def _print_startup_info(self):
        print("\n========== Private WeChat AI Bot ==========")
        print(f"目标聊天：{self.config.target_chat}")
        print(f"触发前缀：{repr(self.config.trigger_prefix)}")
        print(f"轮询间隔：{self.config.poll_interval_seconds} 秒")
        print(f"冷却时间：{self.config.cooldown_seconds} 秒")
        print(f"每小时上限：{self.config.max_replies_per_hour} 条")
        print(f"最大回复长度：{self.config.max_reply_chars} 字符")
        print("模型供应商：DeepSeek")
        print(f"DeepSeek Base URL：{self.config.deepseek_base_url}")
        print(f"模型：{self.config.deepseek_model}")
        print(f"dry_run：{self.config.dry_run}")
        print("===========================================\n")