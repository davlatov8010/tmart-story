import os as _o;_o.environ["TMART_QUIET"]="0"
import datetime as dt,http.server,json,os,shutil,subprocess,sys,tempfile,threading
R="/home/user/tmart-story";ig=[];tgc=[];upd=[];late=[];mid=[100];made=[];BUF={"create":{"__typename":"PostActionSuccess","post":{"id":"p1"}},"status":"sent"}
class H(http.server.BaseHTTPRequestHandler):
    def log_message(s,*a):pass
    def out(s,o,c=200): s.send_response(c);s.end_headers();s.wfile.write(json.dumps(o).encode())
    def do_GET(s):
        if "/file/bot" in s.path: s.send_response(200);s.end_headers();s.wfile.write(FILE[0]);return
        s.out({"user_id":"5"} if s.path.startswith("/me") else {"status_code":"FINISHED"})
    def do_POST(s):
        b=s.rfile.read(int(s.headers["Content-Length"]))
        if s.path=="/gql":
            a=json.loads(b);q=a["query"]
            if "createPost" in q: made.append(a["variables"]["i"]);
            if "createPost" in q and BUF.get("boom"): return s.out({"errors":[{"message":"ichki"}]})
            if "createPost" in q: return s.out({"data":{"createPost":BUF["create"]}})
            if "organizations" in q and BUF.get("dead"): s.send_response(401);s.end_headers();s.wfile.write(b'{"errors":[{"message":"Access token is not valid"}]}');return
            if "organizations" in q: return s.out({"data":{"account":{"organizations":[{"id":"o"}]}}})
            if "channels" in q: return s.out({"data":{"channels":[{"id":"ch","service":"instagram","type":"business","isDisconnected":False,"isLocked":False},{"id":"x","service":"threads","type":"p","isDisconnected":False,"isLocked":False}]}})
            return s.out({"data":{"post":{"id":"p1","status":BUF["status"],"externalLink":BUF.get("link","https://ig/s/1") if BUF["status"]=="sent" else None,"error":{"message":"E"} if BUF["status"]=="error" else None}}})
        if "/bot" in s.path:
            m=s.path.split("/")[-1];a=json.loads(b);tgc.append((m,a))
            if m=="getUpdates":
                if a["timeout"] and late: upd.append(late.pop(0))
                return s.out({"ok":True,"result":[u for u in upd if u["update_id"]>=a["offset"]]})
            if m=="answerCallbackQuery": return s.out({"description":"query is too old"},400)
            if m=="getFile": return s.out({"ok":True,"result":{"file_path":"photos/1.jpg"}})
            mid[0]+=1;return s.out({"ok":True,"result":{"message_id":mid[0]}})
        ig.append((s.path,b.decode()));s.out({"id":"7"})
sv=http.server.ThreadingHTTPServer(("127.0.0.1",0),H);threading.Thread(target=sv.serve_forever,daemon=True).start();B=f"http://127.0.0.1:{sv.server_port}"
d=tempfile.mkdtemp()+"/r";os.mkdir(d);[shutil.copy(f"{R}/{f}",d) for f in("ci.py","tg.py","poster.py","sana.py","buf.py","dates.json")];shutil.copytree(R+"/fonts",d+"/fonts");os.mkdir(d+"/img")
from PIL import Image
for i in "OAEBCZF": Image.new("RGB",(1080,1920),"#444").save(f"{d}/img/{i}.jpg")
c=json.load(open(d+"/dates.json"));c["Z"]=c["C"]=c["B"]=c["2026-12-26a"];json.dump(c,open(d+"/dates.json","w"))
t=lambda m:(dt.datetime.now(dt.timezone(dt.timedelta(hours=5)))+dt.timedelta(minutes=m)).strftime("%Y-%m-%d %H:%M")
json.dump([dict(id=i,time=t(m),image=f"s/{i}.jpg",base=f"img/{i}.jpg",title="T"+i,type="story",ok=False,**x) for i,m,x in (("O",-300,{}),("A",-2,{}),("E",30,{}),("B",120,{}),("C",5000,{}),("Z",6000,{}),("F",7000,{"fixed":True}))],open(d+"/posts.json","w"))
g=lambda *a,c=d:subprocess.run(["git","-c","user.name=t","-c","user.email=t@t",*a],cwd=c,check=True,capture_output=True,text=True).stdout
g("init","-q","-b","main");g("init","-q","--bare",d+".git");g("add",".");g("commit","-qm","x");g("remote","add","origin",d+".git");g("push","-qu","origin","main")
def run(chat="42",tok="SECRET",listen="0"):
    ig.clear();tgc.clear();r=subprocess.run([sys.executable,d+"/ci.py"],cwd=d,env={**os.environ,"IG_TOKEN":tok,"TG_TOKEN":"TSECRET","TG_CHAT_ID":chat,"TMART_API":B,"TMART_TG_API":B,"TMART_BUF_API":B+"/gql","TMART_WAIT":"0","TMART_LISTEN":listen,"GITHUB_REPOSITORY":"a/b","GITHUB_REF_NAME":"main"},capture_output=True,text=True)
    assert r.returncode==0 and "XATO" not in r.stdout and "SECRET" not in r.stdout+r.stderr+open(d+"/state.json").read(),r.stdout+r.stderr
    return [m for m,_ in tgc]
