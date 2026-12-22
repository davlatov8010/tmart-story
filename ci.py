"""GitHub Actions uchun: Telegram tasdig'ini o'qiydi va tasdiqlangan postni Instagramga joylaydi."""
import json, os, sys, tempfile, time, urllib.parse
here = os.path.dirname(os.path.abspath(__file__)); h = tempfile.mkdtemp(); os.environ["TMART_HOME"] = h
import poster, tg
poster.HOME = h; S = here + "/state.json"
env = lambda n: os.environ.get(n, "").strip()
full = json.load(open(S, encoding="utf-8")) if os.path.exists(S) else {}
full.setdefault("ig", {}); full.setdefault("tg", {})
def keep():
    with open(S, "w", encoding="utf-8") as f: json.dump(full, f, ensure_ascii=False, indent=1)
posts = json.load(open(here + "/posts.json", encoding="utf-8")); rc = 0
url = lambda p: f"https://raw.githubusercontent.com/{env('GITHUB_REPOSITORY')}/{env('GITHUB_REF_NAME')}/{urllib.parse.quote(p['image'])}"
if env("TG_TOKEN"):
    try: tg.step(posts, full["tg"], full["ig"], url)
    except Exception as e: poster.log(f"XATO: {e}"); rc = 1
    keep()
ok = full["tg"].get("ok", {})
if env("IG_TOKEN"):
    os.mkdir(h + "/content")
    with open(h + "/content/posts.json", "w", encoding="utf-8") as f: json.dump([{**p, "ok": ok.get(p["id"], p.get("ok") is True)} for p in posts], f)
    poster.save("state.json", full["ig"]); before = set(full["ig"]); err = ""
    try:
        me = poster.call("GET", "me", fields="user_id,username", access_token=env("IG_TOKEN"))
        poster.save("config.json", dict(repo=env("GITHUB_REPOSITORY"), branch=env("GITHUB_REF_NAME"), token=env("IG_TOKEN"), token_time=time.time(), user_id=str(me["user_id"])))
        rc = poster.main(pull=False) or rc
    except Exception as e: err = str(e); poster.log(f"XATO: {e}"); rc = 1
    full["ig"] = poster.load("state.json"); keep()
    if env("TG_TOKEN"):
        try:
            for k in set(full["ig"]) - before:
                tg.tell(f"🎉 Instagramga joylandi: {k}" if full["ig"][k]["state"] == "joylandi" else f"⚠️ {k}: javob kelmadi. Instagramni tekshiring.")
        except Exception as e: poster.log(f"XATO: {e}")
sys.exit(rc)
