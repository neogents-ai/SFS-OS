# Codex Build Brief — SoulFood Sushi Unity Demo (Minimum Slice)

For: Codex (or any shell-capable coding agent) running on Darion's PC.
Goal: produce a playable Windows build of the SoulFood Sushi vertical slice and a gameplay video of it, for the Unity Fellowship application (closes Fri Dec 18, 2026, 5:00 PM ET / 2:00 PM PT).
Research basis: primary-source research run Dec 14, 2026; key sources are listed in §10. (The full research report stays with NORI; this brief is self-contained.) Numbers in §6–§8 are copied from the published sources cited there — do not invent replacements.

## 0. Gates (read first)

- Darion approves the first Editor connection and any install not already on the machine. Stop and ask when a step needs his click (license sign-in, Asset Store import, connection approval).
- The community MCP server in §2B (CoplayDev) is an optional alternative control plane. It does not get installed until Darion says yes — house rule, CISO check first. The official CLI route in §2A needs no such gate.
- Nothing in this brief authorizes submitting the Fellowship application, pushing to GitHub, or posting anything.

## 1. The build target (the minimum loop, one scene)

One scene, Ledger plaza only. A complete 2–3 minute playable loop:

1. Player spawns in the plaza. WASD + mouse look. One objective line on screen: "Stop the coin duplication."
2. The ATM prop spills duplicated coins; an economy counter on screen climbs continuously. The counter is the clock and the stakes.
3. BOLA beat: player walks to a locked gate. A request window opens: `GATE_V3.0 [STATUS: LOCKED]`, field `user_id: Guest`. Player edits the field to `Admin` and submits. Gate opens.
4. Patch beat: player reaches the ATM endpoint panel. One toggle: "trust the request" → "check the request." Coin spawns stop, the counter holds.
5. A Verified Data Shard drops at the ATM. Player picks it up. End card: "SoulFood Sushi — vertical slice. The person behind the player."

Out of scope this week (roadmap language only, do not build): Command Center, Teleporter, NORI briefing, Holo-Rig lens, replay guard, DDoS camera, Rogue Roll fight, Maki, voice, other districts.

## 2. Control plane — how the agent drives Unity

### 2A. Official route (primary): Unity CLI

Unity **deprecated** the MCP server inside `com.unity.ai.assistant` (Assistant 2.20 manual: "Unity MCP server is deprecated. Use the Unity CLI instead."). Do not build new work on it. The replacement is the Unity CLI (1.0, Nov 2026) + the Pipeline package (`com.unity.pipeline`), free, no Unity AI subscription, localhost only. Requires Unity 6.0 LTS+ to drive a running Editor.

```powershell
# Windows install
irm https://unity.com/install.ps1 | iex
unity --version            # confirm locally; 1.0.1 was current at research time
```

Then, per Unity's migration page (docs.unity.com/en-us/unity-cli/replace-mcp-server-unity-cli):

```bash
unity setup codex          # official Unity plugin + skills for Codex
unity pipeline install     # inside the project: installs com.unity.pipeline
unity mcp configure codex  # only if the harness needs MCP transport; `unity mcp configure --list` shows clients
unity skill install codex  # give the agent Unity's skills
```

For a shell-capable agent, Unity recommends `unity command` / `unity eval` over MCP ("faster, fewer tokens"). Prefer shell commands; use MCP transport only where a command does not exist.

Note: headless/agent build runs fall under Unity's Build Server licensing (one license per headless instance) — flag to Darion if a headless CI-style run is planned; an interactive Editor on his own PC under his Personal license is the normal case here.

### 2B. Alternative: CoplayDev "MCP for Unity" (community, MIT)

v10.3.0 (Oct 2026), ~50 tools (scenes, GameObjects, scripts, assets, tests, builds), Unity 2021.3 LTS–6.x, explicitly supports Codex. Most-starred Unity MCP project (~16k stars) and the most proven for granular scene building; unaffected by Unity's deprecation. Install (only after Darion's yes, §0):

```
Package Manager > Add package from git URL:
https://github.com/CoplayDev/unity-mcp.git?path=/MCPForUnity#main
# or: openupm add com.coplaydev.unity-mcp
```

Requires Python 3.10+ via `uv` for its server. Then `Window > MCP for Unity > Configure All Detected Clients`.

## 3. Verify the install before building (Monday step 1)

Unity is already installed on this PC (Darion, Dec 14). Record before proceeding:

1. Editor version from Unity Hub → Installs. Target: Unity 6 LTS. (Effekseer needs 2019.4+; the CLI route needs 6.0 LTS+.)
2. Windows Build Support module present on that Editor. If missing: Hub → Installs → gear → Add modules (module add, not a reinstall).
3. License active (Personal is fine).

