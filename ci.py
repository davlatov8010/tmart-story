"""GitHub Actions uchun: Telegram tasdig'ini o'qiydi va tasdiqlangan postni Instagramga joylaydi."""
import json, os, subprocess, sys, tempfile, time, urllib.parse
here = os.path.dirname(os.path.abspath(__file__)); h = tempfile.mkdtemp(); os.environ["TMART_HOME"] = h
import buf, poster, sana, tg
poster.HOME = h; S = here + "/state.json"
env = lambda n: os.environ.get(n, "").strip()
full = json.load(open(S, encoding="utf-8")) if os.path.exists(S) else {}
full.setdefault("ig", {}); full.setdefault("tg", {})
def keep():
    with open(S, "w", encoding="utf-8") as f: json.dump(full, f, ensure_ascii=False, indent=1)
posts = json.load(open(here + "/posts.json", encoding="utf-8")); rc = 0
url = lambda p: f"https://raw.githubusercontent.com/{env('GITHUB_REPOSITORY')}/{env('GITHUB_REF_NAME')}/{urllib.parse.quote(p)}"
def prep(jobs):
    """Almashtirilgan rasmlarga yangi sanani yozib, omborga yuklaydi (Telegram va Instagram havoladan oladi)."""
    for p, n, out in jobs: sana.draw(n["base"], out, n["id"], tg.when(p))
    g = lambda *a: subprocess.run(["git", "-C", here, "-c", "user.name=tmart-bot", "-c", "user.email=tmart-bot@users.noreply.github.com", *a], check=True, capture_output=True, timeout=60)
    g("add", *[o for _, _, o in jobs])
    if not g("diff", "--cached", "--name-only", "--", "s/x").stdout: return
    g("commit", "-qm", "Almashtirilgan rasm", "--", "s/x"); g("pull", "-q", "--rebase", "--autostash"); g("push", "-q")
bot = tg.Bot(posts, full["tg"], full["ig"], url, prep); active = 0
if env("TG_TOKEN"):
    try:
        active = bot.step()
    except Exception as e: poster.log(f"XATO: {e}"); rc = 1
    keep()
old = {k: v.get("state") for k, v in full["ig"].items()}; bad = []
if env("BUFFER_KEY"):
    bad = buf.main(bot.final(), full["ig"], keep, url, tg.when, tg.now()); rc = rc or int(bool(bad))
elif env("IG_TOKEN"):
    os.mkdir(h + "/content")
    with open(h + "/content/posts.json", "w", encoding="utf-8") as f: json.dump(bot.final(), f)
    poster.save("state.json", full["ig"])
    try:
        me = poster.call("GET", "me", fields="user_id,username", access_token=env("IG_TOKEN"))
        poster.save("config.json", dict(repo=env("GITHUB_REPOSITORY"), branch=env("GITHUB_REF_NAME"), token=env("IG_TOKEN"), token_time=time.time(), user_id=str(me["user_id"])))
        rc = poster.main(pull=False) or rc
    except Exception as e: poster.log(f"XATO: {e}"); rc = 1
    new = poster.load("state.json"); full["ig"].clear(); full["ig"].update(new); keep()
if env("LIVE") and env("BUFFER_KEY"):          # qo'lda ishga tushirilgan bitta haqiqiy sinov
    k = "sinov-" + env("GITHUB_RUN_ID"); p = bot.by.get(env("LIVE"))
    try:
        if k in full["ig"] or not p: raise RuntimeError("sinov allaqachon bo'lgan yoki rasm topilmadi")
        buf.publish(k, url(bot.img(p)), full["ig"], keep); m = {"joylandi": "🎉 Sinov story'si Instagramga chiqdi! Ko'rib, o'chirib tashlashingiz mumkin.", "xato": "⚠️ Sinov chiqmadi: "}.get(full["ig"][k]["state"], "⏳ Sinov yuborildi, Instagramni tekshiring.") + full["ig"][k].get("why", "").replace("<", "")
    except Exception as e: poster.log(f"XATO: {e}"); m = "⚠️ Sinov chiqmadi. Sababini tekshiryapman."; rc = 1
    poster.log("SINOV: " + m)
    if env("TG_TOKEN") and tg.owner(): bot.say(m)
if env("TG_TOKEN") and tg.owner():
    try:
        for k, v in full["ig"].items():
            if v.get("state") == old.get(k) or k not in bot.by: continue
            p = bot.by[k]; name = bot.src(p).get("title", k)
            bot.say({"joylandi": f"🎉 «{name}» Instagramga chiqdi!", "xato": f"⚠️ «{name}» Instagramga chiqmadi. O'zingiz qo'yib yuboring, sababini Claude'ga ayting."}.get(v["state"], f"⏳ «{name}» yuborildi, natijasini kutyapman. Instagramni ham tekshirib ko'ring."))
            if k in full["tg"]["sent"]: bot.redraw(p, full["tg"]["sent"][k])
        for k, why in bad:
            if bot.s["rem"].get(k) != "err": bot.s["rem"][k] = "err"; bot.say(f"⚠️ «{bot.src(bot.by[k]).get('title', k)}» hali chiqmadi, yana urinaman. Sababi: {why.replace('<', '')}")
    except Exception as e: poster.log(f"XATO: {e}")
    keep()
if env("TG_TOKEN") and env("TG_CHAT_ID") and env("TEST") == "true":
    try: bot.test(); active = 1; tg.LISTEN = max(tg.LISTEN, 300) if tg.LISTEN else 0
    except Exception as e: poster.log(f"XATO: {e}"); rc = 1
if env("TG_TOKEN") and env("TG_CHAT_ID") and active:
    try: bot.listen(keep)
    except Exception as e: poster.log(f"XATO: {e}")
    keep()
sys.exit(rc)
