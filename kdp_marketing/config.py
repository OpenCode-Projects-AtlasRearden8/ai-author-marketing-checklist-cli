"""Configuration for OpenAI-compatible endpoints (default Ollama)."""

import os
from dataclasses import dataclass, field
from typing import Optional


@dataclass
class LLMConfig:
    """Configuration for an OpenAI-compatible LLM endpoint."""
    base_url: str = "http://localhost:11434/v1"
    api_key: str = "ollama"
    model: str = "llama3.1:8b"
    temperature: float = 0.7
    max_tokens: int = 1000
    timeout: int = 60


@dataclass
class Config:
    """Global application configuration."""
    llm: LLMConfig = field(default_factory=LLMConfig)

    @classmethod
    def from_env(cls) -> "Config":
        """Load configuration from environment variables."""
        llm = LLMConfig(
            base_url=os.getenv("KDP_LLM_BASE_URL", "http://localhost:11434/v1"),
            api_key=os.getenv("KDP_LLM_API_KEY", "ollama"),
            model=os.getenv("KDP_LLM_MODEL", "llama3.1:8b"),
            temperature=float(os.getenv("KDP_LLM_TEMPERATURE", "0.7")),
            max_tokens=int(os.getenv("KDP_LLM_MAX_TOKENS", "1000")),
            timeout=int(os.getenv("KDP_LLM_TIMEOUT", "60")),
        )
        return cls(llm=llm)


DEFAULT_CONFIG = Config.from_env()