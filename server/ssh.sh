#!/bin/bash
# GitHub Actions ichida: server tirikligini tekshiradi (alive) yoki o'rnatadi (setup). Kerak: ORACLE_IP, ORACLE_KEY.
D="$(dirname "$0")"; K=$(mktemp); trap 'rm -f "$K"' EXIT; python3 "$D/kalit.py" > "$K"; chmod 600 "$K"
echo "kalit izi: $(openssl rsa -in "$K" -pubout -outform DER 2>/dev/null | sha256sum | cut -c1-16)"      # ochiq qismining izi, maxfiy emas
IP=$(echo "$ORACLE_IP" | tr -d ' \r\n'); H="$D/known_hosts"
[ -n "$IP" ] && [ -n "$ORACLE_KEY" ] || { echo "server ulanmagan"; exit 1; }
if [ "$1" = setup ] && [ ! -s "$H" ]; then O="StrictHostKeyChecking=accept-new"; H=$(mktemp); else O="StrictHostKeyChecking=yes"; fi
r() { ssh -i "$K" -o "$O" -o UserKnownHostsFile="$H" -o HostKeyAlias=tmart -o ConnectTimeout=15 -o BatchMode=yes -o LogLevel=ERROR "ubuntu@$IP" "$@" 2>&1 | sed "s/$IP/SERVER/g"; return "${PIPESTATUS[0]}"; }
cp2() { scp -q -i "$K" -o "$O" -o UserKnownHostsFile="$H" -o HostKeyAlias=tmart -o ConnectTimeout=15 -o BatchMode=yes "$1" "ubuntu@$IP:$2" 2>&1 | sed "s/$IP/SERVER/g"; return "${PIPESTATUS[0]}"; }
v() { printf %s "${!1}" | tr -d ' \r\n"'; }
if [ "$1" = log ]; then U="https://${IP//./-}.sslip.io"; I=$(python3 -c "import json;print(' '.join(p['image'] for p in json.load(open('$D/../posts.json'))))")
  n=0; for i in $I; do [ "$(curl -s -m 15 -o /dev/null -w '%{http_code}%{content_type}' "$U/$i")" = 200image/jpeg ] && n=$((n+1)); done; echo "tashqaridan ochilgan rasmlar: $n"
  for i in state.json ci.py posts.json s/ s/../state.json tmart.env server/oracle/loop.sh s/.x.jpg; do echo "yopiq bo'lishi kerak: $i $(curl -s -m 15 --path-as-is -o /dev/null -w '%{http_code}' "$U/$i")"; done
  r 'echo "holat yangilangan: $(( $(date +%s) - $(stat -c %Y tmart/state.json) )) soniya oldin; aylanish: $(pgrep -fc ci.py)"; stat -c "%a %n" tmart.env buffer.key; systemctl is-enabled tmart caddy'
  r 'systemctl is-active tmart caddy; date; uptime; free -m | sed -n 2p; df -h / | tail -1; sudo journalctl -u tmart -n 40 --no-pager -o cat; python3 -c "
import json;s=json.load(open(\"tmart/state.json\"));print({k:v.get(\"state\") for k,v in s[\"ig\"].items()}, s[\"tg\"][\"ok\"], s[\"tg\"].get(\"key\",{}).get(\"end\"))"'; exit; fi
r 'echo ULANDI; . /etc/os-release; echo "$PRETTY_NAME"; free -m | sed -n 2p' || { echo "XATO: serverga kirib bo'lmadi"; exit 1; }
echo "HOST: tmart $(r 'cat /etc/ssh/ssh_host_ed25519_key.pub' | cut -d" " -f1,2)"
if [ "$1" = port ]; then for p in 22 80 443; do timeout 8 bash -c "echo > /dev/tcp/$IP/$p" 2>/dev/null && echo "$p ochiq" || echo "$p YOPIQ"; done; r 'systemctl is-active caddy; sudo ss -ltn | grep -E ":(80|443) "; sudo iptables -L INPUT -n --line-numbers | head -8; sudo journalctl -u caddy -n 6 --no-pager -o cat | cut -c1-250'; exit; fi
T=$(mktemp); tar -czf "$T" -C "$D/.." --exclude=.git --exclude=ish --exclude=s/x --exclude=__pycache__ . && cp2 "$T" tmart.tgz || exit 1
printf 'TG_TOKEN=%s\nTG_CHAT_ID=%s\nBASE_URL=https://%s.sslip.io\n' "$(v TG_TOKEN)" "$(v TG_CHAT_ID)" "${IP//./-}" | r 'umask 077; cat > tmart.env'
v BUFFER_KEY | r '[ -s buffer.key ] && cat >/dev/null || { umask 077; cat > buffer.key; }'      # botda almashtirilgan kalit saqlanib qoladi
r "mkdir -p tmart && tar -xzf tmart.tgz -C tmart ./server/oracle && bash tmart/server/oracle/ornat.sh $IP"
