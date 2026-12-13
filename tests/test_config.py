from app.config import Settings


def test_settings_defaults(monkeypatch) -> None:
    for name in (
        "APP_NAME",
        "DATABASE_URL",
        "OLLAMA_URL",
        "OLLAMA_MODEL",
        "MAX_SEARCH_RESULTS",
        "REQUEST_TIMEOUT",
        "PLAYWRIGHT_HEADLESS",
    ):
        monkeypatch.delenv(name, raising=False)

    settings = Settings(_env_file=None)

    assert settings.app_name == "AI Research Agent"
    assert settings.ollama_url == "http://localhost:11434"
    assert settings.ollama_model == "qwen3:1.7b"
    assert settings.max_search_results == 8
    assert settings.request_timeout == 90
    assert settings.playwright_headless is True
