"""Telegram bot: rasmni egasiga yuboradi, "Qo'yamiz" bosilsa tasdiqlaydi."""
import datetime as dt, json, os, urllib.error, urllib.request
import poster
API = os.environ.get("TMART_TG_API", "https://api.telegram.org")
AHEAD = dt.timedelta(hours=16)      # rasm chiqishidan shuncha oldin yuboriladi
def call(method, **a):
    r = urllib.request.Request(f"{API}/bot{os.environ['TG_TOKEN'].strip()}/{method}", json.dumps(a).encode(), {"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(r, timeout=60) as x: return json.load(x)["result"]
    except urllib.error.HTTPError as e:
        try: m = json.loads(e.read())["description"]
        except Exception: m = ""
        raise RuntimeError(f"Telegram {method}: HTTP {e.code} {m}") from None
    except urllib.error.URLError: raise RuntimeError(f"Telegram {method}: ulanib bo'lmadi") from None
def when(p): return dt.datetime.strptime(p["time"], "%Y-%m-%d %H:%M").replace(tzinfo=poster.TZ)
def kb(*rows): return {"inline_keyboard": [[{"text": t, "callback_data": d} for t, d in r] for r in rows]}

def step(posts, s, done, image_url):
    """s: {offset, sent, ok}. Tugmalarni o'qiydi, keyin yangi rasmlarni yuboradi."""
    chat = os.environ.get("TG_CHAT_ID", "").strip(); by = {p["id"]: p for p in posts}; now = dt.datetime.now(poster.TZ)
    for u in call("getUpdates", offset=s.get("offset", 0), timeout=0, allowed_updates=["message", "callback_query"]):
        s["offset"] = u["update_id"] + 1
        try:
            m, q = u.get("message"), u.get("callback_query")
            if m and not chat and m["chat"]["type"] == "private":
                call("sendMessage", chat_id=m["chat"]["id"], text=f"Sizning raqamingiz: {m['chat']['id']}\nUni GitHub'da TG_CHAT_ID ga qo'ying."); continue
            if not q or not chat or str(q["from"]["id"]) != chat: continue       # faqat egasi
            act, _, key = q["data"].partition(":"); p = by.get(key)
            if not p or act not in ("ok", "no"): continue
            if key in done: note = "Bu post allaqachon joylangan"
            elif act == "ok":
                s.setdefault("ok", {})[key] = True
                note = "⏰ Vaqti o'tib ketgan, joylanmaydi" if now >= when(p) + poster.LATE else f"✅ Tasdiqlandi: {when(p):%d.%m, %H:%M}"
            else: s.setdefault("ok", {})[key] = False; note = "❌ Qo'yilmaydi"
            rows = [] if key in done else [[("✅ Qo'yamiz", "ok:" + key)]] if act == "no" else [[("❌ Bekor qilish", "no:" + key)]]
            call("editMessageReplyMarkup", chat_id=chat, message_id=q["message"]["message_id"], reply_markup=kb([(note, "-")], *rows))
        except Exception as e: poster.log(f"XATO: {e}")
    if not chat: return
    for p in posts:
        key = p["id"]
        if key in s.setdefault("sent", {}) or key in done or not when(p) - AHEAD <= now < when(p) + poster.LATE: continue
        try:
            r = call("sendPhoto", chat_id=chat, photo=image_url(p), caption=f"🕙 {when(p):%d.%m, %H:%M} da {'story' if p.get('type')=='story' else 'post'} bo'lib chiqadi\n\n{p.get('caption','')}"[:1024], reply_markup=kb([("✅ Qo'yamiz", "ok:" + key), ("❌ Yo'q", "no:" + key)]))
            s["sent"][key] = r["message_id"]
        except Exception as e: poster.log(f"XATO: {e}")
def tell(t):
    chat = os.environ.get("TG_CHAT_ID", "").strip()
    if chat: call("sendMessage", chat_id=chat, text=t)
