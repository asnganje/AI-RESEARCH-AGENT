from fastapi import FastAPI

app = FastAPI(title="AI Research Agent")


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}
