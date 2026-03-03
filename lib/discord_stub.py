"""
Discord Stub — v0
Disabled. Set config.discord.enabled = true and add DISCORD_WEBHOOK_URL to .env to activate.
"""
import os


def post_dashboard(content: str, config: dict) -> bool:
    if not config.get("discord", {}).get("enabled", False):
        print("  [discord] Posting disabled. Set discord.enabled=true in config/neo_gents.json to activate.")
        return False

    webhook_url = os.environ.get("DISCORD_WEBHOOK_URL")
    if not webhook_url:
        print("  [discord] DISCORD_WEBHOOK_URL not set in .env. Skipping post.")
        return False

    try:
        import urllib.request
        import json
        payload = json.dumps({"content": content[:1999]}).encode("utf-8")
        req = urllib.request.Request(
            webhook_url,
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req) as resp:
            return resp.status == 204
    except Exception as e:
        print(f"  [discord] Post failed: {e}")
        return False