st=lambda:json.load(open(d+"/state.json"))["tg"]
N=[1]
def U(**k): N[0]+=1;return dict(update_id=N[0],**k)
def btn(data,who=42,m=9): return U(callback_query={"id":"q","from":{"id":who},"data":data,"message":{"message_id":m}})
def msg(x,who=42): return U(message={"chat":{"id":who,"type":"private"},"from":{"id":who},"text":x})
T=lambda m:[a for n,a in tgc if n==m]
upd.append(msg("/start"));m=run("");assert m==["getUpdates","sendMessage"];print("ok: sozlashda /start raqamni aytadi")
m=run(tok="");assert m.count("sendPhoto")==3 and m.count("setMyCommands")==1 and "10:00" not in T("sendPhoto")[0]["caption"];assert "<b>TA</b>" in T("sendPhoto")[0]["caption"];print("ok: 3 rasm yangi ko'rinishda, menyu bir marta")
m=run(tok="");assert "sendPhoto" not in m and "setMyCommands" not in m and "sendMessage" not in m;print("ok: hech narsa takrorlanmaydi")
upd.append(btn("ok:A",666));upd.append(msg("📅 Reja",666));m=run();assert not ig and "sendMessage" not in m;print("ok: begona odam hech narsa qila olmaydi")
upd+=[btn("sw:B")];run(tok="");s=st();assert s["swap"]=={"B":"Z","Z":"B"};e=T("editMessageMedia")[0];assert e["media"]["media"].endswith("/s/x/B_Z.jpg") and "s/x/B_Z.jpg" in g("ls-tree","-r","--name-only","main",c=d+".git") and "s/x/Z_B.jpg" in g("ls-files") and "TZ" in e["media"]["caption"];print("ok: boshqasini ber -> Z, sana bog'langan F tegilmaydi")
upd+=[btn("sw:B")];run(tok="");assert st()["swap"]["B"]=="C";upd+=[btn("sw:B")];run(tok="");assert st()["swap"]["B"]=="C" and any("qolmadi" in a["text"] for a in T("sendMessage"));vals={**{k:k for k in"OAEBCZF"},**st()["swap"]};assert sorted(vals.values())==sorted("OAEBCZF");print("ok: zaxira tugasa aytadi, hech bir rasm yo'qolmaydi/ikkilanmaydi")
upd+=[btn("ok:A")];run(tok="");assert any("Vaqti keldi" in a["text"] for a in T("sendMessage")) and not ig;upd+=[btn("did:A")];run(tok="");assert st()["did"]=={"A":True};run();assert not ig;print("ok: Instagramsiz eslatadi; 'Qo'ydim' dan keyin ulansa ham ikki marta chiqmaydi")
j=json.load(open(d+"/state.json"));j["tg"]["did"]={};j["tg"]["swap"]["A"]="Z";json.dump(j,open(d+"/state.json","w"));run();assert len(ig)==2 and "x%2FA_Z.jpg" in ig[0][1] and any("chiqdi" in a["text"] for a in T("sendMessage"));run();assert not ig;print("ok: almashtirilgan rasm Instagramga bir marta chiqadi")
j=json.load(open(d+"/state.json"));j["tg"]["rem"]={};json.dump(j,open(d+"/state.json","w"));run(tok="");assert sum("hali tanlamadingiz" in a["text"] for a in T("sendMessage"))==1;run(tok="");assert not T("sendMessage");print("ok: 1 soat qolganda bir marta eslatadi")
upd+=[btn("ok:eski-v2")];run(tok="");assert any("eski rasm" in a["text"] for a in T("sendMessage"));print("ok: eski rasm tugmasi tushuntiriladi")
upd+=[msg("📅 Reja")];late.append(msg("/start"));late.append(btn("no:B"));run(tok="",listen="3");x=[a["text"] for a in T("sendMessage")];assert "7 kunlik" in x[0] and "ulanmagan" in x[0] and "qanday ishlaydi" in x[1] and "B" not in st()["ok"];print("ok: menyu ishlaydi, keyingi bosishlarga darrov javob");print(x[0]);print(x[1])

