from fastapi.responses import StreamingResponse

class ChatController:
    """聊天控制器 —— 根据请求中的 stream 字段分流到流式或非流式处理。"""

    def __init__(self, chat_service):
        self.chat_service = chat_service

    def chosen_chat(self, request):
        """根据 stream 参数选择调用流式或普通聊天。"""
        if request.stream:
            return StreamingResponse(
                self.chat_service.stream_chat(request),
                media_type="text/event-stream"
            )
        else:
            return self.chat_service.chat(request)
