from app.config import Settings


def test_settings_defaults() -> None:
    settings = Settings(_env_file=None)

    assert settings.app_name == "AI Research Agent"
    assert settings.ollama_url == "http://localhost:11434"
    assert settings.ollama_model == "qwen3:1.7b"
    assert settings.max_search_results == 8
    assert settings.request_timeout == 90
    assert settings.playwright_headless is True
