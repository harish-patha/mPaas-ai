from pydantic_settings import BaseSettings

class Settings(BaseSettings):

    DEFAULT_LLM: str = "openai"

    # OLLAMA_BASE_URL: str
    # OLLAMA_MODEL: str

   

    # Azure OpenAI
    AZURE_OPENAI_API_KEY: str
    AZURE_OPENAI_ENDPOINT: str
    AZURE_OPENAI_DEPLOYMENT: str
    API_VERSION : str

    class Config:
        env_file = ".env"

settings = Settings()