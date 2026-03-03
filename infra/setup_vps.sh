#!/bin/bash
# SFS-OS VPS Bootstrap
# Oracle Cloud Always-Free ARM (Ubuntu 22.04 / 24.04)
# Run once as ubuntu user after first SSH into the instance.
# Usage: bash infra/setup_vps.sh

set -e

echo "================================================"
echo "SFS-OS VPS Bootstrap — NEO Gents Consultancy"
echo "================================================"

# ---- 1. SYSTEM UPDATE ----
echo "[1/9] Updating system packages..."
sudo apt update -y && sudo apt upgrade -y

# ---- 2. UFW FIREWALL ----
echo "[2/9] Configuring UFW firewall (SSH only)..."
sudo ufw allow 22/tcp
sudo ufw --force enable
sudo ufw status
# OpenClaw binds to 127.0.0.1:18789 — no inbound rule needed.

# ---- 3. PYTHON 3.11 ----
echo "[3/9] Installing Python 3.11..."
sudo apt install -y python3.11 python3.11-venv python3-pip
python3.11 --version

# ---- 4. OPENCLAW INSTALL ----
echo "[4/9] Installing OpenClaw..."
# OpenClaw is a Node.js package — requires Node + npm.
# Install Node 20 LTS via nodesource if not already present.
if ! command -v node &>/dev/null; then
  curl -fsSL https://deb.nodesource.com/setup_20.x | sudo -E bash -
  sudo apt install -y nodejs
fi
node --version && npm --version
sudo npm install -g openclaw
openclaw --version || echo "  OpenClaw installed. Verify with: openclaw --version"

# ---- 5. OPENCLAW SYSTEMD SERVICE ----
echo "[5/9] Creating OpenClaw systemd service..."
OPENCLAW_BIN=$(which openclaw)
sudo tee /etc/systemd/system/openclaw.service > /dev/null <<EOF
[Unit]
Description=OpenClaw AI Gateway
After=network.target

[Service]
Type=simple
User=ubuntu
ExecStart=${OPENCLAW_BIN} serve --host 127.0.0.1 --port 18789
Restart=always
RestartSec=5
Environment=OPENROUTER_API_KEY=REPLACE_WITH_YOUR_KEY

[Install]
WantedBy=multi-user.target
EOF
sudo systemctl daemon-reload
sudo systemctl enable openclaw
echo "  Edit /etc/systemd/system/openclaw.service and replace OPENROUTER_API_KEY."
echo "  Then run: sudo systemctl start openclaw"

# ---- 6. CLONE REPO ----
echo "[6/9] Cloning SFS-OS repo..."
cd /home/ubuntu
if [ -d "sfs-os" ]; then
  echo "  sfs-os directory already exists. Pulling latest..."
  cd sfs-os && git pull
else
  echo "  Clone your repo here:"
  echo "    git clone https://github.com/YOUR_ORG/sfs-os.git /home/ubuntu/sfs-os"
  echo "  (Replace with your actual repo URL)"
fi

# ---- 7. PYTHON VENV + DEPS ----
echo "[7/9] Setting up Python virtual environment..."
cd /home/ubuntu/sfs-os
python3.11 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

# ---- 8. DATA + BRIEFS DIRECTORIES ----
echo "[8/9] Creating data and output directories..."
mkdir -p data/business data/personal briefs logs
chmod 700 data
echo "  data/ is permission 700 — financial files are protected."

# ---- 9. ENV FILE ----
echo "[9/9] Setting up .env file..."
if [ ! -f .env ]; then
  cp .env.example .env
  echo "  .env created from template. Fill in your OPENROUTER_API_KEY:"
  echo "    nano /home/ubuntu/sfs-os/.env"
else
  echo "  .env already exists. Skipping."
fi

echo ""
echo "================================================"
echo "Bootstrap complete."
echo ""
echo "Next steps:"
echo "  1. Add your OPENROUTER_API_KEY:"
echo "     nano /home/ubuntu/sfs-os/.env"
echo ""
echo "  2. Configure OpenClaw service:"
echo "     sudo nano /etc/systemd/system/openclaw.service"
echo "     sudo systemctl enable openclaw"
echo "     sudo systemctl start openclaw"
echo ""
echo "  3. Verify OpenClaw is running:"
echo "     curl http://127.0.0.1:18789/v1/models"
echo ""
echo "  4. Drop data files:"
echo "     /home/ubuntu/sfs-os/data/business/  (leads.csv, crm_notes.txt, etc.)"
echo "     /home/ubuntu/sfs-os/data/personal/  (bank_month.csv, calendar.txt, etc.)"
echo ""
echo "  5. Test manually:"
echo "     cd /home/ubuntu/sfs-os && .venv/bin/python seed.py"
echo ""
echo "  6. Install cron:"
echo "     crontab -e"
echo "     Then paste contents of deploy/cron_entry.txt"
echo "================================================"
