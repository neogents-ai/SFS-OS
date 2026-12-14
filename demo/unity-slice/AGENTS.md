# AGENTS.md — NEO Game Dev Studio (harness file)

This folder is the first project of the **NEO Game Dev Studio**, the game-development sector of NEO Gents. Any agent working here — Codex on the owner's PC included — operates inside this harness: the lanes below own the jobs, the skills register holds the house methods, and the gates are not optional.

Project: SoulFood Sushi vertical slice in Unity, for the Unity Fellowship (closes Fri Dec 18, 2026, 5:00 PM ET / 2:00 PM PT).

## Read order

1. **CODEX-KICKOFF-PROMPT.md** — Session 1 only: verify the toolchain (Editor version, Windows Build Support module, license state, Unity CLI presence) and report back in the fixed format it specifies. Stop there. Install nothing, build nothing, until the owner says proceed.
2. **CODEX-BRIEF.md** — the full build brief for every session after verification: the minimum loop spec, the Unity CLI control plane, package list, project structure, the headless build script and its verification loop, movement/combat/effects numbers (sourced — do not invent replacements), and the acceptance checklist.
3. **START-HERE.md** — written for the owner, not you; read it only for context.

## The studio — lanes and who does each job

- **NORI — Chief of Staff, coordination.** Routes work between lanes, tracks the Fellowship clock, brings the owner decisions. Status reports go to the owner (Darion); NORI keeps the record.
- **Engineering lane (SOLITH's lane) — the build.** The Unity project, C# scripts, scene assembly, builds, and the verification loop. **Codex executes this lane on the owner's PC** as the build driver, following CODEX-BRIEF.md. Codex does not redesign the loop, pick different packages, or expand scope — scope changes route to the owner through NORI.
- **Asset lane (Production) — models and look.** Character models come from the Tripo pipeline (generate → retopo → GLB). Scale law: the Avatar is the 1.0 height reference, Maki stands 0.30–0.35× Avatar height, doors ~1.3× Avatar height. Authored PBR materials are never tinted or color-graded; NORI's look is locked (no color filter on her renders, ever).
- **Video lane (Production) — the gameplay video.** The Fellowship video is recorded from the verified build, one clean run, per the brief. Any public-facing cut or graphic runs the public-piece gate (§ Skills) and the owner sees it before REMI does.
- **CISO — security gate.** Any tool, repo, package, or plugin beyond what CODEX-BRIEF.md already lists needs a CISO check and the owner's explicit yes before it is installed. No exceptions for "small" tools.
- **REMI — visual check.** Final visual pass on anything public-facing: frames are eyeballed for collisions and defects, not just confirmed to exist.

## Skills register — house methods Codex applies

- **Unity control plane (researched Dec 14, 2026).** Unity deprecated the MCP server inside `com.unity.ai.assistant`. The route is the Unity CLI: `unity setup codex`, `unity pipeline install`, prefer `unity command` / `unity eval` over MCP transport. CoplayDev unity-mcp (MIT) is the approved-alternative candidate only — CISO gate above applies, it is not installed by default.
- **Effekseer (effects).** Editor and EffekseerForUnity plugin, both v1.80.8, MIT. Author in the Effekseer editor → export `.efkefc` → import generates an `EffekseerEffectAsset` → play via `EffekseerEmitter` / `EffekseerSystem.PlayEffect()`. URP: add `EffekseerRenderPassFeature` to the ForwardRenderer asset. Build order when time is tight: hit sparks, slash trail, pickup sparkle, level-up ring. Readability law (Riot LoL VFX Style Guide; Blizzard/Riot GDC 2017): clarity before clutter, visual extent equals hitbox, anticipation → main → dissipation, minimize linger.
- **Game feel canon (numbers live in CODEX-BRIEF.md §6 and §8 — use those, never invented ones).** Movement: Celeste's published constants (coyote 0.1 s, jump buffer ~0.08–0.1 s, apex half-gravity) via Swink's *Game Feel* framework. Combat: Street Fighter hitstop frames + Sakurai's scaling rule, Eiserloh's trauma-based screenshake (GDC 2016), Jonasson & Purho's layering method.
- **Character controller.** Unity Starter Assets — Third Person Controller (free, Asset Store). It is NOT a manifest package: the owner imports it by hand (human step). Fallback: OpenKCC (MIT).
- **Blender.** No agent installs or runs Blender work without the owner's explicit yes for that instance. The human artist's Blender pipeline is separate and untouched by this harness.
- **Public-piece gate.** Nothing public leaves the studio on accuracy alone: no internal metrics, no internal language, no client data, no wrong-brand material in any post, graphic, caption, or video. Revisions re-run the whole gate. The owner sees the piece before REMI.
- **Data rules (from the SFS HQ contract, still in force).** No student data in the game or any connected service. Opaque IDs only, no free-form child data, schemas reject unknown fields, default-deny, audit logging. Kids' data never goes to cloud models.

## Standing gates

- The owner approves: any install not already on the machine, the first Editor connection, the license sign-in, and the Starter Assets import.
- Nothing here authorizes submitting the Fellowship application, pushing to GitHub, or posting anything. Those are the owner's calls, each time.
- A repair or build is not "done" until the owner confirms it on his own machine. A clean build log is evidence, not the verdict.

## Models

The character models (avatar-v2-retopo-10k.glb, NORI-retopo-10k.glb, maki-retopo-12k.glb) are NOT in this repo — they are binary files the owner holds in a separate packet. They are art-pass only: build the loop grey-boxed first, exactly as the brief orders. When the art pass starts, ask the owner to copy the GLBs into `Assets/_Project/Models/`.