os.environ["TEST"]="true";b4=st();run(tok="");os.environ["TEST"]="";x=T("sendPhoto");assert len(x)==1 and "Sinov" in x[0]["caption"];upd+=[btn("test:ok")];run(tok="");x=T("editMessageCaption")[0];assert [b["text"] for r in x["reply_markup"]["inline_keyboard"] for b in r]==["🗑 O'chirish"];assert not T("editMessageMedia");upd+=[btn("test:sw")];run(tok="");assert "sinov_" in T("editMessageMedia")[0]["media"]["media"] and "sinov_" in g("ls-tree","-r","--name-only","main",c=d+".git")
for _ in range(6): upd+=[btn("test:sw")]
run(tok="");a=st();assert all(a[k]==b4[k] for k in("ok","did","swap","sent"));print("ok: sinov jadvalga tegmaydi")

os.environ["BUFFER_KEY"]="BSECRET"
K=lambda a:[b["text"]+("*" if "url" in b else "") for r in a["reply_markup"]["inline_keyboard"] for b in r]
def setst(ig0,ok,did={}):
    j=json.load(open(d+"/state.json"));j["ig"]=ig0;j["tg"].update(ok=ok,did=did,swap={},rem={});json.dump(j,open(d+"/state.json","w"));made.clear()
IG=lambda:json.load(open(d+"/state.json"))["ig"]
def runb(fail=0):
    ig.clear();tgc.clear();r=subprocess.run([sys.executable,d+"/ci.py"],cwd=d,env={**os.environ,"IG_TOKEN":"","TG_TOKEN":"TSECRET","TG_CHAT_ID":"42","TMART_TG_API":B,"TMART_BUF_API":B+"/gql","TMART_WAIT":"0","TMART_LISTEN":"0","GITHUB_REPOSITORY":"a/b","GITHUB_REF_NAME":"main"},capture_output=True,text=True)
    assert r.returncode==fail and "SECRET" not in r.stdout+r.stderr and "Traceback" not in r.stderr,r.stdout+r.stderr
setst({},{});runb();assert not made;print("ok: Buffer: tasdiqsiz hech narsa chiqmaydi")
setst({},{"A":True,"B":True});runb();assert len(made)==1 and made[0]["channelId"]=="ch" and made[0]["metadata"]["instagram"]["type"]=="story" and made[0]["mode"]=="shareNow" and made[0]["assets"][0]["image"]["url"].endswith("/s/A.jpg") and IG()["A"]["state"]=="joylandi" and any("chiqdi" in a["text"] for a in T("sendMessage"));runb();assert len(made)==1;print("ok: Buffer: A bir marta chiqadi, B vaqtini kutadi")
BUF["status"]="sending";setst({},{"A":True});runb();assert IG()["A"]["state"]=="yuborildi";BUF["status"]="sent";runb();assert len(made)==1 and IG()["A"]["state"]=="joylandi";print("ok: Buffer: kechiksa keyingi safar natijasini oladi, qayta yubormaydi")
BUF["status"]="error";setst({},{"A":True});runb();assert IG()["A"]["state"]=="xato" and any("chiqmadi" in a["text"] for a in T("sendMessage"));runb();assert len(made)==1;print("ok: Buffer: xato bo'lsa sizga aytadi")
BUF["create"]={"__typename":"LimitReachedError","message":"limit"};setst({},{"A":True});runb(1);assert "A" not in IG() and sum("yana urinaman" in a["text"] for a in T("sendMessage"))==1;runb(1);assert len(made)==2 and not T("sendMessage");print("ok: Buffer: rad etsa qayta urinadi, xabarni bir marta yozadi")

