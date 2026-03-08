"""
SFS-OS Brief Writer
Converts AgentResult lists into formatted markdown briefs.

Two output formats:
  write_business_dashboard() — Weekly Business Dashboard (Monday 8am)
  write_personal_brief()     — Life Audit Brief (Sunday 8pm)
"""
from datetime import datetime
from typing import List
from agents.base import AgentResult


def _ts() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M Pacific")


def _date_slug() -> str:
    return datetime.now().strftime("%Y-%m-%d")


# ---------------------------------------------------------------------------
# Business Dashboard
# ---------------------------------------------------------------------------

def write_business_dashboard(results: List[AgentResult], config: dict, skipped: List[str]) -> str:
    lines = []
    nickname = config["client"]["nickname"]
    milestone = config["milestone"]

    lines.append(f"# NEO Gents Weekly Business Dashboard")
    lines.append(f"**{nickname} | Week of {_date_slug()}** | Prepared by Nori\n")
    lines.append("---\n")

    # --- Section 1: Milestone ---
    ms = _get(results, "milestone")
    lines.append("## Section 1: Level and Milestone Progress")
    if ms:
        f = ms.findings
        lines.append(f"- **Level:** {f.get('current_level')} — {f.get('current_level_name')}")
        lines.append(f"- **Progress:** {f.get('progress_pct')}% toward next milestone")
        lines.append(f"- **Blocking:** {f.get('blocking')}")
        lines.append(f"- **Next action:** {f.get('next_action')}")
        lines.append(f"- **Est. days to next milestone:** {f.get('days_to_next_milestone')}")
        lines.append(f"- **Next C-suite hire:** {milestone.get('next_csuite_hire', 'Revenue Team Lead')}")
        if f.get("evidence"):
            lines.append(f"\n> Evidence: {f['evidence']}")
    else:
        lines.append(f"- Level: {milestone['current_level']} — {milestone['current_level_name']}")
        lines.append(f"- Progress: {milestone['milestone_progress_pct']}%")
        lines.append(f"- Next unlock: {milestone['next_unlock']}")
    lines.append("")

    # --- Section 2: Team ---
    tm = _get(results, "team")
    lines.append("## Section 2: Team Roster Status")
    if tm:
        f = tm.findings
        for m in f.get("members", []):
            status_flag = {"active": "OK", "blocked": "BLOCKED", "idle": "IDLE"}.get(m["status"], m["status"])
            blocker = f" — {m['blocker']}" if m.get("blocker") else ""
            lines.append(f"- {m['name']} ({m['role']}) — {status_flag}{blocker}")
        if f.get("new_hires_this_week"):
            lines.append(f"\n**New hires this week:** {', '.join(f['new_hires_this_week'])}")
        lines.append(f"\n**Team health:** {f.get('team_health', '?').upper()} — {f.get('team_health_reason', '')}")
        lines.append(f"\n**Recommended action:** {f.get('recommended_action', '')}")
    else:
        for m in config["team"]["members"]:
            lines.append(f"- {m['name']} ({m['role']}) — active")
    lines.append("")

    # --- Section 3: Tasks (placeholder — no task agent yet) ---
    lines.append("## Section 3: Tasks This Week")
    lines.append("- No task file found in data/business/. Add a `tasks.txt` with completed and blocked items.")
    lines.append("")

    # --- Section 4: Revenue ---
    rv = _get(results, "revenue")
    lines.append("## Section 4: Revenue Signals")
    if rv:
        f = rv.findings
        lines.append(f"- **Leads in:** {f.get('leads_in', 'unknown')}")
        lines.append(f"- **Calls booked:** {f.get('calls_booked', 'unknown')}")
        lines.append(f"- **Proposals sent:** {f.get('proposals_sent', 'unknown')}")
        lines.append(f"- **Deals closed:** {f.get('deals_closed', 'unknown')}")
        lines.append(f"- **MRR:** {f.get('mrr_current', 'unknown')} | Trend: {f.get('mrr_trend', '?').upper()}")
        lines.append(f"- **Top lead source:** {f.get('top_lead_source', 'unknown')}")
        lines.append(f"- **Revenue gap:** {f.get('revenue_gap', 'unknown')}")
        lines.append(f"- **Quick win this week:** {f.get('quick_win', 'unknown')}")
        if f.get("data_note"):
            lines.append(f"\n> Data note: {f['data_note']}")
    else:
        lines.append("- No revenue data found. Add `leads.csv` or `crm_notes.txt` to data/business/.")
    lines.append("")

    # --- Section 5: Top 3 Priorities (synthesized from risk + milestone) ---
    lines.append("## Section 5: Top 3 Priorities This Week")
    priorities = _build_priorities(results, config)
    for i, p in enumerate(priorities[:3], 1):
        lines.append(f"{i}. {p}")
    lines.append("")

    # --- Section 6: Risk ---
    rk = _get(results, "risk")
    lines.append("## Section 6: One Risk or Blind Spot")
    if rk:
        f = rk.findings
        severity_flag = {"high": "HIGH", "medium": "MEDIUM", "low": "LOW"}.get(f.get("severity", ""), "?")
        lines.append(f"**[{severity_flag}] {f.get('risk_type', '?').upper()} — {f.get('risk_summary', '')}**")
        lines.append(f"\n- Evidence: {f.get('evidence', '')}")
        lines.append(f"- Recommended action: {f.get('recommended_action', '')}")
        lines.append(f"- Framework applied: {f.get('framework_applied', '')} — {f.get('framework_insight', '')}")
    else:
        lines.append("- Risk analysis unavailable (no data provided).")
    lines.append("")

    # --- Section 7: Framework Insight ---
    lines.append("## Section 7: Framework Insight of the Week")
    if rk and rk.findings.get("framework_applied"):
        lines.append(f"**{rk.findings['framework_applied']}**")
        lines.append(f"{rk.findings.get('framework_insight', '')}")
    else:
        lines.append("- No framework insight generated this week.")
    lines.append("")

    # --- Footer ---
    if skipped:
        lines.append(f"---\n*Agents skipped: {', '.join(skipped)}*")
    lines.append(f"*Generated: {_ts()} | SFS-OS v0*")

    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Personal Life Audit Brief
