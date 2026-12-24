from src.datasentinel.config import Settings


def test_settings_values():

    settings = Settings(
        ollama_base_url="http://localhost:11434",
        ollama_model="qwen3.5:4b",
        ollama_timeout=300,
        log_level="INFO",
        log_dir="logs",
        report_dir="reports",
    )

    assert settings.ollama_model == "qwen3.5:4b"
    assert settings.ollama_timeout == 300
    assert settings.log_level == "INFO"
    assert settings.log_dir == "logs"
    assert settings.report_dir == "reports"
