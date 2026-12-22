"""ORACLE_KEY matnini tartibga soladi (qatorlari yopishib yoki buzilib qolgan bo'lsa). Kalitning o'zini logga yozmaydi."""
import os, re, sys
t = os.environ.get("ORACLE_KEY", "").replace("\\n", "\n").replace("\r", "").replace("\ufeff", "")
if "-----" not in t and re.fullmatch(r"MII[A-Za-z0-9+/\s]+=*\s*", t.strip()): t = f"-----BEGIN RSA PRIVATE KEY-----\n{t.strip()}\n-----END RSA PRIVATE KEY-----"      # chegara qatorlari nusxalanmagan
m = re.search(r"-----BEGIN ([A-Z ]*PRIVATE KEY)-----(.*?)-----END \1-----", t, re.S)
b = re.sub(r"\s", "", m[2]) if m else ""
print(f"kalit: belgilar={len(t)} qatorlar={t.count(chr(10)) + 1} boshi={'BEGIN' in t} oxiri={'END' in t} ochiq_kalit={t.strip().startswith('ssh-')} matn={len(b)} toza={bool(re.fullmatch(r'[A-Za-z0-9+/]+=*', b))} 4ga={len(b) % 4 == 0}", file=sys.stderr)
sys.stdout.write(f"-----BEGIN {m[1]}-----\n" + "\n".join(b[i:i+64] for i in range(0, len(b), 64)) + f"\n-----END {m[1]}-----\n" if m else t + "\n")
