# 依赖注入链 —— 逐层构建从数据库会话到控制器的完整依赖关系
from database.session import SessionLocal
from sqlalchemy.orm import Session
from repositories.message_repository import MessageRepository
from services.repository_service import ChatRepositoryServices
from services.llm_service_container import llm_service
from services.chat_service import ChatService
from controllers.chat_controller import ChatController
from fastapi import Depends


def get_db():
    """获取数据库会话（请求结束后自动关闭）。"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_message_repository(db: Session = Depends(get_db)):
    """注入消息仓库实例。"""
    return MessageRepository(db)


def get_chat_repository_services(message_repository=Depends(get_message_repository)):
    """注入聊天仓库服务实例。"""
    return ChatRepositoryServices(message_repository)


def get_llm_service():
    """注入 LLM 服务实例。"""
    return llm_service


def get_chat_service(
    chat_repository_services=Depends(get_chat_repository_services),
    llm_service=Depends(get_llm_service)
):
    """注入聊天服务实例。"""
    return ChatService(chat_repository_services, llm_service)


def get_chat_controller(chat_service=Depends(get_chat_service)):
    """注入聊天控制器实例。"""
    return ChatController(chat_service)