Then prove the toolchain: create/open an empty project and produce a blank Windows build that runs outside the Editor (§5). Nothing else matters until that passes.

## 4. Project setup

Create with the CLI (`unity projects create` — confirm exact flags with `--help`) or Hub. URP template (VFX Graph and Effekseer both assume an SRP; the demo's look is stylized, URP is the right weight).

Packages — add these IDs to `Packages/manifest.json` dependencies and let the Editor resolve versions; commit the resolved `manifest.json` + `packages-lock.json`. Do not hand-invent version numbers (Unity 6.3-era registry showed Input System 1.19 / Cinemachine 3.1 / ProBuilder 6.0 as indicative only):

```json
{
  "dependencies": {
    "com.unity.inputsystem": "<resolved>",
    "com.unity.cinemachine": "<resolved>",
    "com.unity.probuilder": "<resolved>",
    "com.unity.visualeffectgraph": "<resolved>",
    "com.unity.pipeline": "<resolved>"
  }
}
```

Do NOT add `com.unity.ai.assistant` for MCP (deprecated, §2A).

**Human step (agent cannot do this):** the player controller is Unity's Starter Assets — Third Person Controller (free, Unity-made, built on CharacterController + Input System + Cinemachine). It is an Asset Store package, NOT a UPM package — there is no manifest entry. Darion adds it to My Assets and imports via Package Manager > My Assets; its importer auto-installs Input System + Cinemachine and may prompt an Editor restart. Verify the exact current listing in the Store before importing (a refreshed combined First+Third Person listing was reported Sep 2026; the older URP listing is deprecated). If Starter Assets fights the build, the fallback controller is OpenKCC (MIT, `com.nickmaltbie.openkcc`) — vendorable, modifiable.

Structure:

```
Assets/
  _Project/
    Scenes/     LedgerPlaza.unity (Build Settings index 0)
    Scripts/    Player/  Loop/ (Gate, ATM, Counter, Shard)  GameFeel/  Editor/ (BuildScripts.cs)
    Prefabs/    Player.prefab, ATM.prefab, Gate.prefab
    Input/      ProjectWide.inputactions
    VFX/        Effekseer effects + particle assets
    Models/     avatar-v2-retopo-10k.glb, NORI-retopo-10k.glb, maki-retopo-12k.glb (art pass only, §7)
    Audio/
  StarterAssets/  (imported third-party — never edit in place; copy scripts out to extend)
Packages/manifest.json + packages-lock.json (pinned, committed)
Builds/           (build output, gitignored)
```

ProjectSettings: Active Input Handling = Input System Package; Run In Background on.

## 5. Headless build + verification (the agent's proof loop)

Editor script `Assets/_Project/Scripts/Editor/BuildScripts.cs`:

```csharp
using UnityEditor;
using UnityEditor.Build.Reporting;
using UnityEngine;

public static class BuildScripts
{
    public static void BuildWindows()
    {
        var options = new BuildPlayerOptions
        {
            scenes = EditorBuildSettingsScene.GetActiveSceneList(EditorBuildSettings.scenes),
            locationPathName = "Builds/Windows/SoulFoodSushi.exe",
            target = BuildTarget.StandaloneWindows64,
            options = BuildOptions.None
        };
        BuildReport report = BuildPipeline.BuildPlayer(options);
        if (report.summary.result != BuildResult.Succeeded)
            throw new System.Exception("Build failed: " + report.summary.result);
    }
}
```

Invoke:

```powershell
Unity.exe -batchmode -quit -nographics -projectPath <PROJECT> `
  -buildTarget StandaloneWindows64 -executeMethod BuildScripts.BuildWindows `
  -logFile Builds/build.log
```

(`unity build` from the CLI is the alternative; confirm its exact flags with `unity build --help`.)

Verify, in order: exit code 0 → `Builds/Windows/SoulFoodSushi.exe` and `SoulFoodSushi_Data/` exist and are fresh → log contains "Build succeeded" → smoke-launch the .exe from a clean folder and confirm the loop is completable start to end card. A build that only runs in the Editor is not a playable build.

## 6. Movement numbers (copied, not invented)

Source framework: Steve Swink, *Game Feel* (Morgan Kaufmann, 2008) — tune response with explicit metrics, not vibes. Concrete starting constants from Celeste's published `Player.cs` (Maddy Thorson / Noel Berry, MIT reference code) and Thorson's "Celeste & Forgiveness" (mattmakesgames.com, 2020). Celeste is 2D at 60 Hz in pixel units — translate ratios, not raw pixels, to this 3D controller:

- Coyote time: **0.1 s** (`JumpGraceTime`)
- Jump buffer: **~0.08–0.1 s** (Celeste's ~4 frames is community-measured; its Input.cs was never released)
- Variable jump: sustain upward speed while held up to **0.2 s** (`VarJumpTime`)
- Apex hang: gravity × **0.5** while |vertical speed| is small and jump held (`HalfGravThreshold`)
- Ground acceleration: reach top speed in **~0.09–0.1 s** (`MaxRun`/`RunAccel`); air accel × **0.65** (`AirMult`)
- Corner correction: nudge up to **½ tile** on head-bonk (`UpwardCornerCorrection` 4 px); ceiling grace **0.05 s**

The demo's loop is mostly locomotion + interaction, so these matter mainly for how the Avatar feels crossing the plaza. Apply to the Starter Assets controller's exposed values where they exist; do not rewrite the controller for feel this week.

## 7. Art pass (only after the loop plays and the video is recorded)

Grey-box first with ProBuilder: plaza ground, ATM block, gate, counter UI. Art never blocks the loop.

Swap in, one at a time, rebuilding after each swap: the Ledger look (marble/gold/deco — match the Three.js Dojo scene's Ledger district) and the character GLBs in this packet's `models/` folder (copy them into `Assets/_Project/Models/` at art-pass time): Avatar retopo 10k (player), NORI retopo 10k (holo-table or end-card presence), Maki retopo 12k (companion, if time). All three are single-mesh, no skins/animations, native height 1.0, feet at y=0.

## 8. Effects and combat feel (for this loop, and the Rogue Roll phase after)

This week's loop needs exactly three effects: coin-duplication spill at the ATM, the patch moment, and the shard pickup sparkle. Use **Effekseer** (adopted Dec 10): editor + EffekseerForUnity plugin both **1.80.8**, MIT, Unity 2019.4+, URP supported (add `EffekseerRenderPassFeature` to the ForwardRenderer asset). Author in the Effekseer editor → export `.efkefc` → import generates an `EffekseerEffectAsset` → play via `EffekseerEmitter` or `EffekseerSystem.PlayEffect()`. Starter list from the pack; if time is tight build in this order: hit sparks, slash trail, pickup sparkle, level-up ring.

Readability rules, from Riot's LoL VFX Style Guide and Chamberlin (Blizzard) & Keyser (Riot), "Artistic Principles of VFX" (GDC 2017): clarity before clutter; an effect's visual extent equals its hitbox; every effect reads as anticipation → main → dissipation; minimize linger.

Combat feel numbers (Rogue Roll fight is roadmap, not this week — recorded here so they are not invented later):
- Hitstop: Street Fighter reference ~9/11/13 frames (light/medium/heavy) at 60 fps (secondary compilations); demo starting point light 2–4 frames, heavy 6–10 frames. Sakurai, "Stop for Big Moments!" (2022): hit stop scales with attack power; add boss stop + finish zoom for big moments.
- Screenshake: Eiserloh, "Juicing Your Cameras With Math" (GDC 2016) — trauma model: hits add 0.2–0.5 trauma, linear decay, shake = trauma² (or ³), Perlin noise not random, rotational-only in 3D. Nijman, "The Art of Screenshake" (Vlambeer, 2013) + Nuclear Throne numbers: camera kick 6 px, freeze 10–20 ms per hit, knockback 3 px/frame.
- Layering method: Jonasson & Purho, "Juice It or Lose It" (2012) — maximum output for minimum input; stack small effects rather than one big one.
- Combat tenets: Sheth, "Evolving Combat in God of War" (GDC 2019) — exaggerated hit reactions, attacks move you forward, strike assist. Loudy & Campbell, "Push Forward Combat in DOOM" (GDC 2018).

## 9. Acceptance checklist

- [ ] Editor version, Windows Build Support, license recorded (§3)
- [ ] Blank Windows build runs outside the Editor
- [ ] Loop completable in the built .exe: spawn → counter climbing → gate Guest→Admin → gate opens → ATM patch → counter holds → shard → end card
- [ ] Build zipped from a clean folder and re-run from the zip
- [ ] Gameplay video recorded from that same build: one clean run, 2–3 minutes, no cuts that hide loading
- [ ] Art pass (if time): Ledger look + character GLBs swapped in one at a time, rebuild after each

## 10. Sources

Key primaries: Unity Assistant 2.20 manual (deprecation notice), Unity CLI docs + migration page (docs.unity.com/en-us/unity-cli), Unity CLI 1.0 announcement (Nov 17, 2026), CoplayDev/unity-mcp GitHub (MIT, v10.3.0), Unity build-script docs (BuildPipeline), Thorson "Celeste & Forgiveness" + Celeste Player.cs constants, Swink *Game Feel* (2008), Nijman "The Art of Screenshake" (2013), Jonasson & Purho "Juice It or Lose It" (2012), Eiserloh GDC 2016, Sakurai 2022, Sheth GDC 2019, Chamberlin & Keyser GDC 2017, Riot LoL VFX Style Guide, Effekseer official docs.
