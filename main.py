from fastapi import FastAPI
from routers.chat import post_router
from exceptions.base import AppException
from handlers.exception_handler import (
    app_exception_handler,
    general_exception_handler
)

app = FastAPI()
app.include_router(post_router)

# 注册全局异常处理器
app.add_exception_handler(AppException, app_exception_handler)
app.add_exception_handler(Exception, general_exception_handler)
