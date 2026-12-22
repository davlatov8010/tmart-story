"""O'rnatishda: Telegram tokeni, egasi va Buffer kalitini so'raydi, tekshiradi, saqlaydi."""
import getpass, json, os, random, sys, time
H = os.path.expanduser("~"); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + "/../..")
os.environ.setdefault("TMART_HOME", "/tmp")
def save(n, t):
    with open(os.open(n, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600), "w") as f: f.write(t)
def ask(t): return (sys.stdin.readline() if os.environ.get("TMART_ASK") else getpass.getpass(t + "\n(qo'yish: sichqonchaning o'ng tugmasi, keyin Enter; yozuv ko'rinmaydi): ")).strip()
import buf, tg
base = sys.argv[1]
while True:
    os.environ["TG_TOKEN"] = ask("\n1/3. Telegram bot TOKENI")
    try: me = tg.call("getMe"); print("   Topildi: @" + me["username"]); break
    except Exception: print("   Token xato. BotFather bergan tokenni to'liq nusxalang.")
code = str(random.randint(100000, 999999)); print(f"\n2/3. Telegramda @{me['username']} ga shu raqamni yuboring:  {code}\n   Kutyapman...", flush=True)
uid = None; off = 0; end = time.time() + 900
while not uid and time.time() < end:
    try:
        for u in tg.call("getUpdates", timeout=20, offset=off, allowed_updates=["message", "callback_query"]):
            m = u.get("message") or {}; off = max(off, u["update_id"]) if not off else off
            if m.get("text", "").strip() == code and m["chat"]["type"] == "private": uid = str(m["from"]["id"])
    except Exception: time.sleep(3)
    time.sleep(0 if uid else 1)
if not uid: sys.exit("Raqam kelmadi. O'rnatishni qaytadan boshlang.")
print("   Tanidim.")
while True:
    os.environ["BUFFER_KEY"] = ask("\n3/3. Buffer KALITI")
    try: buf.channel(); print("   Instagram ulangan."); break
    except Exception as e: print("   Ishlamadi:", e)
save(H + "/buffer.key", os.environ["BUFFER_KEY"]); save(H + "/tmart.env", f"TG_TOKEN={os.environ['TG_TOKEN']}\nTG_CHAT_ID={uid}\nBASE_URL={base}\n")
