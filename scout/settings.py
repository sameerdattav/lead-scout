"""Configuration, keys and client factories. Tests replace `chat_model` and `tavily_client`."""
from __future__ import annotations

import os
from functools import lru_cache
from pathlib import Path
from typing import Any

import yaml
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")

OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"


def llm_base_url() -> str:
    """Any OpenAI-compatible gateway. Defaults to OpenRouter."""
    return os.getenv("LLM_BASE_URL", "").strip() or OPENROUTER_BASE_URL


@lru_cache
def cfg() -> dict[str, Any]:
    with open(ROOT / "config" / "icp.yaml", encoding="utf-8") as f:
        return yaml.safe_load(f)


def model_name(role: str) -> str:
    """role: 'scout' (the agent loop) or 'judge' (classification and domain choice)."""
    var = "SCOUT_MODEL" if role == "scout" else "JUDGE_MODEL"
    name = os.getenv(var, "").strip()
    if not name:
        raise RuntimeError(f"{var} is not set. Copy .env.example to .env and fill it in.")
    return name


def chat_model(role: str):
    from langchain_openai import ChatOpenAI

    key = (os.getenv("LLM_API_KEY", "") or os.getenv("OPENROUTER_API_KEY", "")).strip()
    if not key:
        raise RuntimeError("LLM_API_KEY is not set. Copy .env.example to .env and fill it in.")
    return ChatOpenAI(model=model_name(role), api_key=key, base_url=llm_base_url(),
                      temperature=0, max_retries=6, timeout=120)


def tavily_client():
    from tavily import AsyncTavilyClient

    key = os.getenv("TAVILY_API_KEY", "").strip()
    if not key:
        raise RuntimeError("TAVILY_API_KEY is not set. Copy .env.example to .env and fill it in.")
    return AsyncTavilyClient(api_key=key)
