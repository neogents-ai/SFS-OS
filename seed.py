#!/usr/bin/env python3
"""
SFS-OS Seed Agent — Nori
COO and Chief of Staff, NEO Gents Consultancy

Runs every week. Scans data/, applies Nori's decision filter,
dispatches domain agents, assembles and saves weekly briefs.

Usage:
  python seed.py              # Run both business + personal
  python seed.py --mode business
  python seed.py --mode personal

Data drops:
  data/inbox/     — drop anything here, AI routes it automatically
  data/business/  — or drop directly: leads.csv, crm_notes.txt, revenue_ytd.csv
  data/personal/  — or drop directly: bank_MONTH.csv, calendar.txt, goals.txt
"""
import argparse
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

from dotenv import load_dotenv

# ---------------------------------------------------------------------------
# Bootstrap
# ---------------------------------------------------------------------------
BASE_DIR = Path(__file__).parent
load_dotenv(BASE_DIR / ".env")


def _data_root(config: dict) -> Path:
    """Return the data drop folder — Desktop/<hq_name> if it exists, else BASE_DIR/data."""
    hq = config.get("hq_name", "")
    desktop = Path.home() / "Desktop" / hq
    if hq and desktop.exists():
        return desktop
    return BASE_DIR / "data"

from lib.client import get_client, ANALYSIS_MODEL, ROUTING_MODEL
from lib.data_scanner import scan, has_data
from lib.brief_writer import write_business_dashboard, write_personal_brief, write_security_brief, _date_slug
from lib.classifier import classify_inbox
from lib.discord_stub import post_dashboard
from lib.db import init_db

from agents.base import DATA_TYPE_CSV, DATA_TYPE_TEXT, DATA_TYPE_JSON
import agents.business.revenue_agent   as revenue_agent
import agents.business.milestone_agent as milestone_agent
import agents.business.team_agent      as team_agent
import agents.business.risk_agent      as risk_agent
import agents.personal.money_agent     as money_agent
import agents.personal.time_agent      as time_agent
import agents.security.ciso_agent      as ciso_agent
import agents.personal.growth_agent    as growth_agent
import agents.personal.family_agent    as family_agent


# ---------------------------------------------------------------------------
# Config + Memory
# ---------------------------------------------------------------------------

def load_config() -> dict:
    config_path = BASE_DIR / "config" / "neo_gents.json"
    with open(config_path) as f:
        return json.load(f)


def load_persona(config: dict) -> tuple[str, str]:
    """Return (persona_id, system_prompt_text) for the configured persona."""
    persona_id = config.get("persona", "nori")
    persona_path = BASE_DIR / "prompts" / "personas" / f"{persona_id}.txt"
    if not persona_path.exists():
        print(f"  [nori] WARNING: persona file not found: {persona_path}. Falling back to nori.")
        persona_id = "nori"
        persona_path = BASE_DIR / "prompts" / "personas" / "nori.txt"
    system_prompt = persona_path.read_text()
    return persona_id, system_prompt


def read_memory(persona_id: str = "nori") -> str:
    mem_path = BASE_DIR / "memory" / f"{persona_id}-memory.md"
    if mem_path.exists():
        return mem_path.read_text()
    return ""


def update_memory(results: list, config: dict, persona_id: str = "nori"):
    mem_path = BASE_DIR / "memory" / f"{persona_id}-memory.md"
    now = datetime.now().strftime("%Y-%m-%d %H:%M")

    milestone = config.get("milestone", {})
    ms_result = next((r for r in results if r.domain == "milestone" and r.success), None)
    if ms_result:
        pct = ms_result.findings.get("progress_pct", milestone.get("milestone_progress_pct", 0))
        blocking = ms_result.findings.get("blocking", "unknown")
        next_action = ms_result.findings.get("next_action", "")
    else:
        pct = milestone.get("milestone_progress_pct", 0)
        blocking = milestone.get("next_unlock", "unknown")
        next_action = ""

    rk_result = next((r for r in results if r.domain == "risk" and r.success), None)
    risk_summary = rk_result.findings.get("risk_summary", "None logged.") if rk_result else "None logged."

    rv_result = next((r for r in results if r.domain == "revenue" and r.success), None)
    mrr = rv_result.findings.get("mrr_current", "$0") if rv_result else "$0"
    leads = rv_result.findings.get("leads_in", "0") if rv_result else "0"

    content = f"""# {persona_id.title()} Memory File
**Agent:** {persona_id.title()} — NEO Gents Consultancy
**Last updated:** {now}

---

## Key Decisions This Week
- Brief generated on {_date_slug()}. All available agents ran.

---

## Active Clients
- None yet. Level {milestone.get('current_level', 1)} {milestone.get('current_level_name', 'Founder Mode')}.

---

## Milestone Progress
- Current Level: {milestone.get('current_level', 1)} — {milestone.get('current_level_name', 'Founder Mode')}
- Progress: {pct}%
- Blocking: {blocking}
- Next action: {next_action}

---

## Last Hire
- Last approved: None
- Last pending: None

---

## Open Risks / Blockers
- {risk_summary}

---

## Revenue Signals (Last Run)
- Leads in: {leads}
- MRR: {mrr}

---

## Notes for Next Run
- Check if blocking condition above has changed before running agents.
"""
    mem_path.write_text(content)
    print(f"  [{persona_id}] Memory updated: {mem_path}")


