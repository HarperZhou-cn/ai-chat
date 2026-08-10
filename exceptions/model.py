from exceptions.base import AppException

class UnsupportedModelError(AppException):
    """模型调用异常 —— 上游 AI 模型返回错误或网络故障。"""

    def __init__(self,message="所选模型不存在"):
        self.message=message
        super().__init__(code=400, message=message)