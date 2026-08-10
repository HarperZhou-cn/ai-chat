# 初始化 OpenAI 兼容客户端（此处接入 DeepSeek API）
from openai import OpenAI
from config import settings

client = OpenAI(
    api_key=settings.DEEPSEEK_API_KEY,
    base_url=settings.BASE_URL
)
