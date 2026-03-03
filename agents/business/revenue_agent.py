"""
Revenue Agent
Reads business data and returns revenue signals.
Required data types: csv, text (at least one)
"""
import json
import os
from agents.base import AgentResult, DATA_TYPE_CSV, DATA_TYPE_TEXT
from lib.client import get_client, ANALYSIS_MODEL
from lib.data_scanner import read_files

REQUIRED_DATA_TYPES = [DATA_TYPE_CSV, DATA_TYPE_TEXT]

_PROMPTS_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "prompts", "business")


def _load_prompt(name: str) -> str:
    with open(os.path.join(_PROMPTS_DIR, name), "r") as f:
        return f.read()


def run(manifest: dict, client, config: dict) -> AgentResult:
    files = manifest.get("csv", []) + manifest.get("text", [])
    data_block = read_files(files) if files else "(no data files found)"

    config_block = (
        f"Business: {config['client']['business']}\n"
        f"Founder: {config['client']['nickname']}\n"
        f"Active offers: {', '.join(config['business']['active_offers'])}\n"
        f"Target clients: {config['business']['target_clients']}\n"
        f"Milestone level: {config['milestone']['current_level_name']}"
    )

    system_prompt = _load_prompt("revenue_system.txt")
    user_prompt = _load_prompt("revenue_user.txt").format(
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
        return AgentResult(domain="revenue", mode="business", success=True, findings=findings, raw_text=raw)
    except json.JSONDecodeError as e:
        return AgentResult(domain="revenue", mode="business", success=False,
                           error=f"JSON parse error: {e}", raw_text=raw if "raw" in dir() else None)
    except Exception as e:
        return AgentResult(domain="revenue", mode="business", success=False, error=str(e))
