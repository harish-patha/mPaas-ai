from pydantic import BaseModel

class ArchitectureRequest(BaseModel):
    description: str
    llm_provider: str = "local"