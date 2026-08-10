# 引入 API Key 与模型配置
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    DEEPSEEK_API_KEY: str
    BASE_URL: str = "https://api.deepseek.com"
    MODEL_NAME: str = "deepseek-v4-pro"
    model_config = SettingsConfigDict(
        env_file=".env"
    )

settings = Settings()
