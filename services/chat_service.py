class ChatService:
    """聊天服务 —— 编排消息存储与 LLM 调用的核心业务逻辑。"""

    def __init__(self, chat_repository_services, llm_services):
        self.chat_repository_services = chat_repository_services
        self.llm_service = llm_services

    def chat(self, request):
        """非流式聊天：保存用户消息 → 调用 LLM → 保存 AI 回复 → 返回完整结果。"""
        self.chat_repository_services.save_message("user", request.message)

        answer = self.llm_service(request)
        self.chat_repository_services.save_message("assistant", answer)
        return answer

    def stream_chat(self, request):
        """流式聊天：保存用户消息 → 逐块输出 LLM 回复 → 汇总后保存。"""
        self.chat_repository_services.save_message("user", request.message)

        full_answer = ""
        for answer in self.llm_service(request):
            full_answer += answer
            yield answer

        self.chat_repository_services.save_message("assistant", full_answer)