BUF["create"]={"__typename":"PostActionSuccess","post":{"id":"p1"}};BUF["status"]="sent";setst({},{});os.environ.update(LIVE="true",TEST="true",GITHUB_RUN_ID="77")
def runl(*u):
    late[:]=list(u);ig.clear();tgc.clear();r=subprocess.run([sys.executable,d+"/ci.py"],cwd=d,env={**os.environ,"IG_TOKEN":"","TG_TOKEN":"TSECRET","TG_CHAT_ID":"42","TMART_TG_API":B,"TMART_BUF_API":B+"/gql","TMART_WAIT":"0","TMART_LISTEN":"3","GITHUB_REPOSITORY":"a/b","GITHUB_REF_NAME":"main"},capture_output=True,text=True);assert r.returncode==0 and "XATO" not in r.stdout and "SECRET" not in r.stdout+r.stderr,r.stdout+r.stderr
import re as _re
_c=_re.sub(r"max\(tg.LISTEN, 300\)","tg.LISTEN",open(d+"/ci.py").read());open(d+"/ci.py","w").write(_c)
runl();assert not made
runl(btn("test:ok",666));assert not made
runl(btn("test:sw"),btn("test:ok"),btn("test:ok"));assert len(made)==1 and "sinov_" in made[0]["assets"][0]["image"]["url"] and IG()["sinov-77"]["state"]=="joylandi" and any("url" in b for a in T("editMessageCaption") for r in a["reply_markup"]["inline_keyboard"] for b in r)
os.environ.update(LIVE="",TEST="");runb();assert len(made)==1;print("ok: haqiqiy sinov faqat egasi bosganda, bir marta, tanlangan rasm bilan chiqadi")

j=json.load(open(d+"/state.json"));j["tg"]["sent"]={"A":501,"E":502,"B":503};json.dump(j,open(d+"/state.json","w"))
setst({},{});N0=len(made);upd+=[btn("ok:B",m=503)];runb();assert K(T("editMessageCaption")[0])==["🗑 O'chirish"];upd+=[btn("no:B",m=503)];runb();assert K(T("editMessageCaption")[0])==["✅ Qo'yamiz","🔄 Almashtirish"] and "B" not in st()["ok"] and not made
upd+=[btn("ok:A",m=501)];runb();x=[a for a in T("editMessageCaption") if a["message_id"]==501][-1];assert K(x)==["🗑 O'chirish*"] and x["reply_markup"]["inline_keyboard"][0][0]["url"]=="https://ig/s/1" and len(made)==1;print("ok: qo'yilmagan: 2 tugma; qo'yilgan: faqat o'chirish; chiqqan: story havolasi")

setst({},{"A":True})
c2=d+"-2";g("clone","-q","-b","main",d+".git",c2);open(c2+"/README","w").write("x");g("add",".",c=c2);g("commit","-qm","boshqa",c=c2);g("push","-q",c=c2)
runb();r=json.loads(g("show","main:state.json",c=d+".git"));assert r["ig"]["A"]["state"]=="joylandi" and len(made)==1
setst({},{"A":True});os.rename(d+".git",d+".x");runb(1);assert not made and "A" not in IG();os.rename(d+".x",d+".git");runb();assert len(made)==1;print("ok: holat chiqishdan oldin GitHub'ga yoziladi; yozilmasa story chiqmaydi")

