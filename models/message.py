# 定义数据库中的 message 表结构（ORM 映射）
from sqlalchemy import Column, Integer, String, Text
from models.base import Base


class Message(Base):
    """聊天消息表 —— 存储每次对话的用户消息与 AI 回复。"""

    __tablename__ = "message"

    id = Column(
        Integer,
        primary_key=True,
        comment="自增主键"
    )

    role = Column(
        String(20),
        nullable=False,
        comment="消息角色：user 或 assistant"
    )

    content = Column(
        Text,
        nullable=False,
        comment="消息正文"
    )
