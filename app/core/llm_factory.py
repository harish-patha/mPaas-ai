from services.llm.local import LocalLLM
from services.llm.openai import OpenAILLM
from core.config import settings


def get_llm(provider: str = None):

    provider = provider or settings.DEFAULT_LLM


    if provider == "local":
        return LocalLLM()
    
    if provider == "openai":   
        return OpenAILLM()

    raise ValueError(f"Unsupported provider: {provider}")