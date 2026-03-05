"""
Family Agent
Reads family context doc and returns 1 next step per generation.
Runs with or without a family_context.txt — degrades gracefully using config.family.
"""
import json
import os
from agents.base import AgentResult, DATA_TYPE_TEXT, parse_json
from lib.client import get_client, ANALYSIS_MODEL
from lib.data_scanner import read_files

REQUIRED_DATA_TYPES = []  # Always runs — config.family is the fallback

_PROMPTS_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "prompts", "personal")


def _load_prompt(name: str) -> str:
    with open(os.path.join(_PROMPTS_DIR, name), "r") as f:
        return f.read()


def run(manifest: dict, client, config: dict) -> AgentResult:
    text_files = manifest.get("text", [])
    data_block = read_files(text_files) if text_files else "(no family_context.txt found — using config only)"

    family_members = config.get("family", {}).get("members", [])
    family_lines = [
        f"  - {m['name']} ({m['generation']})"
        for m in family_members
    ]
    config_block = (
        f"Person: {config['client']['nickname']}\n"
        f"Family members:\n" + "\n".join(family_lines)
    )

    system_prompt = _load_prompt("family_system.txt")
    user_prompt = _load_prompt("family_user.txt").format(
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
        return AgentResult(domain="family", mode="personal", success=True, findings=findings, raw_text=raw)
    except json.JSONDecodeError as e:
        return AgentResult(domain="family", mode="personal", success=False,
                           error=f"JSON parse error: {e}", raw_text=raw if "raw" in dir() else None)
    except Exception as e:
        return AgentResult(domain="family", mode="personal", success=False, error=str(e))
