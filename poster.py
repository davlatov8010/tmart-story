#!/usr/bin/env python3
"""T-MART: posts.json jadvali bo'yicha Instagramga rasm joylaydi. Cron har 5 daqiqada ishga tushiradi."""
import datetime as dt, fcntl, json, os, subprocess, sys, time, urllib.error, urllib.parse, urllib.request
HOME = os.environ.get("TMART_HOME", os.path.expanduser("~/tmart"))
API = os.environ.get("TMART_API", "https://graph.instagram.com")
WAIT = float(os.environ.get("TMART_WAIT", "5"))
TZ = dt.timezone(dt.timedelta(hours=5))      # Toshkent
LATE = dt.timedelta(hours=3)                 # bundan ko'p kechiksa, joylanmaydi
p = lambda n: os.path.join(HOME, n)

def log(m): print(f"{dt.datetime.now(TZ):%Y-%m-%d %H:%M:%S} {m}", flush=True)
def load(n, d=None):
    if d is not None and not os.path.exists(p(n)): return d
    with open(p(n), encoding="utf-8") as f: return json.load(f)
def save(n, o):
    fd = os.open(p(n + ".tmp"), os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as f: json.dump(o, f, ensure_ascii=False, indent=1); f.flush(); os.fsync(f.fileno())
    os.replace(p(n + ".tmp"), p(n))

class ApiError(Exception): pass
def call(method, path, **q):
    d = urllib.parse.urlencode(q); u = f"{API}/{path}"
    r = urllib.request.Request(u, d.encode()) if method == "POST" else urllib.request.Request(u + "?" + d)
    try:
        with urllib.request.urlopen(r, timeout=60) as x: return json.load(x)
    except urllib.error.HTTPError as e:      # kalit logga tushmasin: faqat xabar matni
        try: m = json.loads(e.read())["error"]["message"]
        except Exception: m = ""
        raise ApiError(f"HTTP {e.code}: {m}") from None

def refresh(c):
    """Kalit 60 kun yashaydi; har 7 kunda yangilaymiz."""
    if time.time() - c["token_time"] < 7 * 86400: return
    try:
        r = call("GET", "refresh_access_token", grant_type="ig_refresh_token", access_token=c["token"])
        c.update(token=r["access_token"], token_time=time.time()); save("config.json", c); log("Kalit yangilandi")
    except Exception as e: log(f"DIQQAT: kalit yangilanmadi: {e}")

def publish(c, post, st):
    key, tok = post["id"], c["token"]
    url = f"https://raw.githubusercontent.com/{c['repo']}/{c['branch']}/{urllib.parse.quote(post['image'])}"
    a = dict(image_url=url, access_token=tok)
    if post.get("type") == "story": a["media_type"] = "STORIES"
    else: a["caption"] = post.get("caption", "")
    cid = call("POST", f"{c['user_id']}/media", **a)["id"]
    for _ in range(24):
        s = call("GET", cid, fields="status_code", access_token=tok).get("status_code")
        if s == "FINISHED": break
        if s in ("ERROR", "EXPIRED"): raise ApiError(f"rasm qabul qilinmadi ({s})")
        time.sleep(WAIT)
    else: raise ApiError("rasm tayyor bo'lmadi")
    # Joylashdan OLDIN yozamiz: javob yo'qolsa ham post ikki marta chiqmaydi
    st[key] = {"state": "noaniq", "t": time.time()}; save("state.json", st)
    try: mid = call("POST", f"{c['user_id']}/media_publish", creation_id=cid, access_token=tok)["id"]
    except ApiError as e:
        if str(e).startswith("HTTP 4"): st.pop(key); save("state.json", st)   # aniq rad etildi
        raise
    st[key] = {"state": "joylandi", "media": mid, "t": time.time()}; save("state.json", st); log(f"JOYLANDI: {key}")

def main(pull=True):
    lock = open(p("lock"), "w")
    try: fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError: return 0
    c, st, bad = load("config.json"), load("state.json", {}), 0
    refresh(c)
    r = subprocess.run(["git", "-C", p("content"), "pull", "-q", "--ff-only"], capture_output=True, text=True, timeout=120) if pull else None
    if r and r.returncode: log(f"DIQQAT: GitHub'dan olinmadi: {r.stderr.strip()[:200]}")
    now = dt.datetime.now(TZ)
    for post in load("content/posts.json"):
        try:
            key = post["id"]; when = dt.datetime.strptime(post["time"], "%Y-%m-%d %H:%M").replace(tzinfo=TZ)
            if key in st or post.get("ok") is not True or not when <= now < when + LATE: continue
            publish(c, post, st)
        except Exception as e: bad = 1; log(f"XATO: {post.get('id')}: {e}")
    return bad

def setup():
    import getpass
    repo = input("GitHub ombori (nom/ombor): ").strip(); tok = getpass.getpass("Instagram kaliti (yozganda ko'rinmaydi): ").strip()
    me = call("GET", "me", fields="user_id,username", access_token=tok)
    if input(f"Sahifa: @{me['username']}. To'g'rimi? (ha/yo'q): ").strip().lower() != "ha": sys.exit("Bekor qilindi")
    save("config.json", dict(repo=repo, branch="main", token=tok, token_time=time.time(), user_id=str(me["user_id"]), username=me["username"]))
    print("Saqlandi.")
if __name__ == "__main__": sys.exit(setup() if "setup" in sys.argv else main())
