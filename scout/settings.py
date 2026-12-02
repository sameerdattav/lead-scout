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

    key = os.getenv("OPENROUTER_API_KEY", "").strip()
    if not key:
        raise RuntimeError("OPENROUTER_API_KEY is not set. Copy .env.example to .env and fill it in.")
    return ChatOpenAI(model=model_name(role), api_key=key, base_url=OPENROUTER_BASE_URL,
                      temperature=0, max_retries=3, timeout=120)


def tavily_client():
    from tavily import AsyncTavilyClient

    key = os.getenv("TAVILY_API_KEY", "").strip()
    if not key:
        raise RuntimeError("TAVILY_API_KEY is not set. Copy .env.example to .env and fill it in.")
    return AsyncTavilyClient(api_key=key)
