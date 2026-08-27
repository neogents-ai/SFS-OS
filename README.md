<div align="center">
  <img src="mascots/nori_maki_icon.png" alt="Nori Maki" width="80">
  <h1>SoulFood Sushi OS</h1>
  <p><strong>Life Audit AI for the people Silicon Valley overlooks.</strong></p>
  <p>
    Built by <strong>Darion Jefferson (Coach Berry)</strong> · NEO Gents Consultancy · Oakland, CA<br>
    <a href="mailto:npc@neogents.ai">npc@neogents.ai</a>
  </p>
</div>

---

> *"The Black Panther Party's 10-Point Program — automated for 2026 and BEYOND!"*

---

## Canonical COMP HQ Direction (Planned)

> **Status:** The canonical SoulFood Sushi HQ described here is approved product direction for learners ages **7–17**. This repository update supplies documentation and contracts only. It does **not** implement Godot scenes, backend enforcement, Moodle services, authentication, or production infrastructure.

SoulFood Sushi is planned as a **Windows-first Godot game** organized around the COMP six-gate daily route:

1. Study Hall
2. Holistic Dojo
3. Ownership & Business Lab
4. Streaming/Tech Studio
5. Esports Arena
6. Reflection Garden

The Python SFS backend is the only authority that may open gates or award XP, rank, and eligibility. Moodle owns formal learning activities and evidence records. Godot is the only authoritative HQ client and displays backend-derived state. Notion is the human-approved curriculum and audit workspace.

Streaming/Tech is creator-production first: technology, networking, cloud, cyber-defense, and AI skills are learned inside creator missions rather than added as extra daily gates. Bushido EQ is likewise a curriculum vertical woven through the route, not a seventh gate.

- Canonical behavior: [`docs/HQ_BEHAVIOR_COMP.md`](docs/HQ_BEHAVIOR_COMP.md)
- Versioned schemas and example payloads: [`contracts/hq/`](contracts/hq/)
- Delivery status: [`ROADMAP.md`](ROADMAP.md)

The existing Python Life Audit OS material below is preserved as useful repository history and adjacent operating-system context; it must not be read as evidence that the planned Godot HQ runtime is built.

---

## The Problem

Black families in America are losing on average **$295/month** on average to financial leaks they can't see — overdraft fees, unused subscriptions, underpriced labor, missed tax deductions. The tools that would catch these leaks were built for people with accountants.

We don't have accountants. We have each other.

SoulFood Sushi OS is the accountant, COO, and life coach we never had — running on your own server, on your own terms.

---

## What It Does

Drop your bank statements, calendar. goals, dreams, wants, what-ifs and shit you're just wondering. A seed agent (Nori Maki) dispatches domain specialists and produces two weekly outputs — automatically, every week, on a VPS you own:

| Output | When |
|---|---|
| Weekly Business Dashboard | Monday 8am Pacific |
| Life Audit Brief | Sunday 8pm Pacific |

Three personas — all embodied by **Nori Maki** (Matrix meets Wakanda):

| Persona | Mode |
|---|---|
| **Nori** | Business owner / COO |
| **Family CFO** | Parent / Life Audit |
| **Mentor** | Student / career growth |

---

## Become a Founding Supporter

<div align="center">

### We are not missing this wave.

100 Black families. $295/month recovered each. **$29,500/month back into Oakland.**

That's what your support makes possible.

**[→ Become a Founding Supporter](https://supporter.neogents.io)**

| Track | Minimum | What You Get |
|---|---|---|
| Revenue Share | $100 | 2x return paid from quarterly revenue |
| Equity | $500 | Actual ownership in NEO Gents / SFS-OS |

All supporters receive: Early beta access · Private Discord · 30% affiliate commission · Lifetime 20% discount · Name on the Founding Supporters wall.

</div>

---

## Quick Start

```bash
git clone https://github.com/neogents-ai/SFS-OS.git
cd SFS-OS
pip install -r requirements.txt
cp .env.example .env
# Set OPENROUTER_API_KEY in .env
# Drop a bank export CSV in data/personal/
python seed.py
# Briefs land in briefs/
```

---

## Stack

| Layer | Technology |
|---|---|
| AI | Claude Sonnet 4.6 / Qwen2.5 / Gemini Flash via OpenRouter |
| Runtime | Python 3.11+ |
| Infrastructure | Oracle Cloud Always Free VPS (self-hosted, $0/month) |
| Automation | n8n + cron |
| Gateway | OpenClaw (OpenRouter proxy, localhost only) |

---

## Cloud Infrastructure — Built From Scratch

This OS runs on infrastructure built hands-on. No managed services. No monthly platform fees.

### Oracle Cloud Always Free VPS
- Provisioned Ubuntu 24.04 on Oracle Cloud's Always Free tier — permanently free
- Reserved a static public IP via OCI API so the instance survives stop/start without losing its address
- Configured iptables firewall (SSH / HTTP / HTTPS) — no external firewall service needed
- Set up DuckDNS dynamic DNS refreshing every 5 minutes
- CPU keepalive cron prevents Oracle's idle-instance reclamation policy

### OCI CLI & API Key Authentication
- Installed Oracle CLI on macOS, generated RSA key pair, uploaded public key to OCI IAM
- Managed cloud resources entirely from terminal — instances, boot volumes, VNICs, reserved IPs — no Console required

### Docker + n8n
- Deployed n8n workflow automation + PostgreSQL via Docker Compose
- Container network scoped to localhost only — not exposed publicly
- iptables routes external traffic to containers cleanly

### VPS Recovery — Boot Volume Rescue
- Recovered a locked-out VPS (firewall blocking SSH on all ports) without rebuilding
- Detached the boot volume, mounted it as a data disk on a rescue instance, injected SSH keys directly into the filesystem, remounted as boot volume — zero data loss
- Documented as a repeatable runbook for future use

### Git Deployment Workflow
- Authenticated `git pull` on VPS using GitHub personal access tokens
- Weekly cron: pulls latest → runs seed.py → writes briefs to disk

---

## File Map

```
seed.py                    ← entry point
agents/business/           ← revenue, milestone, team, risk agents
agents/personal/           ← money, time, growth, family agents
lib/                       ← client, scanner, brief writer
prompts/personas/          ← Nori Maki system prompts (3 modes)
programs/                  ← plug-in life programs (no Python required)
config/neo_gents.json      ← persona, model, and program config
infra/setup_vps.sh         ← Oracle VPS bootstrap script
docs/supporter-form.html   ← Founding Supporter sign-up
```

## How to Switch Persona

Edit one line in `config/neo_gents.json`:

```json
"persona": "nori"         // business owner / COO
"persona": "family_cfo"   // parent / household finance
"persona": "life_advisor" // student / mentor mode
```

---

<div align="center">
  <img src="assets/darion.png" alt="Darion Jefferson, Founder" width="72" style="border-radius: 50%;">
  <br><br>
  <strong>NEO Gents Consultancy</strong> · Oakland, CA<br>
  <a href="mailto:npc@neogents.ai">npc@neogents.ai</a> · <a href="https://neogents.io">neogents.io</a>
  <br><br>
  <em>"AI is a solution, not a revolution!"</em>
</div>
