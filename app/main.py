from fastapi import FastAPI

from app.config import settings
from app.ollama import generate
from app.schemas import GenerateRequest, GenerateResponse

app = FastAPI(title=settings.app_name)


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/generate", response_model=GenerateResponse)
async def generate_text(request: GenerateRequest) -> GenerateResponse:
    return GenerateResponse(response=await generate(request.prompt))
