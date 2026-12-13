"""Sovereign Open-Source LLM Client Adapter for ITIDA Sandbox (DEC-03).

Explicitly configured for ITIDA's Open-Source LLM as a Service catalog:
  - Qwen3.8-27B (FP8)
  - Karnak-6B-v1.0
  - Qwen3-Reranker-4B
  - Qwen3-Embedding-4B

Provides graceful deterministic fallback when sandbox endpoint keys are absent
in local or offline testing environments.
"""
from __future__ import annotations

import json
import os
import urllib.request
from typing import Dict, Any, Optional

ITIDA_SANDBOX_MODELS = {
    "primary_generator": "Qwen3.8-27B (FP8)",
    "arabic_specialist": "Karnak-6B-v1.0",
    "reranker": "Qwen3-Reranker-4B",
    "embedder": "Qwen3-Embedding-4B",
}


class SovereignSandboxClient:
    def __init__(
        self,
        base_url: Optional[str] = None,
        api_key: Optional[str] = None,
        model: str = ITIDA_SANDBOX_MODELS["primary_generator"],
    ) -> None:
        self.base_url = (base_url or os.getenv("ITIDA_SANDBOX_BASE_URL", "")).rstrip("/")
        self.api_key = api_key or os.getenv("ITIDA_SANDBOX_API_KEY", "")
        self.model = model

    @property
    def is_configured(self) -> bool:
        return bool(self.base_url and self.api_key)

    def health_metadata(self) -> Dict[str, Any]:
        return {
            "sandbox_ready": self.is_configured,
            "active_model": self.model,
            "supported_models": ITIDA_SANDBOX_MODELS,
            "mode": "live_sandbox_api" if self.is_configured else "deterministic_sovereign_fallback",
        }

    def refine_section(self, prompt_text: str, system_prompt: str = "Egyptian MoF Fiscal Analyst") -> Optional[str]:
        if not self.is_configured:
            return None
        payload = json.dumps(
            {
                "model": self.model,
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": prompt_text},
                ],
                "temperature": 0.15,
                "max_tokens": 900,
            }
        ).encode("utf-8")
        req = urllib.request.Request(
            f"{self.base_url}/v1/chat/completions",
            data=payload,
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {self.api_key}",
            },
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=20) as resp:
            body = json.loads(resp.read().decode("utf-8"))
            return body["choices"][0]["message"]["content"]
