"""GitHub Actions uchun: Telegram tasdig'ini o'qiydi va tasdiqlangan postni Instagramga joylaydi."""
import json, os, subprocess, sys, tempfile, time, urllib.parse
here = os.path.dirname(os.path.abspath(__file__)); h = tempfile.mkdtemp(); os.environ["TMART_HOME"] = h
import buf, poster, sana, tg
poster.HOME = h; S = here + "/state.json"
env = lambda n: os.environ.get(n, "").strip()
full = json.load(open(S, encoding="utf-8")) if os.path.exists(S) else {}
full.setdefault("ig", {}); full.setdefault("tg", {})
def keep():
    with open(S + ".n", "w", encoding="utf-8") as f: json.dump(full, f, ensure_ascii=False, indent=1); f.flush(); os.fsync(f.fileno())
    os.replace(S + ".n", S)          # yarim yozilgan fayl qolmasin
posts = json.load(open(here + "/posts.json", encoding="utf-8")); rc = 0
LOCAL = env("BASE_URL")       # to'liq serverda: rasm ham, holat ham shu yerda, GitHub ishlatilmaydi
url = lambda p: f"{LOCAL}/{urllib.parse.quote(p)}" if LOCAL else f"https://raw.githubusercontent.com/{env('GITHUB_REPOSITORY')}/{env('GITHUB_REF_NAME')}/{urllib.parse.quote(p)}"
def git(*a):
    return subprocess.run(["git", "-C", here, "-c", "user.name=tmart-bot", "-c", "user.email=tmart-bot@users.noreply.github.com", *a], check=True, capture_output=True, timeout=60)
def push():
    for i in range(4):
        try: git("pull", "-q", "--rebase", "--autostash"); git("push", "-q"); return
        except subprocess.CalledProcessError as e:
            if i == 3: raise RuntimeError("GitHub'ga saqlanmadi: " + e.stderr.decode(errors="replace").strip()[-150:]) from None
            time.sleep(2)
def keep_push():
    """Holatni darrov GitHub'ga yozadi. Saqlanmasa, story chiqarilmaydi: aks holda ikki marta chiqishi mumkin."""
    keep()
    if LOCAL: return
    git("add", "state.json")
    if git("diff", "--cached", "--name-only", "--", "state.json").stdout: git("commit", "-qm", "Holat", "--", "state.json")
    push()
def prep(jobs):
    """Almashtirilgan rasmlarga yangi sanani yozib, omborga yuklaydi (Telegram va Instagram havoladan oladi)."""
    for p, n, out in jobs: sana.draw(n["base"], out, n["id"], tg.when(p))
    if LOCAL: return
    git("add", *[o for _, _, o in jobs])
    if not git("diff", "--cached", "--name-only", "--", "s/x").stdout: return
    git("commit", "-qm", "Almashtirilgan rasm", "--", "s/x"); push()
