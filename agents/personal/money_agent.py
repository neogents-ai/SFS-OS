"""
Money Agent
Scans bank export CSV files and identifies 3 leaks with 3 fixes.
Required data types: csv
"""
import json
import os
from agents.base import AgentResult, DATA_TYPE_CSV
from lib.client import get_client, ANALYSIS_MODEL
from lib.data_scanner import read_files

REQUIRED_DATA_TYPES = [DATA_TYPE_CSV]

_PROMPTS_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "prompts", "personal")


def _load_prompt(name: str) -> str:
    with open(os.path.join(_PROMPTS_DIR, name), "r") as f:
        return f.read()


def run(manifest: dict, client, config: dict) -> AgentResult:
    csv_files = manifest.get("csv", [])
    data_block = read_files(csv_files)

    family_members = config.get("family", {}).get("members", [])
    self_name = next((m["name"] for m in family_members if m["generation"] == "self"), config["client"]["nickname"])
    config_block = (
        f"Person: {self_name}\n"
        f"City: {config['client']['city']}\n"
        f"Bank accounts: {', '.join(config.get('money', {}).get('bank_names', ['unknown']))}"
        if "money" in config else
        f"Person: {self_name}\nCity: {config['client']['city']}"
    )

    system_prompt = _load_prompt("money_system.txt")
    user_prompt = _load_prompt("money_user.txt").format(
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
        return AgentResult(domain="money", mode="personal", success=True, findings=findings, raw_text=raw)
    except json.JSONDecodeError as e:
        return AgentResult(domain="money", mode="personal", success=False,
                           error=f"JSON parse error: {e}", raw_text=raw if "raw" in dir() else None)
    except Exception as e:
        return AgentResult(domain="money", mode="personal", success=False, error=str(e))
