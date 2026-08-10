class ChatRepositoryServices:
    """聊天仓库服务 —— 在仓库层之上提供更语义化的持久化接口。"""

    def __init__(self, message_repository):
        self.message_repository = message_repository

    def save_message(self, role, content):
        """保存一条聊天消息（用户或 AI 回复）。"""
        return self.message_repository.create_message(role, content)
