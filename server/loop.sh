#!/bin/bash
# Serverda doim ishlaydi: kodni yangilaydi, botni yuritadi. Har aylanish ~1 daqiqa, tugmalarga darrov javob beradi.
cd "$(dirname "$0")/.." || exit 1
export SERVER=1 TMART_LISTEN=${TMART_LISTEN:-50} GITHUB_REPOSITORY=davlatov8010/tmart-story GITHUB_REF_NAME=main
while :; do
  s=$(date +%s)
  if timeout 60 git pull -q --rebase --autostash; then
    timeout 600 python3 ci.py; date +%s > "$HOME/tmart.ok"      # zaxira bot shu belgiga qarab server tirikligini biladi
  else
    git rebase --abort 2>/dev/null; timeout 60 git fetch -q origin main && git reset -q --hard origin/main      # GitHub'dagi holat asosiy: story chiqishidan oldin har doim o'sha yerga yoziladi
    echo "XATO: GitHub'dan yangilanmadi"        # eskirgan holat bilan ishlamaymiz: story ikki marta chiqmasin
  fi
  [ -n "$ONCE" ] && exit; [ $(( $(date +%s) - s )) -lt 20 ] && sleep 20
done
