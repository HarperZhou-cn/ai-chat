# AI Chat

> 🎓 **学习项目** — 这是我作为初学者一边学习一边构建的练习项目，代码中可能存在不规范或未优化的地方，欢迎交流指正。项目仍在持续推进中。

基于 FastAPI 的 DeepSeek AI 聊天接口，支持流式与非流式响应。

## 计划

- [x] `POST /chat` 核心接口（流式 + 非流式）
- [x] 消息持久化（SQLite）
- [x] 全局异常处理
- [ ] 多轮对话上下文
- [ ] 前端界面
- [ ] 用户认证
- [ ] Docker 部署

## 技术栈

- **框架**: FastAPI
- **数据库**: SQLite + SQLAlchemy
- **AI**: DeepSeek API（OpenAI 兼容协议）

## 项目结构

```
├── main.py              # 应用入口
├── config.py            # 配置加载（从 .env 读取）
├── controllers/         # 控制器层
├── core/                # 核心客户端（DeepSeek 连接）
├── database/            # 数据库连接与会话
├── exceptions/          # 自定义异常
├── handlers/            # 全局异常处理
├── models/              # ORM 模型
├── repositories/        # 数据访问层
├── routers/             # 路由定义
├── schemas/             # 请求/响应模型
└── services/            # 业务逻辑层
```

## 快速开始

### 1. 克隆项目

```bash
git clone <repo-url>
cd ai_chat
```

### 2. 配置环境变量

```bash
cp .env.example .env
```

编辑 `.env`，填入你的 DeepSeek API Key：

```
DEEPSEEK_API_KEY="sk-xxxxxxxx"
BASE_URL="https://api.deepseek.com"
MODEL_NAME="deepseek-v4-pro"
```

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

### 4. 初始化数据库

```bash
python create_table.py
```

### 5. 启动服务

```bash
uvicorn main:app --reload
```

服务运行在 `http://127.0.0.1:8000`

## API

### POST /chat

发送聊天消息并获取 AI 回复。

```json
{
  "message": "你好",
  "model": "deepseek-v4-pro",
  "temperature": 0.7,
  "stream": true
}
```

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| message | string | 是 | 用户消息 |
| model | string | 否 | 模型名称，默认 `deepseek-v4-pro` |
| temperature | float | 否 | 生成温度 0.0-2.0，默认 0.7 |
| stream | bool | 否 | 是否流式输出，默认 true |
