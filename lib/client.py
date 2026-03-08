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

Gemini direct API:
  Uses GEMINI_API_KEY_1/2/3 with fallback rotation on quota (429) errors.
  3 keys = 3x free tier = 1,500 image requests/day.
"""
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

ROUTING_MODEL  = "qwen/qwen-2.5-72b-instruct"
ANALYSIS_MODEL = "anthropic/claude-sonnet-4-6"
VISION_MODEL   = "google/gemini-2.0-flash-001"
# Direct Gemini model name (strip OpenRouter vendor prefix)
GEMINI_MODEL   = VISION_MODEL.split("/")[-1]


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


def get_gemini_keys() -> list[str]:
    """Return all configured Gemini API keys from env (GEMINI_API_KEY_1/2/3)."""
    keys = [
        os.environ.get(f"GEMINI_API_KEY_{i}", "").strip()
        for i in range(1, 4)
    ]
    keys = [k for k in keys if k]
    if not keys:
        raise EnvironmentError(
            "No GEMINI_API_KEY_* set. Add at least GEMINI_API_KEY_1 to .env"
        )
    return keys


def call_gemini(prompt: str, image=None, model: str = GEMINI_MODEL) -> str:
    """
    Call Gemini directly with automatic key fallback on quota errors.

    Args:
        prompt: Text prompt.
        image:  PIL Image or genai Part for vision tasks (optional).
        model:  Gemini model name (default: gemini-2.0-flash-001).

    Returns:
        Response text string.

    Raises:
        RuntimeError if all keys are quota-exhausted.
        Exception for non-quota errors (bubble up immediately).
    """
    import google.generativeai as genai

    keys = get_gemini_keys()
    last_err = None

    for key in keys:
        try:
            genai.configure(api_key=key)
            gmodel = genai.GenerativeModel(model_name=model)
            content = [prompt] if image is None else [image, prompt]
            response = gmodel.generate_content(content)
            return response.text
        except Exception as e:
            err_str = str(e).lower()
            if any(t in err_str for t in ("quota", "429", "resource exhausted", "rate limit")):
                last_err = e
                continue
            raise  # non-quota errors bubble up immediately

    raise RuntimeError(f"All Gemini keys quota-exhausted. Last error: {last_err}")
