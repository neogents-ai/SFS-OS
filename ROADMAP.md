# SFS-OS Roadmap
# SoulFood Sushi OS — NEO Gents Consultancy
# Black Jarvis. Sovereignty OS. Built for Foundational Black Americans.
#
# HOW TO UPDATE THIS FILE:
# Add ideas under the right section. Mark status: [ ] planned | [~] in progress | [x] built
# Run `git add ROADMAP.md && git commit -m "roadmap: add [your idea]"` to save your changes.

---

## The Mission

This OS exists to move Black families, entrepreneurs, and students out of survival mode
and into sovereignty — in business, money, body, mind, and spirit.

Not success for its own sake. **Sovereignty.**

Grounded in the Black Panther Party 10-Point Program (1966) as the moral operating system:
1. Freedom
2. Full employment
3. End to robbery by capitalists
4. Decent housing
5. Education that exposes the true nature of this society
6. Exemption from military service
7. End to police brutality and murder of Black people
8. Freedom for all Black people held in prisons
9. Jury of peer group at trial
10. Land, bread, housing, education, clothing, justice, and peace

---

## COMP HQ — Approved Direction

> Canonical product target: a **Windows-first Godot HQ for ages 7–17**. The checklist distinguishes written contracts from running software. A checked documentation item does not mean runtime behavior exists.

### Product Baseline

- [x] Canonical behavior and authority rules documented in `docs/HQ_BEHAVIOR_COMP.md`
- [x] Draft 2020-12 JSON Schemas and synthetic examples added under `contracts/hq/`
- [ ] Godot HQ Atrium and six-gate navigation implemented and Windows-verified
- [ ] Authentication, parent/coach consent, learner privacy controls, and production infrastructure implemented

### Authoritative Daily Route

All transitions are planned to be server-authorized in this exact order:

1. [ ] Study Hall
2. [ ] Holistic Dojo
3. [ ] Ownership & Business Lab
4. [ ] Streaming/Tech Studio
5. [ ] Esports Arena
6. [ ] Reflection Garden

Optional mastery remains a separate flag and never becomes a gate status or an extra gate. Bushido EQ is a cross-cutting curriculum vertical, not a seventh daily gate.

### Authority and Integration Boundaries

- [ ] Python SFS backend enforces gate transitions and is the sole authority for XP, rank, and eligibility
- [ ] Moodle integration records formal activities and evidence
- [ ] Godot becomes the only authoritative HQ client and renders backend-derived state
- [ ] Notion workflow supports human-approved curriculum changes and audits
- [ ] NORI, MAKI, and MAC coaching is constrained from gate authorization and high-stakes decisions
- [ ] Minor-safe IRL streaming controls, approvals, moderation, location protection, and emergency stop are implemented and verified

### Streaming/Tech Studio

- [ ] Creator missions cover Streaming Fundamentals, Content Creation, Live Production, safe IRL Streaming, Creator Operations, Technology Foundations, Networks and Cloud, Cyber Defense, and AI Production
- [ ] IT, network, cyber, and AI learning stays inside creator-production missions rather than becoming additional gates

### Explicit Non-Claims for This Documentation Pass

- [x] Planned contracts are labeled separately from implemented runtime behavior
- [ ] Godot scenes or Windows game build delivered
- [ ] Moodle service or evidence synchronization delivered
- [ ] Production authentication, child accounts, or live infrastructure delivered
- [ ] Other district branches updated (intentionally deferred; this pass changes only `game/hq-command-center`)

The older `Web dashboard UI` roadmap item remains legacy/adjacent OS context. It is not the canonical SoulFood Sushi HQ client.

---

## Architecture: Two Types of Intelligence

### Type 1 — Agents (run weekly, produce brief sections)
Domain experts Nori dispatches. Return structured findings.
Business: revenue, milestone, team, risk
Personal: money, time, growth, family

