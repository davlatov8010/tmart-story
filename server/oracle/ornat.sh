#!/bin/bash
# Serverda: paketni ochadi, kerakli dasturlarni qo'yadi, botni yoqadi. Qayta ishga tushirsa yangilaydi.
set -e; cd ~; IP=$1; B="https://${IP//./-}.sslip.io"
echo "Dasturlar o'rnatilmoqda, 2-5 daqiqa..."
sudo cloud-init status --wait >/dev/null 2>&1 || true
export DEBIAN_FRONTEND=noninteractive; A="sudo -E apt-get -o DPkg::Lock::Timeout=300"; command -v caddy >/dev/null && python3 -c 'import PIL' 2>/dev/null || { export NEEDRESTART_SUSPEND=1; $A update -qq; $A install -yqq python3-pil caddy >/dev/null; }
sudo systemctl stop tmart 2>/dev/null || true
mkdir -p tmart; rm -f state.zaxira.json; systemctl is-enabled -q tmart 2>/dev/null && cp tmart/state.json state.zaxira.json || true      # bot ishlagan bo'lsa, xotirasi serverda asosiy
tar -xzf tmart.tgz -C tmart; [ -f state.zaxira.json ] && cp state.zaxira.json tmart/state.json; rm -f tmart.tgz
for p in 80 443; do sudo iptables -C INPUT -p tcp --dport $p -j ACCEPT 2>/dev/null || sudo iptables -I INPUT -p tcp --dport $p -j ACCEPT; done; sudo netfilter-persistent save >/dev/null 2>&1 || true
chmod 755 ~; printf '%s {\n\troot * /home/ubuntu/tmart\n\t@rasm path_regexp ^/s/[^.].*\\.jpg$\n\thandle @rasm {\n\t\tfile_server\n\t}\n\trespond 404\n}\n' "${B#https://}" | sudo tee /etc/caddy/Caddyfile >/dev/null; sudo systemctl restart caddy
R=$(python3 -c "import json;print(json.load(open('tmart/posts.json'))[0]['image'])"); echo "Rasm havolasi tekshirilmoqda..."
for i in $(seq 18); do T=$(curl -s -m 10 --resolve "${B#https://}:443:127.0.0.1" -o /dev/null -w '%{http_code} %{content_type}' "$B/$R" || true); [ "$T" = "200 image/jpeg" ] && break; sleep 5; done
[ "$T" = "200 image/jpeg" ] || { echo; echo "XATO: rasm havolasi ochilmadi ($T)."; echo "Oracle'da 80 va 443 portlar ochilmagan bo'lishi mumkin. Shu oynani skrinshot qilib Claude'ga yuboring."; exit 1; }
[ -s tmart.env ] && [ -s buffer.key ] || python3 tmart/server/oracle/sozla.py "$B"
sudo cp tmart/server/oracle/tmart.service /etc/systemd/system/; sudo systemctl daemon-reload; sudo systemctl enable -q tmart; sudo systemctl restart tmart
echo "Bot yoqildi, 30 soniya kuzataman..."; sleep 30; systemctl is-active tmart; sudo journalctl -u tmart -n 12 --no-pager -o cat
echo; echo "=== TAYYOR: bot Oracle'da ishlayapti ==="
