# 根据 ORM 模型自动创建数据库表
from database.database import engine
from models.base import Base
from models.message import Message

Base.metadata.create_all(engine)
