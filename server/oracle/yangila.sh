#!/bin/bash
# Serverda botni yangilaydi: yangi nusxa ichidan ishga tushiriladi. Holat (state.json), kalitlar va almashtirilgan rasmlar saqlanadi.
# Yangi bot yurmasa, eskisini o'zi qaytaradi.
set -e
Y="$(cd "$(dirname "$0")/../.." && pwd)"; T="${TMART_DIR:-$HOME/tmart}"; Z="$HOME/tmart-zaxira"; C="${SYSTEMCTL:-sudo systemctl}"; W="${KUT:-25}"
KOD="ci.py tg.py buf.py sana.py poster.py server/oracle/loop.sh"
[ -s "$T/state.json" ] || { echo "XATO: serverda bot topilmadi, hech narsa o'zgarmadi"; exit 1; }
if [ "$1" != majburan ]; then      # serverdagi kod biz bilgan nusxa bo'lsagina ustiga yozamiz
  for f in $KOD; do h=$(sha256sum < "$T/$f" | cut -c1-64); { grep -q "$h  $f" "$Y/server/oracle/asos.sha256" || cmp -s "$T/$f" "$Y/$f"; } || { echo "TO'XTADI: serverdagi $f boshqa joyda o'zgartirilgan. Hech narsa o'zgarmadi, shu yozuvni Claude'ga yuboring."; exit 1; }; done
fi
(cd "$Y" && python3 -m py_compile ci.py tg.py buf.py sana.py poster.py && python3 -c 'import json;assert json.load(open("posts.json"))') || { echo "XATO: yangi nusxa buzuq, hech narsa o'zgarmadi"; exit 1; }
echo "Yangilanmoqda..."
$C stop tmart; trap 'echo "XATO: yangilash uzildi, bot qayta yoqildi. Shu oynani Claude'"'"'ga yuboring."; $C start tmart' ERR
rm -rf "$Z"; mkdir "$Z"; (cd "$T" && cp -a --parents $KOD posts.json dates.json state.json "$Z/")
(cd "$Y" && tar -cf - --exclude=./state.json --exclude=./s/x --exclude=./ish --exclude=./.github --exclude=__pycache__ .) | tar -xf - -C "$T" --no-same-owner
$C start tmart; sleep "$W"
if [ "$($C is-active tmart)" = active ] && ! sudo journalctl -u tmart --since "-${W}s" --no-pager -o cat 2>/dev/null | grep -q Traceback; then echo "=== TAYYOR: bot yangilandi va ishlayapti ==="
else $C stop tmart || true; S=$(mktemp); cp "$T/state.json" "$S"; cp -a "$Z/." "$T/"; cp "$S" "$T/state.json"; rm -f "$S"; $C start tmart; echo "XATO: yangi bot yurmadi, eskisi qaytarildi. Shu oynani Claude'ga yuboring."; exit 1; fi
