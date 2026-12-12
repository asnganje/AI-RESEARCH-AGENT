from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "AI Research Agent"
    database_url: str = (
        "postgresql+asyncpg://research:research@127.0.0.1:5434/research"
    )
    ollama_url: str = "http://localhost:11434"
    ollama_model: str = "qwen3:1.7b"
    max_search_results: int = 8
    request_timeout: int = 90
    playwright_headless: bool = True

    model_config = SettingsConfigDict(
        env_file=".env.example",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()
