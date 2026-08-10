# 向 message 表插入一条测试数据
from database.session import SessionLocal
from models.message import Message

db = SessionLocal()

message = Message(
    role="user",
    content="你好"
)

db.add(message)
db.commit()
db.refresh(message)

print(message.id)

db.close()
