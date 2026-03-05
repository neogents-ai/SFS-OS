"""
Risk Agent
Synthesizes all available data and identifies the top risk or blind spot.
Always runs — this is Chet's most important output.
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
    all_files = (
        manifest.get("csv", []) +
        manifest.get("text", []) +
        manifest.get("json", [])
    )
    data_block = read_files(all_files) if all_files else "(no data files — assessment based on config only)"

    milestone = config.get("milestone", {})
    team_count = len(config.get("team", {}).get("members", []))
    config_block = (
        f"Business: {config['client']['business']}\n"
        f"Founder: {config['client']['nickname']}, {config['client']['city']}\n"
        f"Milestone level: {milestone.get('current_level', 1)} — {milestone.get('current_level_name', 'Founder Mode')}\n"
        f"Progress: {milestone.get('milestone_progress_pct', 0)}%\n"
        f"Next unlock: {milestone.get('next_unlock', 'unknown')}\n"
        f"Team size: {team_count} members\n"
        f"Active offers: {', '.join(config['business']['active_offers'])}\n"
        f"Community: {config['business'].get('community_size', 0)} members"
    )

    system_prompt = _load_prompt("risk_system.txt")
    user_prompt = _load_prompt("risk_user.txt").format(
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
        return AgentResult(domain="risk", mode="business", success=True, findings=findings, raw_text=raw)
    except json.JSONDecodeError as e:
        return AgentResult(domain="risk", mode="business", success=False,
                           error=f"JSON parse error: {e}", raw_text=raw if "raw" in dir() else None)
    except Exception as e:
        return AgentResult(domain="risk", mode="business", success=False, error=str(e))
