"""Telegram bot: rasmni egasiga yuboradi, tugmalar va menyuga javob beradi."""
import datetime as dt, hashlib, json, os, random, re, time, urllib.error, urllib.request
import poster
from sana import DAYS, MON
API = os.environ.get("TMART_TG_API", "https://api.telegram.org")
AHEAD = dt.timedelta(hours=16)      # rasm chiqishidan shuncha oldin yuboriladi
SOON = dt.timedelta(hours=1)        # tanlanmagan rasmni shuncha oldin eslatadi
LISTEN = float(os.environ.get("TMART_LISTEN", "120"))   # tugma bosilgach yana shuncha soniya kutib turadi
KEYEND = dt.date(2027, 1, 22)       # birinchi Buffer kaliti muddati; keyingilarini egasi botda tanlaydi
KEYFILE = os.environ.get("KEYFILE", "")      # to'liq serverda: yangi kalit bot orqali almashtiriladi
KEYHOW = ("\n\n1. publish.buffer.com/settings/api ni oching, <b>New Key</b> bosing, eng uzun muddatni tanlang, kalitni nusxalang\n2. Kalitni shu botga yuboring. Tekshirib, xabaringizni darrov o'chirib tashlayman." if KEYFILE else "\n\n1. publish.buffer.com/settings/api ni oching, <b>New Key</b> bosing, eng uzun muddatni tanlang, kalitni nusxalang\n"
          "2. github.com/davlatov8010/tmart-story/settings/environments ni oching, <b>story</b> ga kiring\n"
          "3. <b>INSTAGRAM</b> yonidagi qalamchani bosing, yangi kalitni qo'ying, saqlang\n\nKalitni bu yerga yozmang. Almashtirsangiz, o'zim sezaman va sizga aytaman.")
VER = 6                             # ko'rinish o'zgarsa oshiriladi: menyu va eski rasm yozuvi yangilanadi
DEL = "\n\n🗑 bosilsa, story ochiladi. U yerda ⋯ → Delete ni bosing."
PLAN, HELP, LAB = "📅 Reja", "❓ Yordam", "🧪 Sinov"
MENU = {"keyboard": [[{"text": PLAN}, {"text": HELP}], [{"text": LAB}]], "resize_keyboard": True, "is_persistent": True}

