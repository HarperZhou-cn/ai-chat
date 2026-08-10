# LLM 服务容器 —— 将 LLM 服务实例化并封装模型校验与参数组装
from services.llm_service import LLMService
from config import settings
from services.validate_model import validate_model

llm_service = LLMService()


def llm_service(requests):
    """根据请求参数组装并调用 LLM 服务。

    若请求未指定模型，则使用配置文件中的默认模型；
    调用前会校验模型名称是否在允许列表中。
    """
    final_model = requests.model or settings.MODEL_NAME
    model = validate_model(final_model)
    return llm_service.chat(
        message=requests.message,
        model=model,
        temperature=requests.temperature,
        stream=requests.stream
    )
