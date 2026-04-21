from fastapi import APIRouter
from app.api.v1.architecture.schemas import ArchitectureRequest
from app.orchestrator.architecture import ArchitectureOrchestrator

router = APIRouter(
    prefix="/architecture",
    tags=["Architecture"]
)

@router.post("/generate")
def generate_architecture(req: ArchitectureRequest):

    orchestrator = ArchitectureOrchestrator()

    result = orchestrator.generate(
        req.description,
        req.llm_provider
    )

    return {"result": result}