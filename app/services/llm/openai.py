# import httpx
# from services.llm.base import BaseLLM
# from core.config import settings


# class OpenAILLM(BaseLLM):

#     def generate(self, prompt: str) -> str:

#         url = f"{settings.AZURE_OPENAI_ENDPOINT}/chat/completions"
      
#         print("MODEL:", settings.AZURE_OPENAI_DEPLOYMENT)
#         headers = {
#             "Authorization": f"Bearer {settings.AZURE_OPENAI_API_KEY}",
#             "Content-Type": "application/json"
#         }
#         print("Azure Headers:", headers)

#         payload = {
#             "model": settings.AZURE_OPENAI_DEPLOYMENT,
#             "messages": [
#                 {"role": "user", "content": prompt}
#             ],
#             "temperature": 0.2
#         }

#         response = httpx.post(url, headers=headers, json=payload, timeout=120)
        

#         data = response.json()
        

#         if "choices" not in data:
#             raise ValueError(f"Azure Error: {data}")
          

#         return data["choices"][0]["message"]["content"]


import httpx
from app.services.llm.base import BaseLLM
from app.core.config import settings

class OpenAILLM(BaseLLM):

    def generate(self, prompt: str) -> str:
        # 1. Correct URL structure for Azure OpenAI
        # Pattern: {endpoint}/openai/deployments/{deployment_id}/chat/completions?api-version={api_version}
        url = (
            f"{settings.AZURE_OPENAI_ENDPOINT.rstrip('/')}/openai/deployments/"
            f"{settings.AZURE_OPENAI_DEPLOYMENT}/chat/completions?"
            f"api-version={settings.API_VERSION}"
        )
      
        # 2. Azure uses 'api-key' header, not 'Authorization: Bearer' (unless using OAuth)
        headers = {
            "api-key": settings.AZURE_OPENAI_API_KEY,
            "Content-Type": "application/json"
        }

        payload = {
            # In Azure's REST API, the model is already in the URL path, 
            # but including it in the payload is fine and often expected by the API.
            "messages": [
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.2
        }

        # Using a context manager for httpx is best practice for resource management
        with httpx.Client() as client:
            response = client.post(url, headers=headers, json=payload, timeout=120)
        
        # Check for HTTP errors before parsing JSON
        response.raise_for_status()
        data = response.json()
        
        if "choices" not in data or not data["choices"]:
            raise ValueError(f"Azure Error: {data}")

        return data["choices"][0]["message"]["content"]