BUF["boom"]=1;setst({},{"A":True});runb(1);m=[a["text"] for a in T("sendMessage")];assert IG()["A"]["state"]=="noaniq" and any("noma'lum" in x for x in m) and not any("yana urinaman" in x for x in m);runb();assert len(made)==1;BUF["boom"]=0;print("ok: javob noaniq bo'lsa to'g'ri aytadi, qayta yubormaydi")
BUF["link"]=None;setst({},{"A":True});runb();assert IG()["A"]["state"]=="joylandi";BUF["link"]="https://ig/s/2";runb();assert not T("sendMessage") and K(T("editMessageCaption")[-1])==["🗑 O'chirish*"] and len(made)==1;print("ok: havola kechiksa, o'chirish tugmasi keyin paydo bo'ladi")
setst({},{});os.environ.update(TEST="true",LIVE="");runl(btn("test:sw"),btn("test:ok"));assert K(T("editMessageCaption")[-1])==["🗑 O'chirish"] and not made;os.environ["TEST"]="";print("ok: oddiy sinovda almashtirishdan keyin ham Qo'yamiz ishlaydi")
import datetime as dt
P=json.load(open(d+"/posts.json"));j=json.load(open(d+"/state.json"));j["tg"].pop("endwarn",None);json.dump(j,open(d+"/state.json","w"));P2=[dict(p) for p in P];P2[-1]["time"]=(dt.datetime.now(dt.timezone(dt.timedelta(hours=5)))+dt.timedelta(days=3)).strftime("%Y-%m-%d %H:%M");json.dump(P2,open(d+"/posts.json","w"))
runb();assert sum("tugaydi. Claude" in a["text"] for a in T("sendMessage"))==1;runb();assert not any("tugaydi. Claude" in a["text"] for a in T("sendMessage"));print("ok: story'lar tugashidan oldin bir marta eslatadi")

S=lambda:json.load(open(d+"/state.json"))
def kset(**k): j=S();j["tg"]["key"].update(k);json.dump(j,open(d+"/state.json","w"))
M=lambda x:[a for a in T("sendMessage") if x in a["text"]]
day=lambda n:str((dt.datetime.now(dt.timezone(dt.timedelta(hours=5)))+dt.timedelta(days=n)).date())
setst({},{});runb();kset(end=day(6));runb();assert not M("almashtirish vaqti");kset(end=day(5));runb();assert len(M("almashtirish vaqti"))==1;runb();assert not M("almashtirish vaqti");print("ok: kalit tugashidan 5 kun oldin kuniga bir marta eslatadi")
os.environ["BUFFER_KEY"]="BSECRET2";runb();assert len(M("Yangi kalit ishlayapti"))==1 and S()["tg"]["key"]["end"]==day(30);runb();assert not M("Yangi kalit");upd+=[btn("key:90",m=700)];runb();assert S()["tg"]["key"]["end"]==day(90) and T("editMessageText") and not M("almashtirish");print("ok: yangi kalitni o'zi sezadi, muddatini tugmadan oladi")
BUF["dead"]=1;kset(day="");runb();assert len(M("ulanishi ishlamayapti"))==1;runb();assert not M("ulanishi");os.environ["BUFFER_KEY"]="BSECRET3";runb();assert len(M("ulanishi ishlamayapti"))==1 and not M("Yangi kalit");runb();assert not M("ulanishi");BUF["dead"]=0;runb();assert len(M("Yangi kalit ishlayapti"))==1;print("ok: kalit o'lsa kuniga bir marta aytadi; noto'g'ri kalit tuzatilgach tan oladi")
P=json.load(open(d+"/posts.json"));P.append({**P[-1],"id":"YANGI"});json.dump(P,open(d+"/posts.json","w"));runb();assert len(M("1 ta yangi story"))==1;runb();assert not M("yangi story");print("ok: yangi story qo'shilsa bir marta aytadi")

