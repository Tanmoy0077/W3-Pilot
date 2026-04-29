import os
from typing import Any
from dataclasses import dataclass, field
from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Config:
    mcp_servers: dict[str, Any] = field(
        default_factory=lambda: {
            "playwright": {
                "transport": "stdio",
                "command": "npx",
                "args": ["@playwright/mcp@latest"],
            }
        }
    )

    chat_model: str = "gemini-flash-lite-latest"
    api_key: str = os.getenv("GOOGLE_API_KEY")
    temperature: float = 0.3


config = Config()
