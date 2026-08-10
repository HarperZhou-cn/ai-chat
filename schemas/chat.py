# Pydantic 请求模型 —— 定义 /chat 接口的请求体结构与校验规则
from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    """聊天请求体 —— 包含用户消息、模型选择、温度参数与流式开关。"""

    message: str = Field(
        min_length=1,
        max_length=1000,
        description="用户发送的消息内容（1-1000 字符）"
    )

    model: str | None = Field(
        default=None,
        description="可选模型名称，不填则使用默认模型"
    )

    temperature: float = Field(
        default=0.7,
        ge=0.0,
        le=2.0,
        description="生成温度（0.0-2.0），越高越随机"
    )

    stream: bool = Field(
        default=True,
        description="是否启用流式输出"
    )
