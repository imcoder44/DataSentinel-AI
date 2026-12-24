
import os
from dataclasses import dataclass
from functools import lru_cache

from dotenv import load_dotenv


load_dotenv()


@dataclass(frozen=True)
class Settings:
    ollama_base_url: str
    ollama_model: str
    ollama_timeout: int

    log_level: str
    log_dir: str
    report_dir: str


@lru_cache(maxsize=1)
def get_settings() -> Settings:

    timeout = int(os.getenv("OLLAMA_TIMEOUT", "120"))

    if timeout <= 0:
        raise ValueError(
            "OLLAMA_TIMEOUT must be greater than zero"
        )

    log_level = os.getenv(
        "LOG_LEVEL", "INFO"
    ).upper()

    valid_levels = {
        "DEBUG",
        "INFO",
        "WARNING",
        "ERROR",
        "CRITICAL",
    }

    if log_level not in valid_levels:
        raise ValueError(
            f"Invalid LOG_LEVEL: {log_level}"
        )

    return Settings(
        ollama_base_url=os.getenv(
            "OLLAMA_BASE_URL",
            "http://localhost:11434"
        ).rstrip("/"),

        ollama_model=os.getenv(
            "OLLAMA_MODEL",
            "qwen3.5:4b"
        ),

        ollama_timeout=timeout,
        log_level=log_level,

        log_dir=os.getenv(
            "LOG_DIR", "logs"
        ),

        report_dir=os.getenv(
            "REPORT_DIR", "reports"
        ),
    )
