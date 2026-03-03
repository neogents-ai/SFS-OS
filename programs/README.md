# SFS-OS Programs

A program is how you extend the OS to any life domain — no Python required.
Each program plugs into the weekly Life Audit Brief as its own section.

## What this is for

This OS is a tool for Foundational Black Americans.
The goal is self-directed wealth building — closing the gap through real action, not motivation.

Programs are the extension layer. As the community's needs evolve, the OS evolves with them.
You add a program when a new domain of life needs to be tracked and improved weekly.

## How a program works

Every program follows the same loop:
1. Drop data in `data/personal/` or `data/business/`
2. The program reads it through its system prompt
3. It produces: 3 findings + 1 next step + checkpoint progress
4. That section appears in the weekly brief

No speeches. No theory. One action per week.

## How to add a program (no Python required)

1. Copy `programs/PROGRAM_TEMPLATE/` to `programs/<your-program-name>/`
2. Edit `config.json` — set id, label, checkpoints for this domain
3. Edit `system.txt` — what signals does the AI look for?
4. Edit `user.txt` — what does it answer each week?
5. Register in `config/neo_gents.json` under `"programs"` array with `"active": true`
6. Drop the client's data in `data/personal/` and run `seed.py`

## Program config structure

```json
{
  "id": "program-name",
  "label": "Human-Readable Name",
  "mode": "personal",
  "active": true,
  "data_types": ["csv", "txt"],
  "output_section": "Section Title in Brief",
  "system_prompt": "programs/program-name/system.txt",
  "user_prompt": "programs/program-name/user.txt",
  "checkpoints": [
    "Step 1 — first concrete milestone",
    "Step 2 — mid-point milestone",
    "Step 3 — goal reached"
  ]
}
```

## When to add a program vs. a Python agent

| Situation | Use |
|-----------|-----|
| New life domain, text/CSV data | programs/ template (no Python) |
| Complex multi-step data logic needed | agents/<mode>/<name>_agent.py |

Start with the template. Write Python only if the template can't handle it.

## This file evolves

The programs in this OS will grow over time.
Add a row to this table when you install a new program.

| Program ID | Domain | Status |
|------------|--------|--------|
| (none yet) | | |
