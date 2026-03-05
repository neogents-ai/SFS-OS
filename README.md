<div align="center">
  <img src="assets/darion.png" alt="Darion Jefferson, Founder" width="100" style="border-radius: 50%;">
  <h1>🍣 SoulFood Sushi OS</h1>
  <p><strong>Life Audit AI for the people Silicon Valley overlooks.</strong></p>
  <p>Built by <a href="mailto:npc@neogents.ai">Darion Jefferson (Coach Berry)</a> · NEO Gents Consultancy · Oakland, CA</p>
</div>

---

> *"The Black Panther Party's 10-Point Program, Automated for 2026."*

SoulFood Sushi OS is an AI-powered life audit system for Foundational Black Americans.
Drop your bank statements, resume, and goals doc. It tells you exactly where you're leaking money — and how to fix it.

**Average recovery: $295/month per family.**

---

## What It Does

A seed agent (Nori Maki) scans your data folder, dispatches domain specialists, and produces two weekly outputs:

| Output | Schedule |
|---|---|
| Weekly Business Dashboard | Monday 8am Pacific |
| Life Audit Brief | Sunday 8pm Pacific |

Three personas — all Nori Maki:
- **Chet** — Business owner / COO mode
- **Family CFO** — Parent mode
- **Life Advisor** — Student mode

---

## Support the Build

<div align="center">

### We are not missing this wave.

100 Black families. $295/month recovered each. $29,500/month back into Oakland.
That's what this grant funds. That's what your support makes possible.

**[Become a Founding Supporter →](docs/supporter-form.html)**

| Track | Minimum | What You Get |
|---|---|---|
| 💰 Revenue Share | $100 | 2x return paid from quarterly revenue |
| 📈 Equity | $500 | Actual ownership in NEO Gents / SFS |

**All supporters get:** Early beta access · Private Discord · 30% affiliate commission · Lifetime 20% discount · Name on the Founding Supporters wall.

</div>

---

## Quick Start

```bash
pip install -r requirements.txt
cp .env.example .env
# Set OPENROUTER_API_KEY in .env
# Drop a bank export CSV in data/personal/
python seed.py
# Output lands in briefs/
```

## Stack

- Python 3.11+
- Oracle Cloud VPS (self-hosted, no monthly SaaS fees)
- OpenRouter → Claude Sonnet 4.6 / Qwen2.5 / Gemini Flash
- n8n for workflow automation
- Cron fires `seed.py` weekly

## File Map

```
seed.py                    ← entry point
agents/business/           ← revenue, milestone, team, risk agents
agents/personal/           ← money, time, growth, family agents
lib/                       ← client, scanner, brief writer
prompts/personas/          ← Nori Maki system prompts (3 modes)
programs/                  ← plug-in life programs (no Python required)
config/neo_gents.json      ← persona, model, and program config
docs/supporter-form.html   ← Founding Supporter sign-up
assets/                    ← images and static files
```

## How to Switch Persona

Edit one line in `config/neo_gents.json`:

```json
"persona": "chet"         // business owner
"persona": "family_cfo"   // parent
"persona": "life_advisor" // student
```

---

<div align="center">
  <strong>NEO Gents Consultancy</strong> · Oakland, CA · <a href="mailto:npc@neogents.ai">npc@neogents.ai</a>
  <br><br>
  <em>"We don't rent tools. We build them."</em>
</div>