# ---------------------------------------------------------------------------
# Event Log
# ---------------------------------------------------------------------------

def emit_event(activity_type: str, status: str, config: dict, artifact_ref: str = None):
    log_path = BASE_DIR / "logs" / "events.jsonl"
    log_path.parent.mkdir(exist_ok=True)
    event = {
        "agent_id": config.get("persona", "nori"),
        "parent_agent_id": None,
        "role": config.get("persona", "nori"),
        "task_id": f"nori_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
        "activity_type": activity_type,
        "artifact_ref": artifact_ref,
        "status": status,
        "current_level": config.get("milestone", {}).get("current_level", 1),
        "milestone_progress": config.get("milestone", {}).get("milestone_progress_pct", 0),
        "needs_human": False,
        "framework_applied": None,
        "model_used": ANALYSIS_MODEL,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }
    with open(log_path, "a") as f:
        f.write(json.dumps(event) + "\n")


# ---------------------------------------------------------------------------
# Decision Filter
# ---------------------------------------------------------------------------

def run_decision_filter(business_manifest: dict, personal_manifest: dict):
    print("\n[nori] Applying decision filter...")
    has_biz = "YES" if has_data(business_manifest, "csv", "text") else "NO — add business data files"
    print(f"  1. Revenue support in 30 days?  {has_biz}")
    print(f"  2. Existing team member handles?  NO — Nori is orchestrating")
    print(f"  3. Coach Berry bottleneck?  CHECKING — milestone agent will assess")
    print(f"  4. Broken manual process?  CHECKING — risk agent will assess")
    print(f"  5. Framework applied?  Nate Herk (clean handoffs), Alicia Lyttle (fix before automate)")
    print(f"  6. Time cost?  Running {sum(1 for m in [business_manifest, personal_manifest] if any(m.values()))} data dirs")


# ---------------------------------------------------------------------------
# Business Run
# ---------------------------------------------------------------------------

def run_business(config: dict, client) -> tuple[list, list]:
    data_dir = str(_data_root(config) / "business")
    manifest = scan(data_dir)
    results = []
    skipped = []

    print("\n[nori] Running business agents...")

    # Revenue — needs csv or text
    if has_data(manifest, DATA_TYPE_CSV, DATA_TYPE_TEXT):
        print("  [revenue] Running...")
        results.append(revenue_agent.run(manifest, client, config))
        _log_result(results[-1])
    else:
        skipped.append("revenue (no leads.csv or crm_notes.txt)")
        print("  [revenue] Skipped — no CSV or text files in data/business/")

    # Milestone — always runs
    print("  [milestone] Running...")
    results.append(milestone_agent.run(manifest, client, config))
    _log_result(results[-1])

    # Team — always runs
    print("  [team] Running...")
    results.append(team_agent.run(manifest, client, config))
    _log_result(results[-1])

    # Risk — always runs (synthesizes everything)
    print("  [risk] Running...")
    results.append(risk_agent.run(manifest, client, config))
    _log_result(results[-1])

    return results, skipped


# ---------------------------------------------------------------------------
# Personal Run
# ---------------------------------------------------------------------------

