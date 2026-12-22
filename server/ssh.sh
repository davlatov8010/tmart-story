#!/bin/bash
# GitHub Actions ichida: server tirikligini tekshiradi (alive) yoki o'rnatadi (setup). Kerak: ORACLE_IP, ORACLE_KEY.
D="$(dirname "$0")"; K=$(mktemp); trap 'rm -f "$K"' EXIT; printf '%s\n' "$ORACLE_KEY" | tr -d '\r' > "$K"; chmod 600 "$K"
IP=$(echo "$ORACLE_IP" | tr -d ' \r\n'); H="$D/known_hosts"
[ -n "$IP" ] && [ -n "$ORACLE_KEY" ] || { echo "server ulanmagan"; exit 1; }
if [ "$1" = setup ] && [ ! -s "$H" ]; then O="StrictHostKeyChecking=accept-new"; H=$(mktemp); else O="StrictHostKeyChecking=yes"; fi
r() { ssh -i "$K" -o "$O" -o UserKnownHostsFile="$H" -o HostKeyAlias=tmart -o ConnectTimeout=15 -o BatchMode=yes -o LogLevel=ERROR "ubuntu@$IP" "$@" 2>&1 | sed "s/$IP/SERVER/g"; return "${PIPESTATUS[0]}"; }
envs() { for n in TG_TOKEN TG_CHAT_ID BUFFER_KEY; do printf '%s="%s"\n' "$n" "$(printf %s "${!n}" | tr -d ' \r\n"')"; done; }
SYNC='umask 077; cat > tmart.env.n; if cmp -s tmart.env.n tmart.env; then rm tmart.env.n; else mv tmart.env.n tmart.env; sudo systemctl restart tmart 2>/dev/null; fi; true'
if [ "$1" = alive ]; then
  [ -s "$H" ] && envs | r "$SYNC" && r '[ $(( $(date +%s) - $(cat tmart.ok 2>/dev/null || echo 0) )) -lt 600 ]'; exit
fi
echo "HOST: $(r 'cat /etc/ssh/ssh_host_ed25519_key.pub' | cut -d" " -f1,2)"
r 'set -e; cloud-init status --wait >/dev/null 2>&1 || true; sudo apt-get -o DPkg::Lock::Timeout=300 update -qq; sudo DEBIAN_FRONTEND=noninteractive apt-get -o DPkg::Lock::Timeout=300 install -yqq git python3-pil >/dev/null
[ -f .ssh/repo ] || ssh-keygen -qt ed25519 -N "" -C tmart-server -f .ssh/repo; echo "DEPLOY KEY: $(cat .ssh/repo.pub)"
[ -d tmart-story ] || git clone -q https://github.com/davlatov8010/tmart-story; cd tmart-story
git remote set-url origin git@github.com:davlatov8010/tmart-story.git; git config core.sshCommand "ssh -i /home/ubuntu/.ssh/repo -o StrictHostKeyChecking=accept-new"; git config user.name tmart-bot; git config user.email tmart-bot@users.noreply.github.com' || exit 1
envs | r "$SYNC"
r 'cd tmart-story && git pull -q --rebase && git push -q --dry-run 2>/dev/null' || { echo "KUTILMOQDA: yuqoridagi DEPLOY KEY GitHub'ga yozish huquqi bilan qo'shilsin, keyin qayta ishga tushiring"; exit 1; }
r 'sudo cp tmart-story/server/tmart.service /etc/systemd/system/ && sudo systemctl daemon-reload && sudo systemctl enable -q tmart && sudo systemctl restart tmart && sleep 90; systemctl is-active tmart; ls -l tmart.ok && echo "SERVER TAYYOR"; free -m | sed -n 2p; sudo journalctl -u tmart -n 15 --no-pager -o cat'
