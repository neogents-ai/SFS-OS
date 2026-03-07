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
| **Chet** | Business owner / COO |
| **Family CFO** | Parent / household finance |
| **Mentor** | Student / career growth |

---

## Become a Founding Supporter

<div align="center">

### We are not missing this wave.

100 Black families. $295/month recovered each. **$29,500/month back into Oakland.**

That's what your support makes possible.

**[→ Become a Founding Supporter](https://neogents-ai.github.io/SFS-OS/docs/supporter-form.html)**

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
"persona": "chet"         // business owner / COO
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
  <em>"We don't rent tools. We build them."</em>
</div>
