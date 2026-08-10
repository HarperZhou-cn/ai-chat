from exceptions.base import AppException


class DatabaseError(AppException):
    """数据库操作异常 —— 连接失败、写入冲突、约束违反等。"""

    def __init__(self, message: str = "数据库错误"):
        self.message = message
        super().__init__(code=500, message=message)
