# 模型名校验 —— 确保请求的模型在允许使用的白名单中
from exceptions.model import UnsupportedModelError


def validate_model(model_name):
    """校验模型名称是否在允许列表中，否则抛出 400 错误。"""
    validate_models = ["deepseek-v4-pro", "deepseek-v4-flash"]
    if model_name not in validate_models:
        raise UnsupportedModelError(
            "所选模型不存在"
        )
    return model_name
