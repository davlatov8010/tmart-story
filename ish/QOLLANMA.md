# Yangi story'lar tayyorlash (oylik ish)

Har oyda bir marta: `posts.json` dagi oxirgi sanadan keyingi har kunga 2 tadan (10:00 va 18:00, Toshkent) story qo'shiladi.

## Boshlash
`cp -rn ish/. /home/user/tmart/` ; `export S=/tmp/tmart-ish; mkdir -p $S/m60`. Kod `/home/user/tmart` va `/home/user/tmart-story` yo'llarini kutadi.

## Uslub (egasiga yoqqani)
- 1080x1920, har rasm bitta kulgili yoki aqlli g'oya: narsa ramyonga o'xshatiladi (chek, metro xaritasi, diplom...). Oddiy "taom surati + yozuv" emas.
- Har kuni rang, shrift va tuzilish boshqacha. `posts.json` dagi eski sarlavha va g'oyalar takrorlanmaydi.
- O'zbekcha, lotin; o‘ g‘ da ‘ belgisi, boshqa joyda ’. "T‑MART" bo'linmaydi (`TM`).
- Faqat tasdiqlangan faktlar: "Somsa City yonida", 10:00–22:00, mijoz ramyonni do'konda o'zi pishirib yeyishi mumkin. Narx, chegirma, sharh, statistika o'ylab topilmaydi. Do'kon ko'rinishi deb sun'iy rasm berilmaydi. Haqiqiy odam surati yo'q.
- Yozuvlar yuqoridan 250px dan past, pastdan 1750px dan tepada, chetdan kamida 60px. Hech narsa kesilmasin, ustma-ust tushmasin: varaqni ko'zdan kechiring.
- Bayram va sanalarni hisobga oling; ishonchsiz sanani yozmang.

## Qadamlar
1. `m60/b1.py` namunasida yangi `bN.py` yozing (`lib.py`: story, bg, t, tc, im, box, bowl, svg). ID: MMDDa / MMDDb. `bash go.sh bN.py` rasmga oladi va varaq yasaydi (`$S/posts.png`).
2. Sanasiz asosni `img/YYYY-MM-DDa.jpg` ga qo'ying, `posts.json` ga yozing: id, time, image `s/ID.jpg`, base `img/ID.jpg`, title, type story, ok false. Dizayn sanaga bog'liq bo'lsa `fixed: true`.
3. Sana o'rnini `dates.py` dagi `C` ga qo'shing. Sana matn qatorida tursin (manzil yonida yoki ostida, yoki dizaynning tabiiy joyida), rasm ustida yoki bo'sh joyda tasodifiy turmasin. `python3 dates.py` hamma rasmni qayta yozadi.
4. `python3 server/test_bot.py`: hamma qator `ok` bo'lsin. Keyin push.
5. O'tgan va hali chiqmagan yozuvlarni o'chirmang; `state.json` ga tegmang. Eski `s/x/` fayllari ham qolsin.

Egasi har story'ni Telegram'da ✅ bosib tasdiqlaydi. `ok` hech qachon oldindan true qilinmaydi.
Egasi suhbatga kirmaydi, faqat Telegram botdan foydalanadi: savol berib kutmang, o'zingiz qaror qiling. Kalit eslatmasi va yangi story xabarini bot o'zi yuboradi. Kalit, token va chat raqami repoga yozilmaydi: repo ochiq.

## Bot qayerda ishlaydi
Bot 2026-12-23 dan Oracle serverda (systemd `tmart`), GitHub jadvali o'chirilgan. Holat (`state.json`) SERVERDA asosiy, repodagisi eski.
- Tekshirish: `gh api -X POST repos/davlatov8010/tmart-story/actions/workflows/post.yml/dispatches -f ref=main -f 'inputs[server]=log'` (natija Actions logida; `port`: portlar).
- Yangilash: main'ga push, keyin `inputs[server]=setup`. Serverdagi holat va kalit saqlanib qoladi, rasmlar va kod yangilanadi.
- `post` ishini (test, live yoki bo'sh) ISHGA TUSHIRMANG: serverdagi bot bilan to'qnashadi, story ikki marta chiqishi mumkin.
- Serverga sun'iy yuklama qo'yilmaydi (Oracle qoidasi). Server to'xtasa, egasi Oracle'da Compute > Instances > tmart > Start bosadi.
