"""
Growth Agent
Reads goals docs and CRM notes, returns 1 move per category (outreach, content, offer).
Required data types: text
"""
import json
import os
from agents.base import AgentResult, DATA_TYPE_TEXT
from lib.client import get_client, ANALYSIS_MODEL
from lib.data_scanner import read_files

REQUIRED_DATA_TYPES = [DATA_TYPE_TEXT]

_PROMPTS_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "prompts", "personal")


def _load_prompt(name: str) -> str:
    with open(os.path.join(_PROMPTS_DIR, name), "r") as f:
        return f.read()


def run(manifest: dict, client, config: dict) -> AgentResult:
    text_files = manifest.get("text", [])
    data_block = read_files(text_files)

    config_block = (
        f"Person: {config['client']['nickname']}\n"
        f"Business: {config['client']['business']}\n"
        f"Active offers: {', '.join(config['business']['active_offers'])}\n"
        f"Target clients: {config['business']['target_clients']}\n"
        f"Content platforms: {', '.join(config['business']['content_platforms'])}"
    )

    system_prompt = _load_prompt("growth_system.txt")
    user_prompt = _load_prompt("growth_user.txt").format(
        config_block=config_block,
        data_block=data_block,
    )

    try:
        response = client.chat.completions.create(
            model=ANALYSIS_MODEL,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user",   "content": user_prompt},
            ],
            temperature=config.get("model", {}).get("temperature", 0.3),
            max_tokens=config.get("model", {}).get("max_tokens", 1500),
        )
        raw = response.choices[0].message.content.strip()
        findings = json.loads(raw)
        return AgentResult(domain="growth", mode="personal", success=True, findings=findings, raw_text=raw)
    except json.JSONDecodeError as e:
        return AgentResult(domain="growth", mode="personal", success=False,
                           error=f"JSON parse error: {e}", raw_text=raw if "raw" in dir() else None)
    except Exception as e:
        return AgentResult(domain="growth", mode="personal", success=False, error=str(e))