### Type 2 — Core Intelligence (always-on, Nori draws from naturally)
Things Nori *knows* about you. Woven into any output when relevant.
Not a report section — just how Nori talks.

```
knowledge/
  figures/         ← historical figures (quotes, teachings, context)
  history/         ← domain "little did you know" facts
  law/             ← verified legal intel (rights, cases, statutes)
  astrology/       ← natal chart + weekly transits (kerykeion, no API needed)
  astrocartography/← planetary lines through your current city
  wellness/        ← blood type nutrition + fitness protocols
```

---

## Core Intelligence — Status & Content

### Historical Figures
> Add new figures: `python tools/add_to_history.py figure --new --name "Name"`

- [ ] A. Philip Randolph — labor, organizing, economics, business
- [ ] Malcolm X — self-determination, education, ownership, media
- [ ] Dr. Claud Anderson — economics, reparations, PowerNomics, business formation
- [ ] Add more below ↓


### History Domains (Little Did You Knows)
> Add facts: `python tools/add_to_history.py fact --domain <domain> --text "..." --source "..."`

- [ ] taxes — IRS disparate audit rates, tax code, property undervaluation
- [ ] ownership — Tulsa/Greenwood, Rosewood, heirs' property, land confiscation
- [ ] traffic_stops — 4th Amendment rights, Stanford Open Policing data, know your rights
- [ ] school_to_prison — zero-tolerance origins, discipline disparities, conviction impact
- [ ] homeschooling — historical Black homeschooling, legal rights by state, co-op models
- [ ] Add more below ↓


### Legal Intelligence
> Crawl: `python tools/crawl_law.py run`
> Verify queued entries: `python tools/add_to_history.py verify-law --id <id>`
> APIs: Harvard Caselaw (case.law) | CourtListener | Congress.gov | GovInfo

- [ ] Civil Rights Act 1964 (Title VII) — employment discrimination
- [ ] Fair Housing Act 1968 — housing discrimination, HUD complaint process
- [ ] Griggs v. Duke Power (1971) — disparate impact doctrine
- [ ] Add more below ↓


### Astrology (Core Intelligence — Nori references naturally)
> Config: set birth_date, birth_time, birth_city in neo_gents.json
> Library: kerykeion (free, local, no API key)

- [ ] Natal chart computed from config, stored in knowledge/astrology/natal_chart.md
- [ ] Weekly transits computed at run time, passed to Nori as context
- [ ] Nori references transits when relevant (Mercury retrograde → hold contracts, etc.)
- [ ] Applied per household member (parent, child) when relevant


### Astrocartography (Core Intelligence — Nori references naturally)
> Config: set current_city in neo_gents.json
> Library: kerykeion computes planetary lines from birth data + lat/long

- [ ] Planetary lines through current city stored in knowledge/astrocartography/lines.md
- [ ] Nori references when relevant to location-based decisions
- [ ] Example: "Your Jupiter line runs through Oakland — lean into community work there"


### Wellness (Core Intelligence — Nori references naturally)
> Config: set blood_type in neo_gents.json health block
> Source: D'Adamo blood type framework — no API, knowledge base only

- [ ] Blood type dietary protocols in knowledge/wellness/blood_type_<type>.md
- [ ] Blood type fitness protocols (intensity, type, timing)
- [ ] Applied per person in household (parent + children by their blood types)
- [ ] Nori weaves in when energy, stress, or time topics surface in briefs
- [ ] Example: "Blood type O does better with high-intensity shorter sessions..."

---

## Programs (User-Activated Modules)
> Add a program: copy programs/PROGRAM_TEMPLATE/ to programs/<name>/
> Register: add to "programs" array in config/neo_gents.json with "active": true
> Programs run alongside agents. No Python required — just config.json + prompt files.

### Youth Track
> Holistic development + financial literacy for young people
> Three lenses — one program, different voice per persona

