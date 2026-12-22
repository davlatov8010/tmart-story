#!/bin/bash
# Oracle serverda doim ishlaydi. GitHub ishlatilmaydi.
cd "$(dirname "$0")/../.." || exit 1
export SERVER=1 TMART_LISTEN=${TMART_LISTEN:-50} KEYFILE=${KEYFILE:-$HOME/buffer.key}
while :; do
  s=$(date +%s); BUFFER_KEY=$(cat "$KEYFILE" 2>/dev/null) timeout 600 python3 ci.py
  [ -n "$ONCE" ] && exit; [ $(( $(date +%s) - s )) -lt 20 ] && sleep 20
done
