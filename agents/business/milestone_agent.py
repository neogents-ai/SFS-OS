"""
Milestone Agent
Assesses milestone progress from config + any available business data.
Always runs — no data files required (reads from config).
"""
import json
import os
from agents.base import AgentResult, parse_json
from lib.client import get_client, ANALYSIS_MODEL
from lib.data_scanner import read_files

REQUIRED_DATA_TYPES = []  # Always runs

_PROMPTS_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "prompts", "business")


def _load_prompt(name: str) -> str:
    with open(os.path.join(_PROMPTS_DIR, name), "r") as f:
        return f.read()


def run(manifest: dict, client, config: dict) -> AgentResult:
    files = manifest.get("csv", []) + manifest.get("text", [])
    data_block = read_files(files) if files else "(no additional data files)"

    milestone = config.get("milestone", {})
    config_block = (
        f"Business: {config['client']['business']}\n"
        f"Current level: {milestone.get('current_level', 1)} — {milestone.get('current_level_name', 'Founder Mode')}\n"
        f"Progress: {milestone.get('milestone_progress_pct', 0)}%\n"
        f"Next unlock: {milestone.get('next_unlock', 'unknown')}\n"
        f"Active offers: {', '.join(config['business']['active_offers'])}\n"
        f"Community size: {config['business'].get('community_size', 0)} members"
    )

    system_prompt = _load_prompt("milestone_system.txt")
    user_prompt = _load_prompt("milestone_user.txt").format(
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
        findings = parse_json(raw)
        return AgentResult(domain="milestone", mode="business", success=True, findings=findings, raw_text=raw)
    except json.JSONDecodeError as e:
        raw = locals().get("raw", "")
        return AgentResult(domain="milestone", mode="business", success=False,
                           error=f"JSON parse error: {e}", raw_text=raw)
    except Exception as e:
        return AgentResult(domain="milestone", mode="business", success=False, error=str(e))
