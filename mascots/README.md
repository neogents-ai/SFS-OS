# Mascots

Nori Maki is the face of the SoulFood Sushi OS.
One character. Three modes. Matrix meets Wakanda.

## Files

- `nori_maki.md` — full character bible: identity, three modes, animation states, VS Code hook

## How to add a mascot variant

1. Add a new section to `nori_maki.md` under "Three Modes"
2. Create the corresponding persona file in `prompts/personas/<name>.txt`
3. Register `"persona": "<name>"` in `config/neo_gents.json`
4. Document the color accent and voice in nori_maki.md

## VS Code Extension

The extension is not built yet. When it is:
- It reads `logs/events.jsonl` for current run state
- Maps state to Nori's animation states (documented in nori_maki.md)
- Renders the appropriate Nori Maki animation in the VS Code sidebar

The state format is stable. Build the extension when ready without changing any OS code.