_h=dt.datetime.now(dt.timezone(dt.timedelta(hours=5))).hour;night=not 8<=_h<23
os.environ["TMART_QUIET"]="1";c=open(d+"/tg.py").read();assert c.count("now().hour")==1;open(d+"/tg.py","w").write(c.replace("now().hour","3"));kset(day="",end=day(2));setst({},{});j=S();j["tg"]["sent"]={"B":503};json.dump(j,open(d+"/state.json","w"));upd+=[btn("ok:B",m=503)];runb();assert not T("sendMessage") and not T("sendPhoto") and S()["tg"]["ok"]=={"B":True} and K(T("editMessageCaption")[0])==["🗑 O'chirish"]
open(d+"/tg.py","w").write(c.replace("now().hour","10"));runb();assert T("sendPhoto") and M("almashtirish vaqti");print("ok: tunda bosishga javob beradi, lekin o'zi xabar yozmaydi; ertalab yuboradi")

import shutil
L=d+"-oracle";shutil.copytree(d,L,ignore=shutil.ignore_patterns(".git"));os.makedirs(L+"/server/oracle",exist_ok=True);[shutil.copy("/home/user/tmart-story/server/oracle/"+f,L+"/server/oracle/") for f in ("loop.sh","sozla.py")]
def km(t): u=msg(t);u["message"]["message_id"]=9;return u
KF=L+"-key";open(KF,"w").write("BSECRET3");LS=lambda:json.load(open(L+"/state.json"))
XM=[0]
def orc():
    ig.clear();tgc.clear();r=subprocess.run(["bash",L+"/server/oracle/loop.sh"],env={"PATH":os.environ["PATH"],"HOME":L,"KEYFILE":KF,"ONCE":"1","BASE_URL":"https://srv.test","TG_TOKEN":"TSECRET","TG_CHAT_ID":"42","TMART_TG_API":B,"TMART_BUF_API":B+"/gql","TMART_WAIT":"0","TMART_LISTEN":"3","TMART_QUIET":"0"},capture_output=True,text=True);assert "SECRET" not in r.stdout+r.stderr and "Traceback" not in r.stderr and (XM[0] or "XATO" not in r.stdout),r.stdout+r.stderr
j=LS();j["ig"]={};j["tg"].update(ok={"A":True},did={},swap={},rem={},sent={"A":501,"B":503},seen={});json.dump(j,open(L+"/state.json","w"));made.clear();late.clear();orc();assert len(made)==1 and made[0]["assets"][0]["image"]["url"].startswith("https://srv.test/s/") and LS()["ig"]["A"]["state"]=="joylandi"
late[:]=[btn("sw:B",m=503)];orc();sw=LS()["tg"]["swap"];assert "B" in sw and os.path.exists(L+"/s/x/B_"+sw["B"]+".jpg") and any(a["media"]["media"].startswith("https://srv.test/s/x/") for a in T("editMessageMedia")) and len(made)==1;print("ok: Oracle: GitHub'siz chiqaradi, almashtiradi, holatni serverda saqlaydi")
late[:]=[km("YANGIKALIT_abcdefghijklmnopqrstuvwxyz1")];orc();assert open(KF).read().startswith("YANGIKALIT") and oct(os.stat(KF).st_mode)[-3:]=="600" and T("deleteMessage") and M("Yangi kalit ishlayapti");BUF["dead"]=1;late[:]=[km("XATOKALIT_abcdefghijklmnopqrstuvwxyz1")];orc();assert open(KF).read().startswith("YANGIKALIT") and M("ishlamadi");BUF["dead"]=0;print("ok: Oracle: yangi kalitni botdan oladi, xabarni o'chiradi, xatosini saqlamaydi")

