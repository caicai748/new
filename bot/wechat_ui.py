import time
from typing import Optional

import pyperclip
from pywinauto import Application, keyboard


class WeChatUIAdapter:
    def __init__(self):
        self.app: Optional[Application] = None
        self.window = None

    def connect(self):
        try:
            self.app = Application(backend="uia").connect(path="WeChat.exe")
        except Exception as exc:
            raise RuntimeError(
                "没有连接到 WeChat.exe。请先手动打开 Windows 微信客户端并登录。"
            ) from exc

        windows = self.app.windows()

        if not windows:
            raise RuntimeError("找不到微信窗口。")

        for win in windows:
            try:
                title = win.window_text()
            except Exception:
                continue

            if "微信" in title or "WeChat" in title:
                self.window = win
                break

        if self.window is None:
            self.window = self.app.top_window()

        self.focus()
        return self.window

    def focus(self):
        if self.window is None:
            raise RuntimeError("微信窗口尚未连接。")

        try:
            self.window.set_focus()
            time.sleep(0.2)
        except Exception:
            rect = self.window.rectangle()
            center_x = int((rect.left + rect.right) / 2)
            center_y = int((rect.top + rect.bottom) / 2)
            self.window.click_input(coords=(center_x, center_y))
            time.sleep(0.2)

    def open_chat(self, chat_name: str):
        self.focus()

        keyboard.send_keys("^f")
        time.sleep(0.3)

        pyperclip.copy(chat_name)
        keyboard.send_keys("^v")
        time.sleep(0.5)

        keyboard.send_keys("{ENTER}")
        time.sleep(1.2)

    def send_text(self, text: str):
        if not text.strip():
            return

        self.focus()

        pyperclip.copy(text)
        time.sleep(0.15)

        keyboard.send_keys("^v")
        time.sleep(0.25)

        keyboard.send_keys("{ENTER}")
        time.sleep(0.3)

    def read_visible_texts(self) -> list[str]:
        self.focus()

        try:
            elements = self.window.descendants(control_type="Text")
        except Exception:
            elements = []

        texts = []

        for elem in elements:
            try:
                text = elem.window_text().strip()
            except Exception:
                continue

            if not text:
                continue

            if self._is_noise_text(text):
                continue

            texts.append(text)

        return texts

    def dump_visible_texts(self):
        texts = self.read_visible_texts()

        print("\n========== 当前 UIA 可读取文本 ==========")
        for index, text in enumerate(texts):
            print(f"{index:03d}: {repr(text)}")
        print("=========================================\n")

    @staticmethod
    def _is_noise_text(text: str) -> bool:
        noise_words = {
            "微信",
            "通讯录",
            "收藏",
            "聊天文件",
            "朋友圈",
            "小程序",
            "视频号",
            "搜一搜",
            "看一看",
            "设置",
            "更多",
            "搜索",
            "文件传输助手",
        }

        if text in noise_words:
            return True

        if len(text) <= 1:
            return True

        return False