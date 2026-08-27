# SoulFood Sushi HQ Behavior and COMP Contract

Status: **canonical approved behavior; documentation/contracts implemented, runtime planned**

Audience: learners ages **7–17**, parents/guardians, coaches, curriculum reviewers, and implementers

Primary client target: **Godot on Windows first**

This document is the source of truth for the planned SoulFood Sushi COMP HQ. It defines behavior and system boundaries; it is not evidence that the corresponding runtime, integrations, authentication, or infrastructure exist. Older Python Life Audit, campaign, cohort, dashboard, Unity, or WebGL material remains useful history but is not authoritative for HQ behavior. In particular, historical campaign age ranges do not replace the canonical 7–17 product range here.

## 1. Canonical HQ and Daily Route

Godot is the only authoritative HQ client. The player enters the HQ Atrium and follows one server-derived route each day:

1. **Study Hall**
2. **Holistic Dojo**
3. **Ownership & Business Lab**
4. **Streaming/Tech Studio**
5. **Esports Arena**
6. **Reflection Garden**

The order is authoritative. A client animation, local save, agent message, Moodle completion, or Notion edit cannot open a gate. The Python SFS backend evaluates verified state and alone authorizes transitions, XP, rank, and eligibility.

## 2. Gate State and Player Language

The contract status values are:

| `GateStatus` | Meaning | Player-facing label |
|---|---|---|
| `locked` | A prerequisite or authorization is missing. | Locked |
| `available` | The backend has authorized entry. | Available |
| `in_progress` | Authorized work has started. | In Progress |
| `pending_verification` | Work was submitted and awaits authoritative verification. | **Provisional** |
| `complete` | Required evidence was verified and the backend cleared the gate. | **Cleared** |
| `support_needed` | Progress is paused for age-appropriate human support. | Support Needed |

`optional_mastery` is a separate Boolean on `GateProgress`. It is not a `GateStatus`, does not add a daily gate, and cannot bypass the required route. Clients must display backend-provided state rather than infer completion from local activity.

## 3. Authority Boundaries

| System | Authoritative responsibility | Must not do |
|---|---|---|
| **Python SFS backend** | Gate transitions; XP; rank; eligibility; validated HQ snapshots | Delegate authorization to the client or an AI agent |
| **Moodle** | Formal activity definitions, submissions, evidence, and verification records | Directly open a Godot gate or award HQ progression |
| **Godot HQ** | The only authoritative HQ client; gathers player input and displays backend-derived state | Self-award progress, trust local saves as authority, or publish curriculum |
| **Notion** | Human-reviewed curriculum planning, change proposals, approvals, and audit workspace | Act as a live progression database or auto-publish AI drafts |

The backend may consume a `VerifiedLearningEvent` only after Moodle evidence has been verified. It may accept practice, project, encounter, and reflection inputs, but it remains responsible for all resulting progression decisions.

## 4. Gate Behaviors

### 4.1 Study Hall

Delivers formal learning missions and receives Moodle-backed evidence. Bushido EQ & Community learning appears here and across later missions, team behavior, Tactical Encounters, and coach review.

### 4.2 Holistic Dojo

Supports age-appropriate physical, emotional, recovery, and wellbeing practices. Any safety, health, or wellbeing concern routes to a parent/guardian or qualified coach; an AI agent cannot decide it.

### 4.3 Ownership & Business Lab

Builds ownership, financial literacy, collaboration, and ethical business practice through simulations and reviewed projects. An agent may explain a concept but cannot make a financial decision for a learner or family.

### 4.4 Streaming/Tech Studio

Streaming/Tech is **creator-production first**. Its nine curriculum wings are:

1. Streaming Fundamentals
2. Content Creation
3. Live Production
4. safe IRL Streaming
5. Creator Operations
6. Technology Foundations
7. Networks and Cloud
8. Cyber Defense
9. AI Production

Technology Foundations, Networks and Cloud, Cyber Defense, and AI Production are learned through creator missions such as planning a safe broadcast, diagnosing an authorized studio setup, protecting a creator workflow, or producing reviewed media. They are not extra daily gates. Cyber Defense activities use safe, defensive, authorized scenarios and do not supply real-world attack instructions.

### 4.5 Esports Arena

Uses Tactical Encounters to practice teamwork, communication, strategy, safe competition, and Bushido EQ behaviors. Match telemetry or an AI summary may inform a coach, but neither can impose discipline or authorize progression.

### 4.6 Reflection Garden

Closes the daily route with reflection, synthesis, support requests, and next-step planning. It is a distinct gate from Holistic Dojo even though both share one environmental district concept.

