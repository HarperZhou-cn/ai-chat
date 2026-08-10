# 聊天路由 —— 对外暴露 POST /chat 接口
from fastapi import APIRouter
from schemas import ChatRequest
from database.dependencies import get_chat_controller
from fastapi import Depends

post_router = APIRouter()


@post_router.post("/chat")
def chat(
    request: ChatRequest,
    chat_controller=Depends(get_chat_controller)
):
    """聊天接口 —— 接收用户消息，返回 AI 回复（支持流式/非流式）。"""
    return chat_controller.chosen_chat(request)
