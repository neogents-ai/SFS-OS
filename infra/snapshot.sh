#!/bin/bash
# infra/snapshot.sh — VPS State Snapshot
# Run this after any infrastructure change to auto-document current state.
# Usage: bash infra/snapshot.sh
# Output: infra/snapshots/YYYY-MM-DD.md (and symlinks infra/current.md)
#
# Run remotely from Mac:
#   ssh -i ~/neo-rsa ubuntu@167.234.209.88 "cd ~/sfs-os && bash infra/snapshot.sh"

set -e

DATE=$(date +%Y-%m-%d)
TIME=$(date +"%Y-%m-%d %H:%M UTC")
OUTDIR="$(dirname "$0")/snapshots"
OUTFILE="$OUTDIR/$DATE.md"
CURRENT="$(dirname "$0")/current.md"

mkdir -p "$OUTDIR"

echo "Taking VPS snapshot → $OUTFILE"

cat > "$OUTFILE" << MDEOF
# VPS Snapshot — $TIME

## System
\`\`\`
$(uname -a)
$(lsb_release -d 2>/dev/null | cut -f2-)
Uptime: $(uptime -p)
\`\`\`

## Network
| Field | Value |
|---|---|
| Hostname | $(hostname) |
| Public IP | $(curl -s ifconfig.me 2>/dev/null || echo "unknown") |
| Private IP | $(hostname -I | awk '{print $1}') |

## Firewall (iptables INPUT)
\`\`\`
$(sudo iptables -L INPUT -n --line-numbers 2>/dev/null | head -30)
\`\`\`

## WireGuard
\`\`\`
$(sudo wg show 2>/dev/null || echo "WireGuard not running")
\`\`\`

## Docker Containers
\`\`\`
$(docker ps --format "table {{.Names}}\t{{.Image}}\t{{.Status}}\t{{.Ports}}" 2>/dev/null || echo "Docker not running")
\`\`\`

## Crontab (ubuntu)
\`\`\`
$(crontab -l 2>/dev/null || echo "no crontab")
\`\`\`

## Systemd Services (active, non-system)
\`\`\`
$(systemctl list-units --type=service --state=running --no-pager 2>/dev/null | grep -v "\.scope" | head -30)
\`\`\`

## Disk Usage
\`\`\`
$(df -h / /home 2>/dev/null)
\`\`\`

## Memory
\`\`\`
$(free -h)
\`\`\`

## Installed Key Packages
\`\`\`
$(dpkg -l | grep -E "^ii" | awk '{print $2, $3}' | grep -E "wireguard|docker|nginx|caddy|python3|node|npm|git|ufw|fail2ban" 2>/dev/null)
\`\`\`

## Open Ports (listening)
\`\`\`
$(sudo ss -tlnpu 2>/dev/null | grep LISTEN | head -20)
\`\`\`
MDEOF

# Symlink current.md → latest snapshot
ln -sf "snapshots/$DATE.md" "$CURRENT"

echo "Done. Snapshot: $OUTFILE"
echo "Symlink: $CURRENT → snapshots/$DATE.md"