## 5. Bushido EQ Vertical

Bushido EQ is a curriculum vertical woven through Study Hall, creator and business missions, Tactical Encounters, team behavior, reflection, and coach review. It is not an additional daily gate and must not be represented as one in routes, schemas, or UI.

## 6. Conceptual Branch-to-District Map

These mappings describe intended content ownership. At the start of this documentation pass, all listed remote branches pointed to the same placeholder commit. Only `game/hq-command-center` is updated in this pass; the other district branches remain unchanged.

| Branch | Planned district/gate ownership |
|---|---|
| `game/hq-command-center` | HQ Atrium |
| `game/district-archive` | Study Hall plus Bushido EQ & Community curriculum |
| `game/district-garden` | Holistic Dojo and Reflection Garden as distinct gates in one environmental district |
| `game/district-ledger` | Ownership & Business Lab |
| `game/district-stack` | Streaming/Tech Studio |
| `game/district-coliseum` | Esports Arena |

This is a conceptual mapping, not proof that scenes, services, or gameplay exist on those branches.

## 7. NORI, MAKI, and MAC Boundaries

| Agent | Allowed role |
|---|---|
| **NORI** | HQ navigator and learning strategist: explain backend-derived state, summarize approved records, coach next steps, and draft curriculum proposals. |
| **MAKI** | Learner-facing mission companion: give age-appropriate hints, practice prompts, encouragement, and debriefs using approved data. |
| **MAC** | Parent/coach and operations assistant: summarize approved progress, safety settings, and audit information, and draft review materials. |

All three may explain, coach, summarize approved data, and draft proposals. They cannot open or clear gates, award XP or rank, set eligibility, publish curriculum, or make high-stakes safety, discipline, wellbeing, academic-placement, or financial decisions. Those decisions stay with the backend's approved rules and authorized humans, as appropriate. Agent recommendations must be attributable and reviewable.

## 8. Minor-Safe IRL Streaming

Any IRL streaming mission involving a minor requires all of the following before capture or broadcast:

- parent/guardian or coach-approved privacy settings;
- explicit consent controls and active moderation controls;
- location and geolocation protection, including removal of revealing metadata;
- no live disclosure of a home, school, routines, private documents, or unapproved people;
- a clearly available emergency-stop action that immediately ends capture/broadcast, disables outgoing media, preserves only the minimum safety audit record, and alerts the approved adult workflow.

Approval is scoped to a specific project/session and may be revoked. A default-deny state applies when required approval or safety controls are missing. NORI, MAKI, and MAC can explain the controls but cannot grant consent or override an emergency stop.

## 9. Contract Inventory

The Draft 2020-12 schemas under `contracts/hq/` define planned integration payloads:

- `GateId` and `GateStatus`
- `GateProgress` and `GateDefinition`
- `HQStateSnapshot`
- `VerifiedLearningEvent`
- `PracticeLog`
- `CreatorProject`
- `TacticalEncounterResult`
- `ParentLifeAuditSummary`
- `CurriculumChangeProposal`

Identifiers in examples are opaque and synthetic. Contracts minimize free-form child data, reject unknown fields, and use stable versioned `$id` values. They are interface plans, not deployed endpoints.

## 10. Curriculum Change Control

A `CurriculumChangeProposal` records a detected gap, supporting sources, affected age and competency band, recommendation, risk, approval state, reviewer, and audit timestamps. AI may detect a possible gap and draft a proposal. It cannot approve or publish one.

Publication requires a named human reviewer, explicit manual approval, and auditable approval/publication timestamps. Rejected or still-reviewing proposals remain unpublished. Notion is the human workspace for this review; the backend and Godot consume only approved, published curriculum through a future controlled release process.

## 11. Planned Versus Implemented

| Capability | Status after this pass |
|---|---|
| Canonical COMP behavior specification | **Implemented as documentation** |
| Versioned JSON Schemas and synthetic examples | **Implemented as planned contracts** |
| Legacy Python Life Audit/brief runtime | Existing adjacent repository capability; not HQ authorization |
| Godot HQ Atrium, six gates, and Windows build | **Planned; not implemented here** |
| Python backend gate/XP/rank/eligibility enforcement | **Planned; not implemented here** |
| Moodle activities/evidence synchronization | **Planned; not implemented here** |
| Notion approval/release integration | **Planned; not implemented here** |
| Authentication, child accounts, consent, moderation, and production infrastructure | **Planned; not implemented here** |

This pass intentionally does not implement Godot scenes, Moodle services, authentication, production infrastructure, or changes to district branches.
