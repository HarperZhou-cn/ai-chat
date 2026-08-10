# 数据库连接配置 —— 使用 SQLite，文件存储在项目根目录下的 chat.db
from sqlalchemy import create_engine

DATABASE_URL = "sqlite:///./chat.db"

engine = create_engine(DATABASE_URL)
