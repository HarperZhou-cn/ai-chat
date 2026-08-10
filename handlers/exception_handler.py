from fastapi import Request
from fastapi.responses import JSONResponse
from exceptions.base import AppException


async def app_exception_handler(request: Request, exc: AppException) -> JSONResponse:
    """将 AppException 及其子类转换为统一的 JSON 错误响应。"""
    return JSONResponse(
        status_code=exc.code,
        content={
            "code": exc.code,
            "message": exc.message,
            "data": None
        },
    )


async def general_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """兜底处理器 —— 捕获所有未被 AppException 覆盖的异常，统一返回 500。"""
    return JSONResponse(
        status_code=500,
        content={
            "code": 500,
            "message": "内部服务器错误",
            "data": None
        },
    )
