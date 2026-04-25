# BataAI v1.0

BataAI is a private, non-commercial WeChat desktop AI assistant prototype.

It uses Windows desktop UI automation to interact with the WeChat PC client and connects to a large language model API, currently DeepSeek, to generate replies.

## Principles

- No WeChat protocol reverse engineering
- No injection
- No hook
- No packet sniffing
- Windows desktop UI automation only
- Personal use only
- Trigger-prefix based interaction
- Dry-run mode enabled by default

## Current Features

- Connect to the Windows WeChat desktop client
- Open a target chat window
- Read visible text from the WeChat UI
- Trigger AI replies with a prefix, such as `/ai`
- Generate replies through DeepSeek API
- Send replies back to WeChat
- Dry-run mode for safe testing
- Cooldown protection
- Hourly reply limit

## Project Structure

```text
bataAI/
├── bot/
│   ├── config.py
│   ├── llm_deepseek.py
│   ├── policy.py
│   ├── runner.py
│   └── wechat_ui.py
├── tests/
│   ├── try1try.py
│   ├── t2.py
│   ├── t3.py
│   └── t4.py
├── .env.example
├── .gitignore
├── main.py
├── README.md
└── requirements.txt
````

## Requirements

* Windows 10 / 11
* Python 3.11
* WeChat PC client
* DeepSeek API key

## Installation

Create a virtual environment:

```bash
py -3.11 -m venv .venv
```

Activate it:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Configuration

Create a `.env` file in the project root.

You can copy from `.env.example`:

```bash
copy .env.example .env
```

Example:

```env
DEEPSEEK_API_KEY=your_deepseek_api_key_here
DEEPSEEK_BASE_URL=https://api.deepseek.com
DEEPSEEK_MODEL=deepseek-chat

TARGET_CHAT=文件传输助手
TRIGGER_PREFIX=/ai
DRY_RUN=true

POLL_INTERVAL_SECONDS=2.5
COOLDOWN_SECONDS=15
MAX_REPLIES_PER_HOUR=20
MAX_REPLY_CHARS=500
```

Never commit your real `.env` file.

## Test Order

Run tests in this order:

```bash
python tests/t4.py
```

Checks whether `comtypes` and `pywinauto` can be imported.

```bash
python tests/try1try.py
```

Checks whether the DeepSeek API can be called successfully.

```bash
python tests/t2.py
```

Checks whether configuration values can be loaded correctly.

```bash
python tests/t3.py
```

Checks whether the bot can connect to the WeChat window and read visible text.

## Run

Make sure the WeChat PC client is already open and logged in.

Start the bot:

```bash
python main.py
```

Send a message in the target chat:

```text
/ai hello
```

If `DRY_RUN=true`, the bot will only print the generated reply and will not send it to WeChat.

After testing, you can set:

```env
DRY_RUN=false
```

Then restart the bot.

## Safety Notes

This project is designed for private and non-commercial use only.

Do not use it for:

* Mass messaging
* Marketing automation
* Adding friends automatically
* Group spam
* Financial operations
* Any illegal or abusive behavior

## Version

Current prototype:

```text
v0.1.0
```

Features:

* Single target chat
* DeepSeek integration
* `/ai` trigger
* UIA-based WeChat reading
* Reply sending
* Cooldown protection
