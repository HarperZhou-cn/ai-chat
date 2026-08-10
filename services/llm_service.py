# LLM 服务 —— 封装对 DeepSeek API 的调用逻辑
from core.client import client
from typing import Iterator
from exceptions.llm import LLMError


class LLMService:
    """LLM 调用服务 —— 负责与 AI 模型通信，支持流式和非流式两种模式。"""

    def __init__(self, client=client):
        self._client = client

    def chat(
        self,
        message: str,
        model: str,
        temperature: float = 0.7,
        stream: bool = False
    ) -> str | Iterator[str]:
        """调用 LLM 获取回复。

        参数:
            message: 用户消息
            model: 模型名称
            temperature: 生成温度
            stream: 是否流式输出

        返回:
            非流式时返回完整文本，流式时返回字符串迭代器。
        """
        try:
            response = self._client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": message}],
                temperature=temperature,
                stream=stream
            )
        except Exception as e:
            raise LLMError("AI模型调用错误") from e

        if stream:
            return self._iter_chunks(response)
        return response.choices[0].message.content

    def _iter_chunks(self, response: Iterator):
        """逐块产出流式响应中的文本内容。"""
        for chunk in response:
            content = chunk.choices[0].delta.content
            if content:
                yield content
