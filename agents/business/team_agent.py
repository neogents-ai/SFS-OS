"""
Team Agent
Reviews team roster status from config + any project status notes.
Always runs — reads from config.team.
"""
import json
import os
from agents.base import AgentResult, DATA_TYPE_TEXT, parse_json
from lib.client import get_client, ANALYSIS_MODEL
from lib.data_scanner import read_files

REQUIRED_DATA_TYPES = []  # Always runs

_PROMPTS_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "prompts", "business")


def _load_prompt(name: str) -> str:
    with open(os.path.join(_PROMPTS_DIR, name), "r") as f:
        return f.read()


def run(manifest: dict, client, config: dict) -> AgentResult:
    text_files = manifest.get("text", [])
    json_files = manifest.get("json", [])
    data_block = read_files(text_files + json_files) if (text_files or json_files) else "(no project status files)"

    team_members = config.get("team", {}).get("members", [])
    roster_lines = [
        f"  - {m['name']} ({m['role']}) — Team: {m.get('team','?')} — Reports to: {m.get('reports_to','?')}"
        for m in team_members
    ]
    config_block = (
        f"Business: {config['client']['business']}\n"
        f"Milestone level: {config['milestone']['current_level_name']}\n"
        f"Current team roster:\n" + "\n".join(roster_lines)
    )

    system_prompt = _load_prompt("team_system.txt")
    user_prompt = _load_prompt("team_user.txt").format(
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
        return AgentResult(domain="team", mode="business", success=True, findings=findings, raw_text=raw)
    except json.JSONDecodeError as e:
        return AgentResult(domain="team", mode="business", success=False,
                           error=f"JSON parse error: {e}", raw_text=raw if "raw" in dir() else None)
    except Exception as e:
        return AgentResult(domain="team", mode="business", success=False, error=str(e))
