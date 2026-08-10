class AppException(Exception):
    """应用层所有业务异常的基类。

    属性:
        code: HTTP 状态码，子类可覆盖默认值。
        message: 人类可读的错误描述。
    """

    def __init__(self, code: int = 500, message: str = "内部服务器错误"):
        self.code = code
        self.message = message
        super().__init__(message)
