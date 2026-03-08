"""
SFS-OS Inbox Classifier
Reads files from data/inbox/, uses AI to decide if each file is
business or personal, then moves it to the right subfolder.

Business: leads, CRM, revenue, client data, team, sales, business goals
Personal: bank statements, spending, calendar, personal goals, family, health
"""
import json
import os
import shutil
from pathlib import Path

from lib.data_scanner import EXTENSION_MAP, read_files
from lib.client import ROUTING_MODEL

SYSTEM_PROMPT = """You classify data files for an AI life audit system.

Given a filename and content preview, classify the file as:
- "business" — leads, CRM notes, revenue data, client info, team data, business goals, sales pipeline
- "personal" — bank statements, personal spending, calendar, personal goals, family context, health

Respond ONLY with valid JSON: {"classification": "business", "reason": "..."}
or {"classification": "personal", "reason": "..."}
"""


def classify_inbox(base_dir: Path, client) -> int:
    """
    Scan data/inbox/, classify each file, move to data/business/ or data/personal/.
    Returns number of files moved.
    """
    inbox = base_dir / "data" / "inbox"
    inbox.mkdir(parents=True, exist_ok=True)

    files = [
        f for f in sorted(os.listdir(inbox))
        if not f.startswith(("_", "."))
        and os.path.splitext(f)[1].lower() in EXTENSION_MAP
    ]

    if not files:
        return 0

    print(f"\n[classifier] {len(files)} file(s) in inbox — routing now...")

    moved = 0
    for filename in files:
        filepath = str(inbox / filename)
        content = read_files([filepath], max_chars=3000)
        prompt = f"Filename: {filename}\n\nContent preview:\n{content}"

        try:
            response = client.chat.completions.create(
                model=ROUTING_MODEL,
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": prompt},
                ],
                max_tokens=80,
                temperature=0,
            )
            raw = response.choices[0].message.content.strip()
            result = json.loads(raw)
            category = result.get("classification", "personal")
            reason = result.get("reason", "")
        except Exception as e:
            print(f"  [classifier] Could not classify {filename}: {e} — defaulting to personal")
            category = "personal"
            reason = "classification failed"

        dest = base_dir / "data" / category
        dest.mkdir(exist_ok=True)
        shutil.move(filepath, str(dest / filename))
        print(f"  [classifier] {filename} → {category}/ ({reason})")
        moved += 1

    return moved
