from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url=os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com"),
)

response = client.chat.completions.create(
    model=os.getenv("DEEPSEEK_MODEL", "deepseek-v4-flash"),
    messages=[
        {"role": "system", "content": "窝要验牌！"},
        {"role": "user", "content": "牌妹有问题 ps：问心无愧骄傲脸(⁰▿⁰)"},
    ],
    stream=False,
)

print(response.choices[0].message.content)
