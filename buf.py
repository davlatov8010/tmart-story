"""Buffer orqali Instagram story joylash (GraphQL API)."""
import json, os, sys, urllib.error, urllib.request
API = os.environ.get("TMART_BUF_API", "https://api.buffer.com")
def gql(q, **v):
    h = {"Content-Type": "application/json", "User-Agent": "tmart-story"}; k = os.environ.get("BUFFER_KEY", "").strip()
    if k: h["Authorization"] = "Bearer " + k
    r = urllib.request.Request(API, json.dumps({"query": q, "variables": v}).encode(), h)
    with urllib.request.urlopen(r, timeout=60) as x: d = json.load(x)
    if d.get("errors"): raise RuntimeError("Buffer: " + d["errors"][0].get("message", "")[:200])
    return d["data"]
def schema():
    """API tuzilishini logga chiqaradi (shaxsiy ma'lumotsiz)."""
    T = "name kind ofType{name kind ofType{name kind ofType{name kind}}}"
    def s(t):
        n = ""
        while t: n += t["name"] or {"NON_NULL": "!", "LIST": "[]"}.get(t["kind"], ""); t = t.get("ofType")
        return n
    for n in sys.argv[2:]:
        try: t = gql("query($n:String!){__type(name:$n){name kind fields{name args{name type{%s}} type{%s}} inputFields{name type{%s}} enumValues{name} possibleTypes{name}}}" % (T, T, T), n=n)["__type"]
        except urllib.error.HTTPError as e: print(n, "HTTP", e.code, e.read()[:200]); continue
        except Exception as e: print(n, "XATO", e); continue
        if not t: print("##", n, "yo'q"); continue
        print("##", n, t["kind"], [f"{f['name']}({','.join(a['name']+':'+s(a['type']) for a in f['args'])}):{s(f['type'])}" for f in t["fields"] or []] + [f"{f['name']}:{s(f['type'])}" for f in t["inputFields"] or []] + [e["name"] for e in t["enumValues"] or []] + [e["name"] for e in t["possibleTypes"] or []])
if __name__ == "__main__": schema()
