from __future__ import annotations

import json
import os
from typing import Any
from urllib.request import Request, urlopen

MALIBU_API_BASE = "https://api.malibu.tech/v1"
MALIBU_DEFAULT_MODEL = "deepseek/deepseek-v4.1-flash"
MALIBU_TEE_MODEL = "deepseek/deepseek-v4.1-flash-uncensored-tee"


class MalibuClient:
    def __init__(self, api_key: str | None = None, base_url: str | None = None) -> None:
        self.api_key = (api_key or os.getenv("MALIBU_API_KEY") or "").strip()
        self.base_url = (base_url or os.getenv("MALIBU_API_BASE") or MALIBU_API_BASE).rstrip("/")

    def chat(self, messages: list[dict[str, Any]], model: str = MALIBU_DEFAULT_MODEL, **kwargs: Any) -> dict[str, Any]:
        if not self.api_key:
            raise ValueError("MALIBU_API_KEY is required. Create one at https://malibu.tech/console/keys/?ref=ghsdkpy")
        payload = {"model": model, "messages": messages, **kwargs}
        req = Request(
            f"{self.base_url}/chat/completions",
            data=json.dumps(payload).encode("utf-8"),
            headers={"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"},
            method="POST",
        )
        with urlopen(req, timeout=120) as resp:
            return json.loads(resp.read().decode("utf-8"))
