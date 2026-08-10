# 单次数据库会话工厂 —— 每次请求创建一个新的会话实例
from sqlalchemy.orm import sessionmaker
from database.database import engine

SessionLocal = sessionmaker(bind=engine)
