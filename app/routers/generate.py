from fastapi import APIRouter

from app.ollama import generate
from app.schemas import GenerateRequest, GenerateResponse

router = APIRouter(tags=["generation"])


@router.post("/generate", response_model=GenerateResponse)
async def generate_text(request: GenerateRequest) -> GenerateResponse:
    return GenerateResponse(response=await generate(request.prompt))
