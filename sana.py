"""Rasmga sanani shu dizaynning o'z shrifti va rangida yozadi (dates.json)."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
DAYS = "dushanba seshanba chorshanba payshanba juma shanba yakshanba".split()
MON = "yanvar fevral mart aprel may iyun iyul avgust sentabr oktabr noyabr dekabr".split()
def draw(src, out, key, d):
    from PIL import Image, ImageDraw, ImageFilter, ImageFont
    c = json.load(open(H + "/dates.json", encoding="utf-8")).get(key); im = Image.open(f"{H}/{src}").convert("RGB")
    if c:
        t = c.get("t", "{d}").format(d=f"{d.day}-{MON[d.month-1]}", w=DAYS[d.weekday()]); t = t.upper() if c.get("up") else t
        f = ImageFont.truetype(f"{H}/fonts/{c['f']}.ttf", c["s"]); l, tp, r, bt = f.getbbox(t); asc = f.getbbox("0Hd"); w, h = r - l, asc[3] - asc[1]
        px, py = (c.get("px", 30), c.get("py", 20)) if c.get("bg") or c.get("line") else (0, 0); m = 60
        L = Image.new("RGBA", (w + 2*px + 2*m, h + 2*py + 2*m)); g = ImageDraw.Draw(L)
        if px: g.rounded_rectangle((m, m, m + w + 2*px, m + h + 2*py), c.get("r", 16), fill=c.get("bg"), outline=c.get("line"), width=c.get("lw", 7))
        g.text((m + px - l, m + py - asc[1]), t, font=f, fill=c["c"])
        if c.get("glow"):
            a = L.getchannel("A").filter(ImageFilter.GaussianBlur(14)).point(lambda v: min(255, v * 2)); G = Image.new("RGBA", L.size, c["glow"]); G.putalpha(a); L = Image.alpha_composite(G, L)
        W = w + 2*px; dx = {"l": W/2, "c": 0, "r": -W/2}[c.get("a", "c")]
        if c.get("rot"): L = L.rotate(c["rot"], Image.BICUBIC, expand=True)
        im.paste(L, (round(c["x"] + dx - L.width/2), round(c["y"] - L.height/2)), L)
    os.makedirs(os.path.dirname(f"{H}/{out}"), exist_ok=True); im.save(f"{H}/{out}", quality=92)
