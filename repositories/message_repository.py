# 消息数据访问层 —— 封装对 message 表的增删改查操作
from sqlalchemy.orm import Session
from models.message import Message


class MessageRepository:
    """消息仓库 —— 提供消息持久化的底层操作。"""

    def __init__(self, db: Session):
        self.db = db

    def create_message(self, role, content):
        """创建一条消息记录并写入数据库。"""
        message = Message(
            role=role,
            content=content
        )
        self.db.add(message)
        self.db.commit()
        self.db.refresh(message)
        return message
