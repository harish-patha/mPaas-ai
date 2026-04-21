import httpx
from app.services.llm.base import BaseLLM
from app.core.config import settings


class LocalLLM(BaseLLM):

    def generate(self, prompt: str) -> str:

        url = f"{settings.OLLAMA_BASE_URL}/api/generate"

        payload = {
            "model": settings.OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False
        }

        try:
            response = httpx.post(url, json=payload, timeout=60)

            response.raise_for_status()

            data = response.json()

            return data.get("response", "")

        except Exception as e:
            return f"[OLLAMA ERROR] {str(e)}"