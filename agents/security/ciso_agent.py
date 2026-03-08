"""
CISO Agent — business track
Chief Information Security Officer for NEO Gents Consultancy.

Runs with --mode business. Assesses the current security posture of the
NEO Gents tech stack, persists findings to lib/db.py posture_items,
and returns an AgentResult for the security brief.

Always runs — no data files required. Uses config + open posture items
from previous runs as context.
"""
import json
import os
from datetime import datetime

from agents.base import AgentResult, parse_json
from lib.db import upsert_posture_item, get_open_posture_items, get_posture_summary

REQUIRED_DATA_TYPES = []  # Always runs

_PROMPTS_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "prompts", "security")


def _load_prompt(name: str) -> str:
    with open(os.path.join(_PROMPTS_DIR, name)) as f:
        return f.read()


def _build_config_block(config: dict) -> str:
    client = config.get("client", {})
    milestone = config.get("milestone", {})
    model_cfg = config.get("model", {})

    services = [
        "Oracle VPS (Ubuntu 24.04) — neo-gents-n8n — 167.234.209.88 (reserved IP)",
        "Caddy reverse proxy — HTTPS via Let's Encrypt",
        "n8n (Docker) — https://neogents.duckdns.org",
        "Ollama (Mistral) — 127.0.0.1:11434 (internal only)",
        "WireGuard VPN — wg0, 10.8.0.0/24, port 51820",
        "DuckDNS — updates every 5 min via cron",
        "SFS-OS — Python/OpenRouter AI pipeline",
        "OpenClaw gateway — 127.0.0.1:18789 (proxies to OpenRouter)",
        "GitHub — neogents-ai (public repos: SFS-OS, GOER, SFS-Supporter)",
    ]
    firewall = [
        "OCI Security List + iptables (BOTH layers active)",
        "Open ports: 22 (SSH), 80 (HTTP redirect), 443 (HTTPS)",
        "UFW NOT installed — iptables used directly",
    ]
    models_in_use = [
        f"Analysis: {model_cfg.get('analysis', 'anthropic/claude-sonnet-4-6')}",
        f"Routing: {model_cfg.get('routing', 'qwen/qwen-2.5-72b-instruct')}",
        f"Vision: {model_cfg.get('vision', 'google/gemini-2.0-flash-001')} (direct Gemini API, 3-key rotation)",
        f"CISO critical: {model_cfg.get('ciso_critical', 'anthropic/claude-opus-4-6')}",
    ]

    lines = [
        f"Business: {client.get('business', 'NEO Gents Consultancy')}",
        f"Founder: {client.get('nickname', 'Coach Berry')}, {client.get('city', 'Oakland, CA')}",
        f"Milestone: Level {milestone.get('current_level', 1)} — {milestone.get('current_level_name', 'Founder Mode')}",
        f"Team size: {len(config.get('team', {}).get('members', []))} AI agents",
        "",
        "Active Services:",
        *[f"  - {s}" for s in services],
        "",
        "Firewall:",
        *[f"  - {f}" for f in firewall],
        "",
        "AI Models in use:",
        *[f"  - {m}" for m in models_in_use],
        "",
        "Data processed: data/business/ and data/personal/ (local, gitignored)",
        "Secrets: OPENROUTER_API_KEY, GEMINI_API_KEY_1/2/3, GROK_API_KEY — stored in .env (gitignored)",
    ]
    return "\n".join(lines)


def _build_open_items_block() -> str:
    items = get_open_posture_items()
    if not items:
        return "No open posture items from previous runs."
    lines = []
    for item in items[:10]:  # cap at 10 to control token usage
        lines.append(
            f"  [{item['severity'].upper()}] {item['domain']}/{item['agent']}: "
            f"{item['title']} (open since {item['run_date']})"
        )
    return "\n".join(lines)


def _build_manifest_block(manifest: dict) -> str:
    all_files = []
    for ftype, paths in manifest.items():
        for p in paths:
            all_files.append(f"  {ftype}: {os.path.basename(p)}")
    if not all_files:
        return "No data files this run — assessment based on stack config only."
    return "\n".join(all_files)


def _persist_findings(findings: list, run_date: str) -> None:
    """Write each finding to posture_items via db.py upsert."""
    for f in findings:
        try:
            upsert_posture_item(
                domain=f.get("domain", "unknown"),
                agent=f.get("agent", "ciso"),
                title=f.get("title", "Untitled finding"),
                detail=f.get("detail", ""),
                severity=f.get("severity", "medium"),
                run_date=run_date,
            )
        except Exception as e:
            print(f"    [ciso] Warning: could not persist finding '{f.get('title')}': {e}")


def run(manifest: dict, client, config: dict) -> AgentResult:
    run_date = datetime.utcnow().strftime("%Y-%m-%d")
    ciso_model = config.get("model", {}).get("ciso", "qwen/qwen-2.5-72b-instruct")

    config_block   = _build_config_block(config)
    open_items     = _build_open_items_block()
    manifest_block = _build_manifest_block(manifest)

    system_prompt = _load_prompt("ciso_system.txt")
    user_prompt = _load_prompt("ciso_user.txt").format(
        config_block=config_block,
        open_items_block=open_items,
        manifest_block=manifest_block,
    )

    raw = None
    try:
        response = client.chat.completions.create(
            model=ciso_model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user",   "content": user_prompt},
            ],
            temperature=0.2,
            max_tokens=2000,
        )
        raw = response.choices[0].message.content.strip()
        findings_data = parse_json(raw)

        # Persist findings to SQLite
        _persist_findings(findings_data.get("findings", []), run_date)

        # Attach running posture summary counts
        findings_data["posture_summary"] = get_posture_summary()

        return AgentResult(
            domain="security",
            mode="business",
            success=True,
            findings=findings_data,
            raw_text=raw,
        )

    except json.JSONDecodeError as e:
        return AgentResult(
            domain="security", mode="business", success=False,
            error=f"JSON parse error: {e}", raw_text=raw,
        )
    except Exception as e:
        return AgentResult(
            domain="security", mode="business", success=False, error=str(e),
        )
