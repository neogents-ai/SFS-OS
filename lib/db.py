"""
SFS-OS Database Layer
SQLite persistence for posture items and API usage tracking.

Tables:
  posture_items  — security/IT findings that persist across runs
  meter_events   — API call log for usage tracking
"""
import sqlite3
import os
from datetime import datetime
from typing import Optional

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "sfs_os.db")

SEVERITY_LEVELS = ("critical", "high", "medium", "low", "info")
STATUS_VALUES   = ("open", "closed", "accepted", "wont_fix")


# ---------------------------------------------------------------------------
# Init
# ---------------------------------------------------------------------------

def init_db(db_path: str = DB_PATH) -> None:
    """Create tables if they don't exist. Safe to call on every run."""
    os.makedirs(os.path.dirname(os.path.abspath(db_path)), exist_ok=True)
    with _conn(db_path) as c:
        c.executescript("""
            CREATE TABLE IF NOT EXISTS posture_items (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                run_date    TEXT    NOT NULL,
                domain      TEXT    NOT NULL,
                agent       TEXT    NOT NULL,
                title       TEXT    NOT NULL,
                detail      TEXT,
                severity    TEXT    NOT NULL DEFAULT 'medium',
                status      TEXT    NOT NULL DEFAULT 'open',
                source_file TEXT,
                created_at  TEXT    NOT NULL,
                updated_at  TEXT    NOT NULL,
                resolved_at TEXT
            );

            CREATE TABLE IF NOT EXISTS meter_events (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                run_date    TEXT    NOT NULL,
                agent       TEXT    NOT NULL,
                model       TEXT    NOT NULL,
                prompt_tokens   INTEGER DEFAULT 0,
                completion_tokens INTEGER DEFAULT 0,
                total_tokens    INTEGER DEFAULT 0,
                latency_ms  INTEGER DEFAULT 0,
                success     INTEGER DEFAULT 1,
                created_at  TEXT    NOT NULL
            );
        """)


# ---------------------------------------------------------------------------
# posture_items CRUD
# ---------------------------------------------------------------------------

def upsert_posture_item(
    domain: str,
    agent: str,
    title: str,
    detail: str = "",
    severity: str = "medium",
    source_file: str = "",
    run_date: str = "",
    db_path: str = DB_PATH,
) -> int:
    """
    Insert a posture item. If an open item with the same domain+agent+title
    already exists, update its detail and run_date instead of duplicating.
    Returns the row id.
    """
    now = _now()
    run_date = run_date or now[:10]
    if severity not in SEVERITY_LEVELS:
        severity = "medium"

    with _conn(db_path) as c:
        existing = c.execute(
            "SELECT id FROM posture_items WHERE domain=? AND agent=? AND title=? AND status='open' LIMIT 1",
            (domain, agent, title),
        ).fetchone()

        if existing:
            c.execute(
                "UPDATE posture_items SET detail=?, severity=?, source_file=?, run_date=?, updated_at=? WHERE id=?",
                (detail, severity, source_file, run_date, now, existing[0]),
            )
            return existing[0]
        else:
            cur = c.execute(
                """INSERT INTO posture_items
                   (run_date, domain, agent, title, detail, severity, status, source_file, created_at, updated_at)
                   VALUES (?,?,?,?,?,?,?,?,?,?)""",
                (run_date, domain, agent, title, detail, severity, "open", source_file, now, now),
            )
            return cur.lastrowid


def resolve_posture_item(item_id: int, status: str = "closed", db_path: str = DB_PATH) -> None:
    """Mark a posture item resolved (closed / accepted / wont_fix)."""
    if status not in STATUS_VALUES:
        status = "closed"
    now = _now()
    with _conn(db_path) as c:
        c.execute(
            "UPDATE posture_items SET status=?, resolved_at=?, updated_at=? WHERE id=?",
            (status, now, now, item_id),
        )


def get_open_posture_items(domain: Optional[str] = None, db_path: str = DB_PATH) -> list:
    """Return all open posture items, optionally filtered by domain."""
    with _conn(db_path) as c:
        if domain:
            rows = c.execute(
                "SELECT * FROM posture_items WHERE status='open' AND domain=? ORDER BY severity, run_date DESC",
                (domain,),
            ).fetchall()
        else:
            rows = c.execute(
                "SELECT * FROM posture_items WHERE status='open' ORDER BY severity, run_date DESC"
            ).fetchall()
    return [_row_to_dict(r) for r in rows]


def get_posture_summary(db_path: str = DB_PATH) -> dict:
    """Return counts by severity for open items — used by CISO dashboard."""
    with _conn(db_path) as c:
        rows = c.execute(
            "SELECT severity, COUNT(*) FROM posture_items WHERE status='open' GROUP BY severity"
        ).fetchall()
    counts = {s: 0 for s in SEVERITY_LEVELS}
    for severity, count in rows:
        counts[severity] = count
    counts["total_open"] = sum(counts.values())
    return counts


# ---------------------------------------------------------------------------
# meter_events
# ---------------------------------------------------------------------------

def log_meter_event(
    agent: str,
    model: str,
    prompt_tokens: int = 0,
    completion_tokens: int = 0,
    latency_ms: int = 0,
    success: bool = True,
    run_date: str = "",
    db_path: str = DB_PATH,
) -> None:
    """Log a single API call. Called by meter agent or base agent after each LLM call."""
    now = _now()
    run_date = run_date or now[:10]
    total = prompt_tokens + completion_tokens
    with _conn(db_path) as c:
        c.execute(
            """INSERT INTO meter_events
               (run_date, agent, model, prompt_tokens, completion_tokens, total_tokens, latency_ms, success, created_at)
               VALUES (?,?,?,?,?,?,?,?,?)""",
            (run_date, agent, model, prompt_tokens, completion_tokens, total, latency_ms, int(success), now),
        )


def get_meter_summary(run_date: Optional[str] = None, db_path: str = DB_PATH) -> dict:
    """Return token usage totals, optionally filtered to a single run_date."""
    with _conn(db_path) as c:
        if run_date:
            rows = c.execute(
                """SELECT agent, model, SUM(prompt_tokens), SUM(completion_tokens), SUM(total_tokens),
                          COUNT(*), AVG(latency_ms)
                   FROM meter_events WHERE run_date=? GROUP BY agent, model ORDER BY agent""",
                (run_date,),
            ).fetchall()
        else:
            rows = c.execute(
                """SELECT agent, model, SUM(prompt_tokens), SUM(completion_tokens), SUM(total_tokens),
                          COUNT(*), AVG(latency_ms)
                   FROM meter_events GROUP BY agent, model ORDER BY agent"""
            ).fetchall()

    events = []
    totals = {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0, "calls": 0}
    for r in rows:
        entry = {
            "agent": r[0], "model": r[1],
            "prompt_tokens": r[2] or 0, "completion_tokens": r[3] or 0,
            "total_tokens": r[4] or 0, "calls": r[5] or 0,
            "avg_latency_ms": round(r[6] or 0),
        }
        events.append(entry)
        totals["prompt_tokens"]     += entry["prompt_tokens"]
        totals["completion_tokens"] += entry["completion_tokens"]
        totals["total_tokens"]      += entry["total_tokens"]
        totals["calls"]             += entry["calls"]

    return {"events": events, "totals": totals}


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _conn(db_path: str) -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn


def _now() -> str:
    return datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")


def _row_to_dict(row: sqlite3.Row) -> dict:
    return dict(row)