# ---------------------------------------------------------------------------

def write_personal_brief(results: List[AgentResult], config: dict, skipped: List[str]) -> str:
    lines = []
    nickname = config["client"]["nickname"]

    lines.append(f"# NEO Gents Life Audit Brief")
    lines.append(f"**{nickname} | Week of {_date_slug()}**\n")
    lines.append("---\n")

    # --- Money ---
    mn = _get(results, "money")
    lines.append("## Money: 3 Leaks, 3 Fixes")
    if mn:
        f = mn.findings
        leaks = f.get("leaks", [])
        fixes = f.get("fixes", [])
        for i, (leak, fix) in enumerate(zip(leaks, fixes), 1):
            lines.append(f"**Leak {i} — {leak.get('category','?').title()} ({leak.get('estimated_monthly_cost','?')}):** {leak.get('description','')}")
            lines.append(f"Fix: {fix.get('action','')} | Saves: {fix.get('saves','')} | {fix.get('how','')}")
            lines.append("")
        if f.get("total_monthly_recovery"):
            lines.append(f"> Total monthly recovery if all 3 fixes applied: **{f['total_monthly_recovery']}**")
        if f.get("summary"):
            lines.append(f"\n{f['summary']}")
    else:
        lines.append("- No bank CSV found in data/personal/. Add `bank_MONTH.csv` to get your money audit.")
    lines.append("")

    # --- Time ---
    tm = _get(results, "time")
    lines.append("## Time: 3 Time Leaks")
    if tm:
        f = tm.findings
        leaks = f.get("time_leaks", [])
        moves = f.get("reclaim_moves", [])
        for i, (leak, move) in enumerate(zip(leaks, moves), 1):
            lines.append(f"**Leak {i} — {leak.get('type','?').replace('_',' ').title()} ({leak.get('hours_lost_weekly','?')}):** {leak.get('description','')}")
            lines.append(f"Fix: {move.get('action','')} | Saves: {move.get('time_saved','')} | {move.get('how','')}")
            lines.append("")
        if f.get("total_hours_recoverable"):
            lines.append(f"> Total recoverable: **{f['total_hours_recoverable']}**")
        if f.get("summary"):
            lines.append(f"\n{f['summary']}")
    else:
        lines.append("- No calendar/task file found. Add `calendar.txt` to get your time audit.")
    lines.append("")

    # --- Growth ---
    gr = _get(results, "growth")
    lines.append("## Growth: 1 Move")
    if gr:
        f = gr.findings
        ob = f.get("outreach_batch", {})
        cp = f.get("content_post", {})
        ot = f.get("offer_tweak", {})
        lines.append(f"**Outreach:** {ob.get('count','?')} {ob.get('channel','DM')}s to {ob.get('target','')}. Angle: {ob.get('message_angle','')}")
        lines.append(f"\n**Content ({cp.get('platform','?')}):** {cp.get('topic','')}")
        lines.append(f"> Hook: \"{cp.get('hook','')}\"")
        lines.append(f"\n**Offer tweak — {ot.get('current_offer','?')}:** {ot.get('tweak','')} — {ot.get('rationale','')}")
        if f.get("summary"):
            lines.append(f"\n{f['summary']}")
    else:
        lines.append("- No goals or notes file found. Add `goals.txt` to get your growth move.")
    lines.append("")

    # --- Family ---
    fm = _get(results, "family")
    lines.append("## Family: 1 Next Step Per Generation")
    if fm:
        f = fm.findings
        for step in f.get("next_steps", []):
            lines.append(f"**{step.get('person','')} ({step.get('generation','?')}):** {step.get('next_step','')}")
            lines.append(f"> Why now: {step.get('why_now','')}")
            lines.append("")
        if f.get("data_note"):
            lines.append(f"> Note: {f['data_note']}")
        if f.get("summary"):
            lines.append(f"\n{f['summary']}")
    else:
        lines.append("- Family agent did not run.")
    lines.append("")

    # --- Footer ---
    if skipped:
        lines.append(f"---\n*Sections skipped: {', '.join(skipped)}*")
    lines.append(f"*Generated: {_ts()} | SFS-OS v0*")

    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Security Posture Brief
