"""
SFS-OS Agent Base
Shared types used by all agents and the seed orchestrator.
"""
from dataclasses import dataclass, field
from typing import Optional


@dataclass
class AgentResult:
    domain: str           # "revenue" | "milestone" | "team" | "risk" | "money" | "time" | "growth" | "family"
    mode: str             # "business" | "personal"
    success: bool
    findings: dict        # Parsed JSON from LLM — domain-specific schema
    error: Optional[str] = None
    raw_text: Optional[str] = None   # Raw LLM response for debugging


# File type constants — used by data_scanner and agents to declare requirements
DATA_TYPE_CSV   = "csv"     # Bank exports, lead lists, revenue data
DATA_TYPE_TEXT  = "text"    # Goals docs, calendar dumps, CRM notes, family context
DATA_TYPE_JSON  = "json"    # Structured exports (team roster, event logs)
DATA_TYPE_PDF   = "pdf"     # Scanned documents (v1)
DATA_TYPE_IMAGE = "image"   # jpg, png, webp — Gemini Flash multimodal (v1)
DATA_TYPE_VIDEO = "video"   # mp4, mov — Gemini Flash multimodal (v1)
