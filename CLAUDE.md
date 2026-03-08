# SFS-OS — Claude Code Context
# SoulFood Sushi OS | NEO Gents Consultancy
# Nori Maki is the mascot. Nori is the seed agent persona for business mode.

## What this repo is
SoulFood Sushi OS is NEO Gents' life audit operating system for Foundational Black Americans.
One seed agent (Nori Maki) scans a project folder, dispatches domain agents, and produces two weekly outputs:
- Weekly Business Dashboard (Monday 8am Pacific)
- Life Audit Brief (Sunday 8pm Pacific)

Mascot: Nori Maki — Matrix meets Wakanda. Three modes: Nori (business), Family CFO (parents, seniors 55+, everyday people), Mentor (student).

## Stack
- Python 3.11+
- OpenClaw gateway at 127.0.0.1:18789 on Oracle Cloud VPS
- OpenRouter backend (handles Claude, Qwen2.5, Gemini Flash via one key)
- Cron on VPS fires seed.py weekly

## File map
```
seed.py                         ← entry point — run this
agents/base.py                  ← AgentResult + DATA_TYPE constants
agents/business/                ← revenue, milestone, team, risk agents
agents/personal/                ← money, time, growth, family agents
lib/client.py                   ← OpenRouter/OpenClaw client factory
lib/data_scanner.py             ← scans data/ → manifest dict
lib/brief_writer.py             ← JSON findings → markdown output
lib/discord_stub.py             ← disabled Discord poster (v0)
prompts/nori_system.txt         ← legacy (replaced by prompts/personas/)
prompts/personas/               ← Nori Maki persona system prompts (3 modes)
prompts/business/               ← business domain system + user prompts
prompts/personal/               ← personal domain system + user prompts
programs/                       ← plug-in life programs (no Python required)
programs/PROGRAM_TEMPLATE/      ← copy this to add a new program
mascots/nori_maki.md            ← Nori Maki character bible + animation states
config/neo_gents.json           ← client profile, persona, programs, model config
memory/nori-memory.md           ← seed agent reads/updates this each run (gitignored)
data/business/                  ← DROP business data files here (gitignored)
data/personal/                  ← DROP personal data files here (gitignored)
briefs/                         ← auto-generated output (gitignored)
infra/setup_vps.sh              ← Oracle VPS bootstrap script
deploy/cron_entry.txt           ← paste into crontab -e
```

## Data file conventions
Drop files into data/business/ or data/personal/ before running seed.py.
File naming is flexible. Extension determines type:
- .csv  → bank exports, lead lists, revenue data
- .txt  → goals, calendar dumps, CRM notes, family context
- .md   → same as .txt
- .json → structured exports (team roster, etc.)
Files starting with _ or . are ignored (use for scratch/temp files).

## How to switch persona (no Python)
The OS has three personas — all embodied by Nori Maki.
Edit one line in config/neo_gents.json:
```json
"persona": "nori"          // business owner — COO mode
"persona": "family_cfo"    // parents, seniors (55+), everyday people — Family CFO mode
"persona": "mentor"  // student — Life Advisor mode
```
Each persona loads a different system prompt from prompts/personas/.
Agent registry and brief format stay the same.

## How to add a program (no Python)
Programs are plug-in life modules — credit, home ownership, business formation, legal, finance, anything.
This OS will evolve. Every new domain the community needs gets a program.
1. Copy programs/PROGRAM_TEMPLATE/ to programs/<your-program>/
2. Edit config.json, system.txt, user.txt for that domain
3. Register in config/neo_gents.json under "programs" array with "active": true
4. Drop data in data/personal/ and run seed.py
See programs/README.md for full docs.

## How to edit prompts without touching Python
All domain logic lives in prompts/*.txt files.
Edit prompts/personal/money_system.txt to change what Claude looks for in bank data.
Edit prompts/business/risk_system.txt to change how Nori frames risk.
No code changes needed. Just edit the txt file and re-run seed.py.

## How to add a new domain agent (requires Python)
1. Create agents/<mode>/<name>_agent.py following the pattern in existing agents.
2. Set REQUIRED_DATA_TYPES = [DATA_TYPE_CSV] or [] for always-run.
3. Add a run(manifest, client, config) function that returns AgentResult.
4. Create prompts/<mode>/<name>_system.txt and <name>_user.txt.
5. Import and register the agent in seed.py AGENT_REGISTRY section.
6. Add rendering logic to lib/brief_writer.py.

## Running locally (test without VPS)
```bash
pip install -r requirements.txt
cp .env.example .env
# Edit .env: set OPENROUTER_API_KEY and OPENCLAW_BASE_URL=https://openrouter.ai/api/v1
# Drop a sample CSV in data/personal/
python seed.py
# Check briefs/ for output
```

## Model config
Edit config/neo_gents.json to change models:
- model.analysis: Claude model for strategic work (default: anthropic/claude-sonnet-4-6)
- model.routing:  Qwen model for routing/summaries (default: qwen/qwen-2.5-72b-instruct)
- model.vision:   Gemini model for images/video (default: google/gemini-2.0-flash-001, v1 only)

## Model routing priority (lib/free_router.py)
All agents should call lib/free_router instead of lib/client directly to minimize API spend.
Priority chain — cheapest first:

| Layer | Model | Use |
|---|---|---|
| 1 | Ollama / mistral (local VPS) | Agent-to-agent comms — `call_agent()` |
| 2 | OpenRouter :free (Llama, Mistral, Gemma, DeepSeek) | Task execution — `call_free()` |
| 3 | Qwen 2.5 72B (paid OpenRouter) | Routing/summaries fallback |
| 4 | Grok 2 (xAI, 2M token window) | Long-context fallback — add GROK_API_KEY |
| 5 | Gemini Flash (AI Studio, 3-key rotation) | Vision/analysis fallback — add GEMINI_API_KEY_1/2/3 |
| 6 | Claude Sonnet (paid OpenRouter) | Last resort, critical tasks only — `call_critical()` |

Quick reference:
```python
from lib.free_router import call_agent, call_free, call_free_analysis, call_critical

call_agent("message")                        # agent comms — Ollama first
call_free("prompt", task_type="routing")     # fast tasks — free models first
call_free_analysis("question", context="")  # analysis — smarter free models first
call_critical("prompt")                      # complex briefs/plans — Sonnet directly
```

## Reference
Full Nori operating manual: /Users/NPC/Desktop/NEO Gents/CLAUDE.md (v1.1)
Nori Maki character bible: mascots/nori_maki.md