def call(method, **a):
    r = urllib.request.Request(f"{API}/bot{os.environ['TG_TOKEN'].strip()}/{method}", json.dumps(a).encode(), {"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(r, timeout=60) as x: return json.load(x)["result"]
    except urllib.error.HTTPError as e:
        try: m = json.loads(e.read())["description"]
        except Exception: m = ""
        raise RuntimeError(f"Telegram {method}: HTTP {e.code} {m}") from None
    except urllib.error.URLError: raise RuntimeError(f"Telegram {method}: ulanib bo'lmadi") from None
def download(fid):
    u = f"{API}/file/bot{os.environ['TG_TOKEN'].strip()}/{call('getFile', file_id=fid)['file_path']}"
    try:
        with urllib.request.urlopen(u, timeout=60) as x: return x.read()
    except Exception: raise RuntimeError("Telegram'dan rasm olinmadi") from None      # havolada token bor, logga chiqmasin
def owner(): return os.environ.get("TG_CHAT_ID", "").strip()
def auto(): return any(os.environ.get(n, "").strip() for n in ("BUFFER_KEY", "IG_TOKEN"))      # Instagram ulanganmi
def quiet(): return not 8 <= now().hour < 23 and os.environ.get("TMART_QUIET", "1") == "1"       # tunda o'zi xabar yozmaydi, faqat bosishlarga javob beradi
def now(): return dt.datetime.now(poster.TZ)
def when(p): return dt.datetime.strptime(p["time"], "%Y-%m-%d %H:%M").replace(tzinfo=poster.TZ)
def day(d):
    n = (d.date() - now().date()).days
    return {0: "Bugun, ", 1: "Ertaga, "}.get(n, "") + f"{d.day}-{MON[d.month-1]}, {DAYS[d.weekday()]}"

class Bot:
    """s: {offset, sent, ok, did, swap, seen, rem, ver}; done: Instagramga chiqqanlar."""
    def __init__(b, posts, s, done, url, prep=None):
        b.posts, b.s, b.done, b.url, b.prep = posts, s, done, url, prep; b.by = {p["id"]: p for p in posts}; b.live = None; b.used = False; b.probe = None; b.path = ""; b.pub = b.put = None       # sinov rejimi: story chiqaradi, rasmni saqlaydi; live: haqiqiy sinovda story chiqaruvchi funksiya
        for k in ("sent", "ok", "did", "swap", "seen", "rem"): s.setdefault(k, {})
    def src(b, p): return b.by.get(b.s["swap"].get(p["id"]), p)       # almashtirilgan bo'lsa, boshqa rasm
    def img(b, p):
        n = b.src(p); return p["image"] if n is p else f"s/x/{p['id']}_{n['id']}.jpg"     # shu kun sanasi yozilgan nusxa
    def final(b):
        """Instagramga beriladigan ro'yxat: almashtirish va tasdiqlar hisobga olingan."""
        return [{**p, "image": b.img(p), "ok": p["id"] not in b.s["did"] and b.s["ok"].get(p["id"], p.get("ok") is True)} for p in b.posts]
    def icon(b, k):
        if k in b.done: return {"joylandi": "🎉", "xato": "⚠️"}.get(b.done[k].get("state"), "⏳")
        return "🎉" if k in b.s["did"] else "✅" if b.s["ok"].get(k) else "▫️"
    def view(b, p):
        k, t, ok = p["id"], when(p), b.s["ok"].get(p["id"]); hm = f"{t:%H:%M}"; past = now() >= t + poster.LATE
        yes, dl, sw = ("✅ Qo'yamiz", "ok:" + k), ("🗑 O'chirish", "no:" + k), ("🔄 Almashtirish", "sw:" + k)
        rows, full, link = [], False, ""; d = b.done.get(k, {})
        if d.get("state") == "joylandi": link = d.get("link", ""); st = "🎉 Instagramga chiqdi." + (DEL if link else "")
        elif d.get("state") == "xato": st = "⚠️ Instagramga chiqmadi. O'zingiz qo'yib yuboring."
        elif d.get("state") == "noaniq": st = "❓ Chiqqan-chiqmagani noma'lum. Instagramni tekshiring, yo'q bo'lsa o'zingiz qo'yib yuboring."
        elif d: st = "⏳ Instagramga yuborildi, natijasini kutyapman."
        elif k in b.s["did"]: st = "🎉 Qo'yilgan. Barakalla!"
        elif past: st = "⏰ Vaqti o'tib ketdi."
        elif ok is True and auto(): st, rows = f"✅ Qo'yiladi: {hm} da o'zi chiqadi.", [[dl]]
        elif ok is True: full = True; st, rows = f"✅ Tanlandi. {hm} da eslataman.\n\n1. Rasmni oching va saqlang\n2. Instagram story'ga qo'ying\n3. «Qo'ydim» ni bosing", [[("📲 Qo'ydim", "did:" + k)], [dl]]
        else: st, rows = "Hali qo'yilmagan.", [[yes] if b.src(p).get("fixed") else [yes, sw]]
        kb = [[{"text": a, "callback_data": c} for a, c in r] for r in rows]
        if link: kb = [[{"text": "🗑 O'chirish", "url": link}]]
        if full: kb.insert(0, [{"text": "⬇️ Rasmni ochish", "url": b.url(b.img(p))}])
        return f"🍜 <b>{b.src(p).get('title', 'Story')}</b>\n🗓 {day(t)}, {hm}\n\n{st}", {"inline_keyboard": kb}
    def say(b, text, **a): return call("sendMessage", chat_id=owner(), text=text, parse_mode="HTML", **a)
    def media(b, mid, path, c, kb):
        for i in range(4):                  # yangi yuklangan rasm havolasi bir necha soniya kechikishi mumkin
            try: return call("editMessageMedia", chat_id=owner(), message_id=mid, media=dict(type="photo", media=b.url(path), caption=c, parse_mode="HTML"), reply_markup=kb)
            except RuntimeError as e:
                if "not modified" in str(e): return
                if i == 3: raise
                time.sleep(3)
    def redraw(b, p, mid, media=False):
        c, kb = b.view(p)
        try:
            if media: b.media(mid, b.img(p), c, kb)
            else: call("editMessageCaption", chat_id=owner(), message_id=mid, caption=c, parse_mode="HTML", reply_markup=kb)
        except RuntimeError as e:
            if "not modified" not in str(e): raise
    def swap(b, p):
        """Rasmni jadval oxiridagi, hali yuborilmagan rasm bilan almashtiradi."""
        s, k, cur = b.s, p["id"], b.src(p); seen = s["seen"].setdefault(k, [])
        if cur.get("fixed"): return False
        for z in reversed(b.posts):
            n = b.src(z)
            if z["id"] == k or z["id"] in s["sent"] or z["id"] in b.done or when(z) - AHEAD <= now() or n.get("fixed") or n["id"] in seen: continue
            if b.prep: b.prep([(p, n, f"s/x/{k}_{n['id']}.jpg"), (z, cur, f"s/x/{z['id']}_{cur['id']}.jpg")])
            seen.append(cur["id"]); s["swap"][k] = n["id"]; s["swap"][z["id"]] = cur["id"]; s["ok"].pop(k, None); return True
        return False
    def press(b, q):
        act, _, k = q["data"].partition(":"); p = b.by.get(k); mid = q["message"]["message_id"]; note = ""; media = False
        if act == "test":
            media = True
            if k == "sw":
                p = next((p for p in b.posts if when(p) > now()), b.posts[-1]); n = random.choice([x for x in b.posts if x is not p and not x.get("fixed")]); out = f"s/x/sinov_{n['id']}.jpg"
                if b.prep: b.prep([(p, n, out)])
                b.path = out; b.media(mid, out, *b.testview(False))
            elif k == "ok" and b.live:
                ed = lambda c, kb=[]: call("editMessageCaption", chat_id=owner(), message_id=mid, caption="🧪 <b>Haqiqiy sinov</b>\n\n" + c, parse_mode="HTML", reply_markup={"inline_keyboard": kb})
                f, b.live, b.used = b.live, None, True        # bir marta
                ed("⏳ Instagramga chiqaryapman. 1–5 daqiqa kuting, qayta bosmang.")
                try: v = f(b.path)
                except Exception as e: poster.log(f"XATO: {e}"); ed("⚠️ Chiqmadi: " + str(e).replace("<", "")[:300]); return
                poster.log(f"HAQIQIY SINOV: {v['state']}")
                ed({"joylandi": "🎉 Instagramga chiqdi." + DEL, "xato": "⚠️ Chiqmadi: " + v.get("why", "").replace("<", "")}.get(v["state"], "⏳ Yuborildi, lekin tasdig'i kechikyapti. Instagramni tekshiring."), [[{"text": "🗑 O'chirish", "url": v["link"]}]] if v.get("link") else [])
            elif b.used and k == "ok": note = "Sinov tugagan"; media = False
            else:
                c, kb = b.testview(k == "ok")
                try: call("editMessageCaption", chat_id=owner(), message_id=mid, caption=c, parse_mode="HTML", reply_markup=kb)
                except RuntimeError as e:
                    if "not modified" not in str(e): raise
        elif act == "lab": note = b.labpress(k, mid)
        elif act == "key":
            if b.s.get("key", {}).get("start") and k.isdigit():
                end = dt.date.fromisoformat(b.s["key"]["start"]) + dt.timedelta(days=int(k)); b.s["key"]["end"] = str(end)
                call("editMessageText", chat_id=owner(), message_id=mid, text=f"🔑 Yangi kalit ishlayapti. {end.day}-{MON[end.month-1]} {end.year}-yilda tugaydi, 5 kun oldin eslataman.")
        elif not p:
            note = "Bu eski rasm, o'rniga yangisi bor"
            call("editMessageReplyMarkup", chat_id=owner(), message_id=mid, reply_markup={"inline_keyboard": []})
        elif act in ("ok", "no", "sw", "did"):
            if k not in b.done and k not in b.s["did"] and now() < when(p) + poster.LATE:
                if act == "sw":
                    media = b.swap(p); note = "Mana, boshqasi!" if media else "Zaxirada boshqa rasm qolmadi"
                elif act == "did": b.s["did"][k] = True
                elif act == "ok": b.s["ok"][k] = True
                else: b.s["ok"].pop(k, None)       # o'chirish: yana tanlanmagan holatga qaytadi
            main = b.s["sent"].get(k, mid); b.redraw(p, main, media)
            if mid != main: call("editMessageReplyMarkup", chat_id=owner(), message_id=mid, reply_markup={"inline_keyboard": []})
        try: call("answerCallbackQuery", callback_query_id=q["id"], text=note)
        except RuntimeError: pass         # eskirgan bosish: Telegram javobni qabul qilmaydi
        if note and not media: b.say(note)
    def plan(b):
        a, d0 = [], None
        for p in b.posts:
            t = when(p)
            if not now().date() <= t.date() < now().date() + dt.timedelta(days=7): continue
            if t.date() != d0: d0 = t.date(); a.append(f"\n<b>{day(t)}</b>")
            a.append(f"{b.icon(p['id'])} {t:%H:%M}  {b.src(p).get('title', 'Story')}")
        return "📅 <b>7 kunlik reja</b>\n" + "\n".join(a or ["\nReja bo'sh."]) + "\n\n🎉 chiqdi  ✅ qo'yiladi  ▫️ qo'yilmagan\n\n" + b.stat()
    def stat(b):
        left = [p for p in b.posts if when(p) > now()]; n = len([p for p in b.posts if b.done.get(p["id"], {}).get("state") == "joylandi" or p["id"] in b.s["did"]])
        return (f"Qo'yilgan: {n} ta, oldinda: {len(left)} ta" + (f" ({when(left[-1]).day}-{MON[when(left[-1]).month-1]}gacha)\n" if left else "\n")
                + ("Instagram ulangan: story o'zi chiqadi" if auto() else "Instagram ulanmagan: story'ni o'zingiz qo'yasiz"))
    def help(b):
        return ("❓ <b>Bot qanday ishlaydi</b>\n\nHar kuni 2 ta story yuboraman: 10:00 va 18:00 uchun.\n\n✅ <b>Qo'yamiz</b>: vaqti kelganda chiqadi\n🔄 <b>Almashtirish</b>: o'rniga boshqa rasm\n🗑 <b>O'chirish</b>: hali chiqmagan bo'lsa bekor qiladi, chiqqan bo'lsa story'ni ochadi, u yerda o'zingiz o'chirasiz\n\nHech narsa bosmasangiz, story chiqmaydi.\n\n🧪 <b>Sinov</b>: o'z rasmingizni yuborasiz, tasdiqlasangiz darrov story bo'lib chiqadi\n"
                + ("" if auto() else "📲 <b>Qo'ydim</b>: Instagramga qo'yib bo'ldingiz\n") + ("\n⏳ Javob odatda bir necha soniyada keladi." if KEYFILE else "\n⏳ Javob 10 daqiqagacha, ba'zan ko'proq kechikishi mumkin.") + " Tugmani bir marta bosib kutsangiz bo'ldi. Tunda ham javob beraman, lekin yangi rasmlarni 08:00 dan keyin yuboraman.")
    def read(b, wait=0):
        """Yangi xabar va bosishlarni o'qiydi; nechta bo'lganini qaytaradi."""
        ups = call("getUpdates", offset=b.s.get("offset", 0), timeout=wait, allowed_updates=["message", "callback_query"])
        for u in ups:
            b.s["offset"] = u["update_id"] + 1
            try:
                m, q = u.get("message"), u.get("callback_query")
                if m and not owner() and m["chat"]["type"] == "private":
                    call("sendMessage", chat_id=m["chat"]["id"], text=f"Sizning raqamingiz: {m['chat']['id']}\nUni GitHub'da TG_CHAT_ID ga qo'ying."); continue
                if not owner() or str((q or m)["from"]["id"]) != owner(): continue       # faqat egasi
                if q:
                    try: b.press(q)
                    except Exception:
                        b.say("⚠️ Bajarib bo'lmadi. Birozdan keyin tugmani yana bosing."); raise
                elif KEYFILE and re.fullmatch(r"[\w.\-]{25,300}", m.get("text", "").strip()): b.newkey(m)
                else:
                    t = m.get("text", "")
                    if t in (LAB, "/sinov"): b.lab(); continue
                    if any(m.get(x) for x in ("photo", "document", "video", "animation", "sticker")): b.photo(m); continue
                    f = b.plan if t in (PLAN, "/reja") else b.help
                    b.say(f(), reply_markup=MENU)
            except Exception as e: poster.log(f"XATO: {e}")
        return len(ups)
    def upgrade(b):
        call("setMyCommands", commands=[dict(command="reja", description="7 kunlik reja"), dict(command="sinov", description="O'z rasmingizni story qilish"), dict(command="yordam", description="Tugmalar nima qiladi")])
        call("setMyShortDescription", short_description="T-MART uchun har kuni 2 ta tayyor story")
        call("setMyDescription", description="🍜 T-MART story yordamchisi\n\nHar kuni 2 ta tayyor story yuboraman. Yoqsa ✅ bosasiz, yoqmasa 🔄 almashtirasiz.")
        b.say("✨ <b>Bot yangilandi</b>\n\n🧪 <b>Sinov</b> tugmasi qo'shildi: uni bosib, rasm yuborasiz. Story qilib ko'rsataman, tasdiqlasangiz Instagramga chiqadi.", reply_markup=MENU)
        b.s["ver"] = VER
        for k, mid in b.s["sent"].items():
            if k in b.by and now() < when(b.by[k]) + poster.LATE:
                try: b.redraw(b.by[k], mid, True)
                except Exception as e: poster.log(f"XATO: {e}")
    def send(b):
        """Yangi rasmlar va eslatmalar."""
        s = b.s
        for p in b.posts:
            k, t = p["id"], when(p)
            if k in b.done or k in s["did"] or not t - AHEAD <= now() < t + poster.LATE: continue
            try:
                if k not in s["sent"]:
                    c, kb = b.view(p); s["sent"][k] = call("sendPhoto", chat_id=owner(), photo=b.url(b.img(p)), caption=c, parse_mode="HTML", reply_markup=kb)["message_id"]
                    if t - SOON <= now(): s["rem"][k] = "soon"
                    continue
                r = {"reply_parameters": {"message_id": s["sent"][k], "allow_sending_without_reply": True}}; name = b.src(p).get("title", "Story"); ok = s["ok"].get(k)
                if ok is None and k not in s["rem"] and t - SOON <= now() < t:
                    b.say(f"⏰ «{name}» {t:%H:%M} ga rejalangan, hali tanlamadingiz. Yuqoridagi rasmda ✅ yoki 🔄 ni bosing.", **r); s["rem"][k] = "soon"
                elif ok is True and not auto() and s["rem"].get(k) != "now" and now() >= t:
                    b.say(f"📲 Vaqti keldi! «{name}» ni Instagram story'ga qo'ying.", **r, reply_markup={"inline_keyboard": [[{"text": "⬇️ Rasmni ochish", "url": b.url(b.img(p))}], [{"text": "📲 Qo'ydim", "callback_data": "did:" + k}]]}); s["rem"][k] = "now"
            except Exception as e: poster.log(f"XATO: {e}")
    def testview(b, on):
        B = lambda t, d: {"text": t, "callback_data": "test:" + d}
        return "🧪 <b>Sinov xabari</b>\n\n" + ("✅ Qo'yiladi." if on else "Hali qo'yilmagan.") + ("\n\n❗️ Bu haqiqiy sinov: ✅ bosilsa, story Instagramga darrov chiqadi." if b.live else "\n\nBu faqat sinov, Instagramga chiqmaydi."), {"inline_keyboard": [[B("🗑 O'chirish", "no")] if on else [B("✅ Qo'yamiz", "ok"), B("🔄 Almashtirish", "sw")]]}
    def test(b):
        """Sinov: jadvalga tegmaydigan rasm va tugmalar; chiqqan sinov story'si bo'lsa, uni o'chirish havolasi."""
        for k, v in b.done.items():
            if k.startswith("sinov-") and v.get("link") and time.time() - v["t"] < 86400:
                b.say("🎉 <b>Sinov story'si</b> Instagramda turibdi." + DEL, reply_markup={"inline_keyboard": [[{"text": "🗑 O'chirish", "url": v["link"]}]]})
        p = next((p for p in b.posts if when(p) > now()), b.posts[-1]); c, kb = b.testview(False); b.path = b.img(p) if b.live else ""
        r = call("sendPhoto", chat_id=owner(), photo=b.url(b.img(p)), caption=c, parse_mode="HTML", reply_markup=kb)
        poster.log(f"Sinov yuborildi: {r['message_id']}")
    def lab(b):
        """Sinov rejimi: holatni tekshiradi va egasidan rasm kutadi."""
        a = ["✅ Bot ishlayapti"]; s = b.s
        if not auto(): a.append("▫️ Instagram ulanmagan")
        else:
            try: b.probe and b.probe(); a.append("✅ Instagram ulangan")
            except Exception as e: a.append("⚠️ Instagram ulanishida xato: " + str(e).replace("<", "")[:200])
        for p in [p for p in b.posts if when(p) > now()][:1]: a.append(f"{'✅' if s['ok'].get(p['id']) else '▫️'} {day(when(p))}, {when(p):%H:%M} «{b.src(p).get('title', 'Story')}»: " + ("tasdiqlangan" if s["ok"].get(p["id"]) else "hali tasdiqlanmagan"))
        if b.pub: s["labt"] = time.time(); a.append("\n📷 <b>Endi menga rasm yuboring.</b>\nUni story qilib ko'rsataman, tugmani bossangiz Instagramga chiqadi.")
        b.say("🧪 <b>Sinov rejimi</b>\n\n" + "\n".join(a), reply_markup=MENU)
    def photo(b, m):
        """Sinov rejimida egasi yuborgan rasm: story o'lchamiga keltirib, tugma bilan qaytaradi."""
        if not b.pub or time.time() - b.s.get("labt", 0) > 3600: b.say("Rasmni story qilish uchun avval 🧪 <b>Sinov</b> ni bosing, keyin rasmni qayta yuboring.", reply_markup=MENU); return
        doc = m.get("document") or {}; f = m["photo"][-1] if m.get("photo") else doc if doc.get("mime_type", "").startswith("image/") else None
        if not f: b.say("Hozircha faqat rasm qabul qilaman. Iltimos, rasm yuboring."); return
        if f.get("file_size", 0) > 19_000_000: b.say("⚠️ Rasm juda katta. Uni fayl qilib emas, oddiy rasm qilib yuboring."); return
        try: path = b.put(download(f["file_id"]))
        except Exception as e: poster.log(f"XATO: rasm: {type(e).__name__}"); b.say("⚠️ Bu rasmni ocholmadim. Fayl qilib emas, oddiy rasm qilib qayta yuboring."); return
        c, kb = b.labview("yangi"); r = call("sendPhoto", chat_id=owner(), photo=b.url(path), caption=c, parse_mode="HTML", reply_markup=kb)
        x = b.s.setdefault("lab", {}); x[str(r["message_id"])] = path; b.s["labt"] = time.time()
        for k in list(x)[:-20]: x.pop(k)
    def labview(b, st, d={}):
        B = lambda t, k: {"text": t, "callback_data": "lab:" + k}; link = d.get("link")
        t, rows = {"yangi": ("Story shunday ko'rinadi. Hali chiqmagan.\n\n📲 bosilsa, Instagramga <b>hozir</b> chiqadi, hamma ko'radi.", [[B("📲 Instagramga chiqarish", "go")], [B("❌ Bekor qilish", "no")]]),
                   "ket": ("⏳ Instagramga yuborildi, 1–5 daqiqa kuting. Natijasini shu yerga yozaman.", []),
                   "joylandi": ("🎉 Instagramga chiqdi!" + (DEL if link else ""), [[{"text": "🗑 O'chirish", "url": link}]] if link else []),
                   "xato": ("⚠️ Chiqmadi. Sababi: " + d.get("why", "").replace("<", "")[:300] + "\n\nQayta urinish uchun rasmni yana yuboring.", []),
                   "bekor": ("❌ Bekor qilindi, Instagramga chiqmadi.", []),
                   "noaniq": ("❓ Chiqqan-chiqmagani noma'lum. Instagramni tekshiring.", [])}[st]
        return "🧪 <b>Sinov</b>\n\n" + t, {"inline_keyboard": rows}
    def labdraw(b, mid, st, d={}):
        c, kb = b.labview(st, d)
        try: call("editMessageCaption", chat_id=owner(), message_id=mid, caption=c, parse_mode="HTML", reply_markup=kb)
        except RuntimeError as e:
            if "not modified" not in str(e): raise
    def labpress(b, k, mid):
        """Bitta yuborilgan rasm ko'pi bilan bir marta chiqadi."""
        key = f"sinov-{mid}"
        if key in b.done: b.labstate(key); return ""
        path = b.s.get("lab", {}).pop(str(mid), None)
        if not path:
            call("editMessageReplyMarkup", chat_id=owner(), message_id=mid, reply_markup={"inline_keyboard": []}); return "Bu eski rasm. Qaytadan 🧪 Sinov ni bosib, rasm yuboring."
        if k != "go" or not b.pub: b.labdraw(mid, "bekor"); return ""
        try: b.labdraw(mid, "ket")
        except RuntimeError as e: poster.log(f"XATO: {e}")
        try: b.pub(key, path)
        except Exception as e:
            poster.log(f"XATO: {e}")
            if key not in b.done: b.labdraw(mid, "xato", {"why": str(e)}); return ""
        b.labstate(key); return ""
    def labstate(b, key):
        d = b.done[key]; b.labdraw(int(key[6:]), {"yuborildi": "ket"}.get(d["state"], d["state"]), d)
    def newkey(b, m):
        """Egasi yuborgan yangi Buffer kaliti: xabarni o'chiradi, tekshiradi, saqlaydi."""
        try: call("deleteMessage", chat_id=owner(), message_id=m["message_id"])
        except RuntimeError: b.say("⚠️ Kalit yozilgan xabarni o'zingiz o'chirib tashlang.")
        old = os.environ.get("BUFFER_KEY", ""); os.environ["BUFFER_KEY"] = m["text"].strip()
        try: b.probe()
        except Exception as e:
            os.environ["BUFFER_KEY"] = old; b.say("⚠️ Bu kalit ishlamadi, eskisi qoldi. Sababi: " + str(e).replace("<", "")); return
        with open(os.open(KEYFILE + ".n", os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600), "w") as f: f.write(os.environ["BUFFER_KEY"])
        os.replace(KEYFILE + ".n", KEYFILE); b.keycare()
    def keycare(b):
        """Buffer kaliti: almashganini sezadi, muddatini eslatadi, kuniga bir marta ishlashini tekshiradi."""
        key = os.environ.get("BUFFER_KEY", "").strip(); s = b.s; today = now().date()
        if not key: return
        fp = hashlib.sha256(key.encode()).hexdigest()[:8]; k = s.get("key"); new = k and k["fp"] != fp
        if not k: k = s["key"] = {"fp": fp, "end": str(KEYEND)}
        if new or k.get("day") != str(today):
            try: b.probe and b.probe(); bad = ""
            except Exception as e:
                if type(e).__name__ != "Rejected": raise        # vaqtinchalik uzilish: keyingi safar qayta tekshiriladi
                bad = str(e).replace("<", "")
            if new and not bad:
                b.say("🔑 <b>Yangi kalit ishlayapti!</b>\n\nMuddatini necha kun qilib tanladingiz? Shunga qarab eslataman.", reply_markup={"inline_keyboard": [[{"text": n, "callback_data": f"key:{d}"} for n, d in (("30 kun", 30), ("60 kun", 60), ("90 kun", 90), ("1 yil", 365))]]})
                k = s["key"] = {"fp": fp, "start": str(today), "end": str(today + dt.timedelta(days=30))}
            elif bad and (k.get("day") != str(today) or k.get("bad") != fp): k["bad"] = fp; b.say("⚠️ <b>Instagram ulanishi ishlamayapti</b>, story'lar o'zi chiqmaydi.\nSababi: " + bad + "\n\nBuffer saytida Instagram ulanganini tekshiring. U joyida bo'lsa, kalitni almashtiring:" + KEYHOW)
            k["day"] = str(today)
        end = dt.date.fromisoformat(k["end"])
        if end - dt.timedelta(days=5) <= today <= end and k.get("warn") != str(today):
            b.say(f"🔑 <b>Kalitni almashtirish vaqti keldi</b>\nU {end.day}-{MON[end.month-1]}da tugaydi, keyin story'lar chiqmay qoladi." + KEYHOW); k["warn"] = str(today)
    def news(b):
        """Yangi story'lar qo'shilsa, egasiga aytadi."""
        n, last = len(b.posts), when(b.posts[-1]); old = b.s.get("total")
        if old is not None and n > old: b.say(f"📦 <b>{n - old} ta yangi story qo'shildi</b>\nEndi {last.day}-{MON[last.month-1]}gacha yetadi. Har kuni odatdagidek yuboraman.")
        b.s["total"] = n
    def step(b):
        n = b.read()
        if owner() and not quiet():
            for f in (b.keycare, b.news):
                try: f()
                except Exception as e: poster.log(f"XATO: {e}")
            end = when(b.posts[-1])
            if end - dt.timedelta(days=6) <= now() < end and b.s.get("endwarn") != b.posts[-1]["id"]:
                b.say(f"📦 Tayyor story'lar {end.day}-{MON[end.month-1]}da tugaydi. Claude'ga «keyingi 60 tani qil» deb yozing."); b.s["endwarn"] = b.posts[-1]["id"]
            if b.s.get("ver") != VER: b.upgrade()
            b.send()
        return n
    def listen(b, saved):
        """Egasi hozir botda: yana bir oz kutib, bosishlarga darrov javob beradi."""
        end = time.time() + LISTEN
        while (left := end - time.time()) > 1:
            if b.read(int(min(25, left))): saved()