def run_personal(config: dict, client) -> tuple[list, list]:
    data_dir = str(_data_root(config) / "personal")
    manifest = scan(data_dir)
    results = []
    skipped = []

    print("\n[nori] Running personal agents...")

    # Money — needs csv
    if has_data(manifest, DATA_TYPE_CSV):
        print("  [money] Running...")
        results.append(money_agent.run(manifest, client, config))
        _log_result(results[-1])
    else:
        skipped.append("money (no bank CSV)")
        print("  [money] Skipped — add bank_MONTH.csv to data/personal/")

    # Time — needs text
    if has_data(manifest, DATA_TYPE_TEXT):
        print("  [time] Running...")
        results.append(time_agent.run(manifest, client, config))
        _log_result(results[-1])
    else:
        skipped.append("time (no calendar/task text)")
        print("  [time] Skipped — add calendar.txt to data/personal/")

    # Growth — needs text
    if has_data(manifest, DATA_TYPE_TEXT):
        print("  [growth] Running...")
        results.append(growth_agent.run(manifest, client, config))
        _log_result(results[-1])
    else:
        skipped.append("growth (no goals/notes text)")
        print("  [growth] Skipped — add goals.txt to data/personal/")

    # Family — always runs (degrades to config.family)
    print("  [family] Running...")
    results.append(family_agent.run(manifest, client, config))
    _log_result(results[-1])

    return results, skipped


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _log_result(result):
    if result.success:
        print(f"    OK — {result.domain}")
    else:
        print(f"    FAIL — {result.domain}: {result.error}")


def save_brief(content: str, suffix: str) -> Path:
    briefs_dir = BASE_DIR / "briefs"
    briefs_dir.mkdir(exist_ok=True)
    path = briefs_dir / f"{_date_slug()}-{suffix}.md"
    path.write_text(content)
    return path


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(description="SFS-OS Seed Agent — Nori")
    parser.add_argument("--mode", choices=["business", "personal", "both"], default="both",
                        help="Which brief to generate (default: both)")
    args = parser.parse_args()

    print("=" * 60)
    print("SFS-OS — Nori | NEO Gents Consultancy")
    print(f"Run time: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print("=" * 60)

    config = load_config()
    persona_id, persona_prompt = load_persona(config)
    nickname = config["client"]["nickname"]
    print(f"\n[nori/{persona_id}] Good morning, {nickname}. Running your weekly brief.")
    print(f"[nori/{persona_id}] Persona: {persona_id} | Mascot: Nori Maki")

    # Read memory from last session
    memory = read_memory(persona_id)
    if memory:
        print(f"[nori/{persona_id}] Memory loaded from last session.")

    try:
        client = get_client()
    except EnvironmentError as e:
        print(f"\n[nori] ERROR: {e}")
        sys.exit(1)

    # Initialize database (creates tables if they don't exist)
    init_db()

    emit_event("plan", "active", config)

    # Route any files dropped into data/inbox/ before scanning
    classify_inbox(BASE_DIR, client)

    biz_manifest = scan(str(_data_root(config) / "business"))
    per_manifest  = scan(str(_data_root(config) / "personal"))
    run_decision_filter(biz_manifest, per_manifest)

    all_results = []

    if args.mode in ("business", "both"):
        biz_results, biz_skipped = run_business(config, client)
        all_results.extend(biz_results)
        brief = write_business_dashboard(biz_results, config, biz_skipped)
        path = save_brief(brief, "business")
        print(f"\n[nori] Business dashboard saved: {path}")
        post_dashboard(brief, config)
        emit_event("dashboard", "done", config, artifact_ref=str(path))

        # CISO security brief — business track only
        print("  [ciso] Running security posture scan...")
        sec_result = ciso_agent.run(biz_manifest, client, config)
        all_results.append(sec_result)
        _log_result(sec_result)
        sec_brief = write_security_brief([sec_result], config)
        path = save_brief(sec_brief, "security")
        print(f"[nori] Security brief saved: {path}")
        emit_event("dashboard", "done", config, artifact_ref=str(path))

    if args.mode in ("personal", "both"):
        per_results, per_skipped = run_personal(config, client)
        all_results.extend(per_results)
        brief = write_personal_brief(per_results, config, per_skipped)
        path = save_brief(brief, "personal")
        print(f"[nori] Personal brief saved: {path}")
        emit_event("dashboard", "done", config, artifact_ref=str(path))

    update_memory(all_results, config, persona_id)

    successes = sum(1 for r in all_results if r.success)
    failures  = sum(1 for r in all_results if not r.success)
    print(f"\n[nori] Done. {successes} agents OK, {failures} failed.")
    print(f"[nori] Next step: open briefs/{_date_slug()}-*.md and review.")
    print("=" * 60)


if __name__ == "__main__":
    main()
