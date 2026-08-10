from exceptions.base import AppException


class LLMError(AppException):
    """LLM 调用异常 —— 上游 AI 模型返回错误或网络故障。"""

    def __init__(self, message="AI模型调用错误"):
        super().__init__(code=502, message=message)
