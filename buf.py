"""Buffer orqali Instagram story joylash (GraphQL API). Kalit: BUFFER_KEY."""
import json, os, sys, time, urllib.error, urllib.request
import poster
API = os.environ.get("TMART_BUF_API", "https://api.buffer.com")
WAIT = float(os.environ.get("TMART_WAIT", "5"))
class Rejected(Exception): pass          # Buffer aniq rad etdi: post yaratilmagan
CREATE = """mutation($i:CreatePostInput!){createPost(input:$i){__typename ... on PostActionSuccess{post{id status error{message}}} ... on MutationError{message}}}"""
STATUS = """query($i:PostInput!){post(input:$i){id status schedulingType dueAt notificationStatus error{message}}}"""
def on(): return bool(os.environ.get("BUFFER_KEY", "").strip())
def gql(q, **v):
    h = {"Content-Type": "application/json", "User-Agent": "tmart-story", "Authorization": "Bearer " + os.environ.get("BUFFER_KEY", "").strip()}
    try:
        with urllib.request.urlopen(urllib.request.Request(API, json.dumps({"query": q, "variables": v}).encode(), h), timeout=60) as x: d = json.load(x)
    except urllib.error.HTTPError as e:
        try: m = json.loads(e.read())["errors"][0]["message"][:200]
        except Exception: m = ""
        raise (Rejected if 400 <= e.code < 500 else RuntimeError)(f"Buffer: HTTP {e.code} {m}") from None
    if d.get("errors"): raise RuntimeError("Buffer: " + d["errors"][0].get("message", "")[:200])
    return d["data"]
def channel():
    """Ulangan yagona Instagram kanali."""
    c = [c for o in gql("{account{organizations{id}}}")["account"]["organizations"]
         for c in gql("query($i:ChannelsInput!){channels(input:$i){id service type isDisconnected isLocked}}", i={"organizationId": o["id"]})["channels"] if c["service"] == "instagram"]
    if len(c) != 1: raise Rejected(f"Buffer'da {len(c)} ta Instagram bor, 1 ta bo'lishi kerak")
    if c[0]["isDisconnected"] or c[0]["isLocked"]: raise Rejected("Buffer'da Instagram uzilgan, qayta ulang")
    return c[0]
def story(cid, url):
    return dict(channelId=cid, schedulingType="automatic", mode="shareNow", needsApproval=False, text="", assets=[{"image": {"url": url}}],
                metadata={"instagram": {"type": "story", "shouldShareToFeed": True}})
def check(st, k, save, tries=1):
    """Yuborilgan story chiqqanini tekshiradi."""
    for i in range(tries):
        p = gql(STATUS, i={"id": st[k]["post"]})["post"]
        if p["status"] == "sent": st[k]["state"] = "joylandi"; save(); poster.log(f"JOYLANDI: {k}"); return
        if p["status"] == "error": st[k].update(state="xato", why=((p.get("error") or {}).get("message") or "")[:300]); save(); poster.log(f"XATO: {k}: {st[k]['why']}"); return
        if i < tries - 1: time.sleep(WAIT)
        else: poster.log(f"KUTILMOQDA: {k}: {p['status']} usul={p.get('schedulingType')} vaqti={p.get('dueAt')} eslatma={p.get('notificationStatus')}")
def publish(key, url, st, save):
    cid = channel()["id"]
    st[key] = {"state": "noaniq", "t": time.time()}; save()      # oldin yozamiz: javob yo'qolsa ham ikki marta chiqmaydi
    try:
        r = gql(CREATE, i=story(cid, url))["createPost"]
        if "post" not in r: raise Rejected(f"Buffer: {r.get('message', r['__typename'])}"[:300])
    except Rejected: st.pop(key); save(); raise
    st[key] = {"state": "yuborildi", "post": r["post"]["id"], "t": time.time()}; save(); check(st, key, save, 24)
def main(posts, st, save, url, when, now):
    """posts: tasdiq hisobga olingan ro'yxat. Xatolar ro'yxatini qaytaradi."""
    bad = []
    for k in [k for k, v in st.items() if v.get("state") == "yuborildi"]:
        try: check(st, k, save)
        except Exception as e: poster.log(f"XATO: {k}: {e}")
    for p in posts:
        if p["id"] in st or p.get("ok") is not True or not when(p) <= now < when(p) + poster.LATE: continue
        try: publish(p["id"], url(p["image"]), st, save)
        except Exception as e: poster.log(f"XATO: {p['id']}: {e}"); bad.append((p["id"], str(e)))
    return bad
def probe():
    """Hech narsa joylamasdan: so'rov shakli va (kalit bo'lsa) kanalni tekshiradi."""
    T = 'query{__type(name:"ImageAssetInput"){inputFields(includeDeprecated:true){name type{name kind}}}}'
    print("RASM", [f["name"] for f in gql(T)["__type"]["inputFields"]]) if not on() else None
    for n, q, i in (("STORY", CREATE, story("tekshiruv", "https://example.com/a.jpg")), ("HOLAT", STATUS, {"id": "tekshiruv"})):
        if n == "STORY" and on(): continue       # kalit bilan haqiqiy so'rov yubormaymiz
        try: print(n, gql(q, i=i))
        except Exception as e: print(n, type(e).__name__, e)
    if on():
        c = channel(); print("KANAL", c["service"], c["type"], "ulangan")
if __name__ == "__main__": probe()