bot = tg.Bot(posts, full["tg"], full["ig"], url, prep); active = 0; bot.probe = buf.channel
def put(data):
    """Egasi yuborgan rasmni 1080x1920 qiladi: nisbati boshqa bo'lsa, chetlari shu rasmning xira nusxasi bilan to'ladi."""
    import glob, io, secrets
    from PIL import Image, ImageEnhance, ImageFilter, ImageOps
    im = Image.open(io.BytesIO(data)); im.draft("RGB", (2160, 3840)); im = ImageOps.exif_transpose(im)
    if im.mode in ("RGBA", "LA", "P"): im = im.convert("RGBA"); w = Image.new("RGB", im.size, "white"); w.paste(im, mask=im.getchannel("A")); im = w
    im = im.convert("RGB"); W, H = 1080, 1920
    if abs(im.width / im.height - W / H) < .02: out = ImageOps.fit(im, (W, H), Image.LANCZOS)
    else:
        out = ImageOps.fit(im, (W // 8, H // 8)).filter(ImageFilter.GaussianBlur(6)).resize((W, H), Image.BICUBIC); out = ImageEnhance.Brightness(out).enhance(.6)
        z = ImageOps.contain(im, (W, H), Image.LANCZOS); out.paste(z, ((W - z.width) // 2, (H - z.height) // 2))
    os.makedirs(here + "/s/x", exist_ok=True)
    for f in glob.glob(here + "/s/x/m_*.jpg"):
        if time.time() - os.path.getmtime(f) > 7 * 86400: os.remove(f)
    p = f"s/x/m_{secrets.token_hex(8)}.jpg"; out.save(f"{here}/{p}", quality=92); return p
if env("BUFFER_KEY") and LOCAL: bot.put = put; bot.pub = lambda k, path: buf.publish(k, url(path), full["ig"], keep_push, 12)      # holat chiqarishdan oldin yoziladi
if env("TG_TOKEN"):
    try:
        active = bot.step()
    except Exception as e: poster.log(f"XATO: {e}"); rc = 1
    keep()
if env("SERVER"): active = 1          # serverda doim tinglaydi
old = {k: (v.get("state"), v.get("link")) for k, v in full["ig"].items()}; bad = []
if env("BUFFER_KEY"):
    bad = buf.main(bot.final(), full["ig"], keep_push, url, tg.when, tg.now()); rc = rc or int(bool(bad))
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
if env("TG_TOKEN") and tg.owner():
    try:
        for k, v in full["ig"].items():
            was = old.get(k, (None, None))
            if (v.get("state"), v.get("link")) == was: continue
            if k.startswith("sinov-") and int(k[6:]) < 10**9: bot.labstate(k)      # kattasi: GitHub'dagi eski sinov
            if k not in bot.by: continue
            p = bot.by[k]; name = bot.src(p).get("title", k)
            if v.get("state") != was[0]: bot.say({"joylandi": f"🎉 «{name}» Instagramga chiqdi!", "noaniq": f"❓ «{name}» chiqqan-chiqmagani noma'lum. Instagramni tekshiring, yo'q bo'lsa o'zingiz qo'yib yuboring.", "xato": f"⚠️ «{name}» Instagramga chiqmadi. O'zingiz qo'yib yuboring."}.get(v["state"], f"⏳ «{name}» yuborildi, natijasini kutyapman. Instagramni ham tekshirib ko'ring."))
            if k in full["tg"]["sent"]: bot.redraw(p, full["tg"]["sent"][k])
        for k, why in bad:
            if k not in full["ig"] and bot.s["rem"].get(k) != "err": bot.s["rem"][k] = "err"; bot.say(f"⚠️ «{bot.src(bot.by[k]).get('title', k)}» hali chiqmadi, yana urinaman. Sababi: {why.replace('<', '')}")
    except Exception as e: poster.log(f"XATO: {e}")
    keep()
if env("TG_TOKEN") and env("TG_CHAT_ID") and env("TEST") == "true":
    def live(path):                 # haqiqiy sinov: jadvalga tegmaydi, bir ishga tushishda bir marta
        k = "sinov-" + env("GITHUB_RUN_ID")
        if k in full["ig"]: raise RuntimeError("sinov allaqachon bo'lgan")
        buf.publish(k, url(path), full["ig"], keep_push, 60); return full["ig"][k]
    if env("LIVE") == "true" and env("BUFFER_KEY"): bot.live = live
    try: bot.test(); active = 1; tg.LISTEN = max(tg.LISTEN, 300) if tg.LISTEN else 0
    except Exception as e: poster.log(f"XATO: {e}"); rc = 1
if env("TG_TOKEN") and env("TG_CHAT_ID") and active:
    try: bot.listen(keep)
    except Exception as e: poster.log(f"XATO: {e}")
    keep()
if env("GITHUB_ACTIONS") or env("SERVER"):
    try: keep_push()
    except Exception as e: poster.log(f"XATO: {e}"); rc = 1
sys.exit(rc)