# 🧪 Sinov rejimi: egasi rasm yuboradi, tasdiqlasa story bo'ladi
import io
def pic(w,h,f="JPEG",c=(200,30,30)): x=io.BytesIO();Image.new("RGB",(w,h),c).save(x,f);return x.getvalue()
FILE=[pic(1280,960)]
def ph(who=42,**k): u=msg("",who);del u["message"]["text"];u["message"].update(k or {"photo":[{"file_id":"a"},{"file_id":"b","file_size":9}]});return u
BUF.update(create={"__typename":"PostActionSuccess","post":{"id":"p1"}},status="sent",link="https://ig/s/9",dead=0,boom=0)
j=LS();j["ig"]={};j["tg"].update(ok={"B":True},did={},swap={},rem={},sent={"A":501,"B":503},seen={});json.dump(j,open(L+"/state.json","w"));open(KF,"w").write("BSECRET3")
SV=lambda:{k:LS()["tg"][k] for k in("ok","did","swap","sent")};LIG=lambda:LS()["ig"];cap=lambda:[a["caption"] for a in T("editMessageCaption")];last=lambda:int(list(LS()["tg"]["lab"])[-1])
def go(*u):
    late[:]=list(u);orc()
    while late: orc()
PH=lambda:[a for a in T("sendPhoto") if "Sinov" in a["caption"]]
made.clear();go();b4=SV();go(ph());assert not PH() and M("avval 🧪");print("ok: sinov: rejimsiz yuborilgan rasm chiqmaydi")
go(msg("🧪 Sinov"));r=M("Sinov rejimi");assert len(r)==1 and "✅ Instagram ulangan" in r[0]["text"] and "rasm yuboring" in r[0]["text"] and "🧪 Sinov" in str(r[0]["reply_markup"])
go(ph(666));assert not PH();go(ph());p=PH()[0];assert K(p)==["📲 Instagramga chiqarish","❌ Bekor qilish"];im=Image.open(L+p["photo"].replace("https://srv.test",""));assert im.size==(1080,1920) and im.getpixel((540,960))[0]>180 and im.getpixel((540,100))[0]<150 and not made and SV()==b4;print("ok: sinov: rasm story o'lchamida qaytadi, tasdiqsiz chiqmaydi, begonaniki olinmaydi")
m1=last();go(btn("lab:go",666,m=m1));assert not made;go(btn("lab:go",m=m1));assert len(made)==1 and made[0]["assets"][0]["image"]["url"]==p["photo"] and LIG()[f"sinov-{m1}"]["state"]=="joylandi" and "Instagramga chiqdi" in cap()[-1] and K(T("editMessageCaption")[-1])==["🗑 O'chirish*"] and SV()==b4;go(btn("lab:go",m=m1));go(btn("lab:no",m=m1));assert len(made)==1;print("ok: sinov: tasdiqlansa bir marta chiqadi, jadvalga tegmaydi")
go(ph());m2=last();go(btn("lab:no",m=m2));assert "Bekor" in cap()[-1];go(btn("lab:go",m=m2));assert len(made)==1;print("ok: sinov: bekor qilingani chiqmaydi")
go(ph());m3=last();BUF["status"]="sending";go(btn("lab:go",m=m3));assert LIG()[f"sinov-{m3}"]["state"]=="yuborildi" and "yuborildi" in cap()[-1];BUF["status"]="sent";go();assert len(made)==2 and "Instagramga chiqdi" in cap()[-1];print("ok: sinov: kechiksa natijasi keyin yoziladi, qayta yubormaydi")
XM[0]=1;go(ph());m4=last();BUF["create"]={"__typename":"LimitReachedError","message":"limit"};go(btn("lab:go",m=m4));assert "Chiqmadi" in cap()[-1] and f"sinov-{m4}" not in LIG();BUF["create"]={"__typename":"PostActionSuccess","post":{"id":"p1"}}
go(ph(video={"file_id":"v"}));assert M("faqat rasm") and not PH();FILE[0]=b"buzuq";go(ph());assert M("ocholmadim") and not PH();FILE[0]=pic(1080,1920,"PNG");go(ph(document={"file_id":"d","mime_type":"image/png"}));im=Image.open(L+PH()[0]["photo"].replace("https://srv.test",""));assert im.getpixel((5,5))[0]>180;print("ok: sinov: xato, video va buzuq rasm tushuntiriladi; tik rasm to'liq turadi")
j=LS();j["tg"]["labt"]-=4000;json.dump(j,open(L+"/state.json","w"));go(ph());assert M("avval 🧪") and not PH();print("ok: sinov: rejim 1 soatdan keyin o'zi tugaydi")
print("HAMMASI O'TDI")