- [ ] `programs/youth_track/` — core program
  - [ ] `personas/life_advisor.txt` — speaks TO the young person directly
  - [ ] `personas/family_cfo.txt` — speaks to the PARENT about their child
  - [ ] `personas/nori.txt` — speaks to the BUSINESS OWNER about serving youth + personal wellbeing
- [ ] Topics: credit building, compound interest, goal-setting, emotional regulation
- [ ] Topics: school-to-work pipeline, financial literacy milestones
- [ ] Cross-referenced with school_to_prison + homeschooling history domains


### Add Your Own Programs Below ↓
> Ideas: credit repair, home ownership, business formation, estate planning, legal aid


---

## Nori's Tools (CLI)
> These run from terminal, not automatically

- [ ] `python tools/add_to_history.py` — add quotes, facts, figures, verify law entries
- [ ] `python tools/crawl_law.py` — fetch from legal APIs → queue for review
- [ ] `python seed.py` — run the weekly brief manually
- [ ] `python seed.py --mode business` — business brief only
- [ ] `python seed.py --mode personal` — personal brief only


---

## Nori's Personas
> Switch: edit "persona" in config/neo_gents.json

| Persona | Mode | Who it serves |
|---------|------|---------------|
| `nori` | Business | Founder/operator — COO energy |
| `family_cfo` | Personal | Parent — household strategist |
| `life_advisor` | Personal | Student / young person — first moves |

> Each user can customize their COO name. Set "hq_name" in config for their Desktop folder name.
> Future: pixel agent customization — Nori's look, team agent appearances, all configurable


---

## Config Keys (neo_gents.json)
> Edit these to personalize the OS. No Python required.

```json
"client"         — name, nickname, business, city, mission
"milestone"      — current level, progress %, next unlock
"team"           — agent roster (name, role, team, status)
"family"         — household members + generations
"business"       — active offers, target clients, community size
"health"         — blood_type, children blood types
"astrology"      — birth_date, birth_time, birth_city, current_city
"persona"        — nori | family_cfo | life_advisor
"hq_name"        — Desktop folder name (your HQ)
"wisdom"         — enabled flags for figures/history/law/astrology/wellness
"programs"       — array of active plug-in programs
"model"          — LLM routing (change Claude/Qwen/Gemini versions here)
"discord"        — post briefs to Discord channel
"email"          — email delivery (future)
```

---

## Delivery (How Briefs Reach You)
- [x] Local markdown files in briefs/ (current)
- [ ] Discord DM / channel post (stub built, enable in config)
- [ ] Email delivery (config ready, not built)
- [ ] Web dashboard (browser UI, planned)
- [ ] Mobile push (future)


---

## Infrastructure
- [x] Runs locally (python seed.py)
- [ ] Oracle Cloud VPS — cron fires seed.py weekly (setup in infra/setup_vps.sh)
- [ ] VPS SSH access restored (see memory/vps_setup.md for current status)
- [ ] OpenClaw gateway on VPS (proxies to OpenRouter)


---

## Build Order (v1 → v2)

### v1 (now — wisdom layer)
1. knowledge/ directory + seed content (3 figures, 5 history domains, 2 law entries)
2. lib/wisdom.py — search + injection utility
3. wisdom_agent.py — always-run, contextual, runs last
4. add_to_history.py — CLI for self-service updates
5. crawl_law.py — legal API fetcher
6. Panthers 10-point embedded in all persona prompts
7. Wisdom of the Week section in briefs

### v2 (next)
8. Astrology + astrocartography (kerykeion, natal chart computed from config)
9. Wellness layer (blood type protocols in knowledge/wellness/)
10. Youth track program (3-persona lens)
11. Web dashboard UI

### v3 (future)
12. VPS cron automation (set and forget)
13. Discord + email delivery live
14. Mobile push notifications
15. Multi-user (each person has their own config + HQ folder)
16. Pixel agent UI customization


---
*Last updated: 2026-03-05 | Update this file freely — it's your OS blueprint.*
