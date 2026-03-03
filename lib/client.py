"""
SFS-OS Model Client
OpenAI-compatible client pointed at OpenClaw (which proxies to OpenRouter).

Model routing:
  ROUTING_MODEL  — Qwen2.5   — fast, cheap text: routing, summaries, task queue
  ANALYSIS_MODEL — Claude    — strategic depth: dashboards, briefs, planning
  VISION_MODEL   — Gemini    — multimodal: images, video, receipts (v1)

Fallback: set OPENCLAW_BASE_URL=https://openrouter.ai/api/v1 to bypass OpenClaw.

SSH tunnel (local dashboard access only):
  ssh -N -L 18789:127.0.0.1:18789 ubuntu@<oracle-ip>
Agents on the VPS call 127.0.0.1 directly — no tunnel needed.
"""
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

ROUTING_MODEL  = "qwen/qwen-2.5-72b-instruct"
ANALYSIS_MODEL = "anthropic/claude-sonnet-4-6"
VISION_MODEL   = "google/gemini-2.0-flash-001"


def get_client() -> OpenAI:
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        raise EnvironmentError(
            "OPENROUTER_API_KEY not set. Copy .env.example to .env and fill in your key."
        )

    base_url = os.environ.get("OPENCLAW_BASE_URL", "http://127.0.0.1:18789/v1")

    return OpenAI(
        api_key=api_key,
        base_url=base_url,
        default_headers={
            "HTTP-Referer": "https://neogents.io",
            "X-Title": "NEO Gents SFS-OS",
        },
    )
