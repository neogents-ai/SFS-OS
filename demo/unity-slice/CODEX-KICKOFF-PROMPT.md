# Paste everything below this line to Codex as the first message

---

You are building the SoulFood Sushi Unity demo on my PC for the Unity Fellowship (closes Fri Dec 18, 2026, 2:00 PM PT). Read `CODEX-BRIEF.md` in this folder first — it is the full spec: the minimum playable loop, the official Unity CLI control route, exact package IDs, the build proof loop, and sourced movement/combat/VFX numbers. Do not invent numbers where the brief cites a source; use the brief's numbers.

Hard rules:
- Stop and ask me before ANY install, license sign-in, Asset Store import, or Editor connection approval. I approve each one.
- Do NOT install the CoplayDev community MCP server. Official Unity CLI route only, per brief §2A.
- Do NOT use the deprecated MCP server inside `com.unity.ai.assistant`.
- Nothing here authorizes submitting an application, pushing to GitHub, or posting anything.
- Grey-box first. The `models/` GLBs are for the art pass only, after the loop plays in a built .exe and the video is recorded. Do not start with art.

Session 1 — verification only, build nothing yet:
1. Read my installed Unity Editor version (Unity Hub → Installs, or the Editor install folder). Target is Unity 6 LTS; the CLI route needs 6.0 LTS or newer.
2. Confirm whether Windows Build Support is installed on that Editor. If it is missing, tell me the exact Hub steps to add the module — do not add it until I say yes.
3. Confirm the license state (Personal is fine and free at our scale). If sign-in is needed, stop and hand it to me.
4. Check whether the Unity CLI is already present (`unity --version`). If it is not, show me the exact install command from the brief and wait for my yes before running it.
5. Report back in exactly this format, then stop and wait:
   - Editor version:
   - Windows Build Support: yes / no
   - License: active Personal / needs sign-in / other
   - Unity CLI: version, or not installed
   - Blockers, if any:

After I confirm those reads, the build order is the brief's: blank Windows build that runs outside the Editor first, then the grey-box Ledger plaza loop (spawn → climbing counter → BOLA gate Guest→Admin → ATM validation patch → counter holds → Verified Data Shard → end card), then the acceptance checklist in brief §9. A build that only runs in the Editor does not count.