# ---------------------------------------------------------------------------

def write_security_brief(results: List[AgentResult], config: dict) -> str:
    lines = []
    nickname = config["client"]["nickname"]

    lines.append("# NEO Gents Security Posture Report")
    lines.append(f"**{nickname} | Week of {_date_slug()}** | Prepared by CISO\n")
    lines.append("---\n")

    sec = _get(results, "security")

    if not sec:
        lines.append("Security agent did not run or returned no findings.")
        lines.append(f"\n*Generated: {_ts()} | SFS-OS v0*")
        return "\n".join(lines)

    f = sec.findings
    risk_level = f.get("overall_risk_level", "unknown").upper()
    summary_counts = f.get("posture_summary", {})

    # --- Executive Summary ---
    lines.append("## Executive Summary")
    lines.append(f"**Overall Risk Level: {risk_level}**")
    if summary_counts:
        total = summary_counts.get("total_open", 0)
        lines.append(
            f"Open findings: {total} total — "
            f"{summary_counts.get('critical', 0)} critical, "
            f"{summary_counts.get('high', 0)} high, "
            f"{summary_counts.get('medium', 0)} medium, "
            f"{summary_counts.get('low', 0)} low"
        )
    if f.get("summary"):
        lines.append(f"\n{f['summary']}")
    lines.append("")

    # --- Top 3 Priorities ---
    lines.append("## Top 3 Priorities")
    for i, p in enumerate(f.get("top_3_priorities", [])[:3], 1):
        lines.append(f"{i}. {p}")
    lines.append("")

    # --- Findings by Severity ---
    findings = f.get("findings", [])
    severity_order = ["critical", "high", "medium", "low", "info"]
    for sev in severity_order:
        sev_findings = [x for x in findings if x.get("severity") == sev]
        if not sev_findings:
            continue
        lines.append(f"## {sev.upper()} Findings")
        for item in sev_findings:
            agent = item.get("agent", "?")
            domain = item.get("domain", "?")
            lines.append(f"**[{domain}/{agent}] {item.get('title', '')}**")
            lines.append(f"{item.get('detail', '')}")
            lines.append("")

    # --- Compliance Gaps ---
    gaps = f.get("compliance_gaps", [])
    if gaps:
        lines.append("## Compliance Gaps")
        for g in gaps:
            lines.append(f"- {g}")
        lines.append("")

    lines.append(f"*Generated: {_ts()} | SFS-OS v0*")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _get(results: List[AgentResult], domain: str):
    for r in results:
        if r.domain == domain and r.success:
            return r
    return None


def _build_priorities(results: List[AgentResult], config: dict) -> List[str]:
    priorities = []
    ms = _get(results, "milestone")
    if ms and ms.findings.get("next_action"):
        priorities.append(f"[MILESTONE] {ms.findings['next_action']}")
    rv = _get(results, "revenue")
    if rv and rv.findings.get("quick_win"):
        priorities.append(f"[REVENUE] {rv.findings['quick_win']}")
    rk = _get(results, "risk")
    if rk and rk.findings.get("recommended_action"):
        priorities.append(f"[RISK] {rk.findings['recommended_action']}")
    # Fill remaining slots if needed
    while len(priorities) < 3:
        priorities.append("Review last week's brief and confirm which items moved forward.")
    return priorities
