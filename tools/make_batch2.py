"""2-paket: e11–e20 (@ai_doxtir) va o11–o20 (@ai_olmaliq).
Olmaliq raqamlari — loyihadagi haqiqiy relyef ma'lumotidan (Copernicus DEM GLO-30) hisoblangan:
shahar markazi ~520 m, karyer cheti va tubi farqi ~500 m, kadrdagi eng baland nuqta 2260 m, shahar–karyer ~7 km."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from tools.make_olmaliq import L, GEO, FLY, PIN, SP, step, lab, SRC_SAT

# ------------------------------------------------------------------ doxtir
DTAGS = "#olmaliq #almalyk #toshkentviloyati #stomatologiya #tishlar #sogliq #3d #ai_doxtir"
DISC = "⚠️ Ma'lumot uchun. Tashxis va davolashni shifokor belgilaydi."
SPR = {k: {"build": "sprite", "params": {"kind": k}, "samples": 24} for k in ("bact_g", "bact_p", "sugar", "soda", "lemon", "brush", "candy")}
def sec(**p): return {"build": "section", "params": p}
def front(**p): return {"build": "front", "params": p}
def dcap(hook, body, q, extra=""): return f"{hook}\n\n{body}\n\n💬 {q}\n📍 Olmaliq\n\n{DISC}\n\n{DTAGS}{extra}"
def hook(img, lines, center="center", zoom=(0.92, 1.02), pos=(540, 1160)):
    return {"type": "hook", "dur": 3.4, "img": img, "pos": list(pos), "zoom": list(zoom), "center": center, "lines": lines}
def cta(img, lines, center="center", scale=0.9, pos=(540, 980)):
    return {"type": "cta", "dur": 4.6, "img": img, "pos": list(pos), "scale": scale, "center": center, "lines": lines}
def st(img, dur, view, badge, lines, fx=None):
    s = {"img": img, "dur": dur, "view": list(view), "badge": badge, "lines": lines}
    if fx: s["fx"] = fx
    return s
SCRUB = lambda at="center", dy=40: {"kind": "sprite", "name": "brush", "at": at, "path": "scrub", "scale": 0.75, "dy": dy, "delay": 0.4}

D = []
D.append({"id": "e11_tish_ipi", "series": "Tish sirlari", "title": "Tish ipi nega kerak", "tags": ["stomatologiya", "gigiyena"],
 "assets": {"p0": front(plaque=True), "p1": front(gum_red=True), "p2": front(white=True), "brush": SPR["brush"], "bact_g": SPR["bact_g"]},
 "scenes": [hook("p0", [L("Cho'tka tishning", 76), L("*hamma joyiga*", 86, "coral"), L("yetmaydi", 76)]),
  {"type": "stages", "steps": [
   st("p0", 4.0, [0.95, "center"], ["TISHLAR ORASI", "amber"], [L("Karash ko'pincha", 70), L("*tishlar orasida* qoladi", 70, "amber")], [SCRUB()]),
   st("p1", 4.2, [0.95, "center"], ["OQIBATI", "coral"], [L("U yerda milk", 70), L("*yallig'lanadi*", 80, "coral")], [{"kind": "ring", "at": "gumline", "color": "coral", "delay": 0.8}]),
   st("p2", 4.2, [0.95, "center"], ["YECHIM", "teal"], [L("Kuniga *1 marta*", 80), L("tish ipi bilan tozalang", 62)], [{"kind": "sparkle", "at": "center"}])]},
  cta("p2", [L("Cho'tka + *ip* =", 80), L("toza tishlar", 66)])],
 "instagram": dcap("Tish cho'tkasi tishning hamma joyiga yetmaydi 🦷",
  "Karash va ovqat qoldig'i ko'pincha tishlar orasida qoladi — cho'tka u yerga yetmaydi. Natijada milk yallig'lanadi va tishlar orasida karies boshlanishi mumkin. Kuniga bir marta tish ipi yoki tishlararo cho'tkacha bilan tozalang.",
  "Siz tish ipidan foydalanasizmi?")})
D.append({"id": "e12_ogiz_hidi", "series": "Tish sirlari", "title": "Og'izdan noxush hid qayerdan", "tags": ["stomatologiya", "gigiyena"],
 "assets": {"p0": front(plaque=True), "p1": front(gum_red=True, plaque=True), "p2": front(white=True), "bact_g": SPR["bact_g"], "bact_p": SPR["bact_p"], "brush": SPR["brush"]},
 "scenes": [hook("p0", [L("Og'izdan *hid*", 86, "coral"), L("qayerdan keladi?", 74)]),
  {"type": "cause", "dur": 4.6, "img": "p0", "pos": [540, 1330], "scale": 0.9, "center": "center", "falling": [], "crawlers": ["bact_g", "bact_p", "bact_g", "bact_p"], "eat": False,
   "badge": ["SABABI", "coral"], "lines": [L("Ko'pincha —", 70), L("*bakteriyalar*", 86, "coral")]},
  {"type": "stages", "steps": [
   st("p0", 4.0, [0.95, "center"], ["TIL VA TISH ORASI", "amber"], [L("Ular *til ustida* va", 70), L("tishlar orasida yashaydi", 62)]),
   st("p1", 4.2, [0.95, "center"], ["MILK", "coral"], [L("Milk kasalligi ham", 70), L("*hid* beradi", 80, "coral")], [{"kind": "ring", "at": "gumline", "color": "coral", "delay": 0.8}]),
   st("p2", 4.4, [0.95, "center"], ["YECHIM", "teal"], [L("Tish, *til* va oraliqni", 66), L("har kuni tozalang", 66)], [SCRUB(), {"kind": "sparkle", "at": "center", "delay": 1.6}])]},
  cta("p2", [L("Hid ketmasa —", 72), L("*shifokorga* boring", 70)])],
 "instagram": dcap("Og'izdan noxush hid qayerdan keladi? 😶",
  "Ko'p hollarda sababi — til ustida va tishlar orasida yashaydigan bakteriyalar. Milk kasalligi va karies ham hid beradi. Tishni kuniga 2 marta yuving, tilni va tishlar orasini tozalang. Hid ketmasa — stomatolog yoki shifokorga murojaat qiling: boshqa sabablar ham bo'lishi mumkin.",
  "Tilingizni tozalaysizmi?")})
D.append({"id": "e13_sezuvchanlik", "series": "Tish sirlari", "title": "Sovuqdan tish nega sanchiydi", "tags": ["stomatologiya"],
 "assets": {"s0": sec(), "s1": sec(gum="recede", bone_drop=0.3), "s2": sec(enamel_scale=0.88, den_scale=0.86), "s3": sec()},
 "scenes": [hook("s1", [L("Sovuq suvdan", 76), L("tish *sanchiydimi*?", 84, "blue")], center="crown", zoom=(1.2, 1.35)),
  {"type": "stages", "steps": [
   st("s0", 4.0, [1.2, "crown"], ["HIMOYA", "teal"], [L("*Emal* va milk", 76), L("tishni himoya qiladi", 66)],
      [{"kind": "label", "at": "enamel", "text": "Emal", "color": "teal", "to": [330, 700], "delay": 0.8}]),
   st("s1", 4.4, [1.2, "crown"], ["1 · MILK PASAYSA", "amber"], [L("*Ildiz* ochilib qoladi", 72, "amber")], [{"kind": "ring", "at": "gum", "color": "amber", "delay": 0.8}, {"kind": "bolts", "at": "gum", "color": "blue"}]),
   st("s2", 4.2, [1.6, "crown"], ["2 · EMAL YEYILSA", "coral"], [L("Sovuq *nervgacha*", 76, "coral"), L("yetib boradi", 66)], [{"kind": "bolts", "at": "pulp", "color": "blue", "r": 220}, {"kind": "shake"}]),
   st("s3", 4.4, [1.2, "crown"], ["YECHIM", "teal"], [L("Maxsus *pasta*, yumshoq cho'tka", 60), L("va stomatolog ko'rigi", 62)], [{"kind": "sparkle", "at": "crown"}])]},
  cta("s3", [L("Sanchiq — *signal*,", 76), L("e'tiborsiz qoldirmang", 60)], center="crown", scale=1.0)],
 "instagram": dcap("Sovuq suv ichganda tishingiz sanchiydimi? 🥶",
  "Ko'pincha sababi: milk pasayib tish ildizi ochilib qoladi yoki emal yeyiladi — sovuq nervgacha tez yetadi. Sezuvchan tishlar uchun maxsus pasta, yumshoq cho'tka yordam beradi, tishni qattiq ishqalamang. Sanchiq karies belgisi ham bo'lishi mumkin — sababini stomatolog aniqlaydi.",
  "Sizda ham sovuqdan sanchiq bo'ladimi?")})
D.append({"id": "e14_bola_korigi", "series": "Tish sirlari", "title": "Bolani stomatologga qachon olib borish kerak", "tags": ["stomatologiya", "bolalar"],
 "assets": {"b0": sec(baby=True, germ=True), "b1": sec(baby=True, germ=True, caries=1), "b2": sec(baby=True, germ=True, caries=1, fill=True), "candy": SPR["candy"], "sugar": SPR["sugar"]},
 "scenes": [hook("b0", [L("Bolani stomatologga", 70), L("*qachon* olib borish", 80), L("kerak?", 70)], center="crown", zoom=(1.2, 1.35)),
  {"type": "stages", "steps": [
   st("b0", 4.2, [1.3, "crown"], ["BIRINCHI TISH", "teal"], [L("Birinchi tish chiqqach,", 66), L("*1 yoshgacha* ko'rik", 76)],
      [{"kind": "label", "at": "germ", "text": "Doimiy tish", "color": "teal", "to": [330, 1180], "delay": 1.0}]),
   st("b1", 4.2, [1.6, "crown"], ["NEGA?", "amber"], [L("Sut tishida karies", 70), L("*tez* rivojlanadi", 76, "amber")], [{"kind": "ring", "at": "car1", "color": "amber", "delay": 0.8}]),
   st("b2", 4.4, [1.5, "crown"], ["ERTA KO'RIK", "teal"], [L("Erta aniqlansa —", 72), L("*oson* davolanadi", 76)], [{"kind": "sparkle", "at": "crown"}])]},
  cta("b2", [L("Bolangiz *qachon*", 72), L("ko'rikda bo'lgan?", 66)], center="crown", scale=1.1)],
 "instagram": dcap("Bolani stomatologga qachon olib borish kerak? 👶",
  "Mutaxassislar birinchi ko'rikni birinchi tish chiqqanda yoki 1 yoshgacha o'tkazishni tavsiya qiladi. Sut tishida karies tez rivojlanadi, uning ostida esa doimiy tish kurtagi bor. Erta ko'rik — og'riqsiz va oson davolash.",
  "Bolangizning birinchi ko'rigi necha yoshda bo'lgan?", " #bolalar")})
D.append({"id": "e15_gijirlatish", "series": "Tish sirlari", "title": "Tunda tish g'ijirlatish", "tags": ["stomatologiya"],
 "assets": {"m0": {"build": "molar", "params": {}}, "s0": sec(), "s1": sec(enamel_scale=0.82, den_scale=0.86), "s2": sec()},
 "scenes": [hook("m0", [L("Tunda tishingizni", 72), L("*g'ijirlatasizmi*?", 84, "coral")], center="crown", zoom=(1.05, 1.2), pos=(540, 1170)),
  {"type": "stages", "steps": [
   st("s0", 4.0, [1.5, "crown"], ["BRUKSIZM", "amber"], [L("Ko'pchilik buni", 70), L("*bilmaydi* ham", 76, "amber")], [{"kind": "shake"}, {"kind": "bolts", "at": "top", "color": "amber"}]),
   st("s1", 4.4, [1.6, "crown"], ["OQIBATI", "coral"], [L("*Emal* yeyiladi,", 76, "coral"), L("jag' og'riydi", 66)], [{"kind": "ring", "at": "enamel", "color": "coral", "delay": 0.8}]),
   st("s2", 4.4, [1.5, "crown"], ["YECHIM", "teal"], [L("Stomatolog *tungi kapa*", 66), L("tavsiya qilishi mumkin", 62)], [{"kind": "sparkle", "at": "crown"}])]},
  cta("s2", [L("Ertalab jag' *og'risa* —", 66), L("ko'rikdan o'ting", 62)], center="crown", scale=1.0)],
 "instagram": dcap("Tunda tishingizni g'ijirlatasizmi? 😬",
  "Bruksizm — tunda tishlarni qisish va g'ijirlatish. Ko'pchilik buni bilmaydi: belgilari — ertalab jag' og'rig'i, bosh og'rig'i, yeyilgan emal. Stomatolog sababini aniqlab, maxsus tungi kapa tavsiya qilishi mumkin.",
  "Yaqinlaringiz tunda tish g'ijirlatishingizni aytganmi?")})
D.append({"id": "e16_homiladorlik", "series": "Tish sirlari", "title": "Homiladorlik va milk", "tags": ["stomatologiya", "ayollar"],
 "assets": {"p0": front(), "p1": front(gum_red=True), "g1": sec(gum="red"), "p2": front(white=True)},
 "scenes": [hook("p1", [L("Homiladorlikda milk", 70), L("*qonayaptimi*?", 84, "coral")]),
  {"type": "stages", "steps": [
   st("p0", 4.0, [0.95, "center"], ["GORMONLAR", "purple"], [L("Gormonlar milkni", 70), L("*sezgir* qiladi", 76, "purple")]),
   st("g1", 4.4, [1.4, "crown"], ["YALLIG'LANISH", "coral"], [L("Milk *qizaradi*", 76, "coral"), L("va tez qonaydi", 66)], [{"kind": "glow", "at": "gum", "color": "coral", "r": 140, "delay": 0.8}]),
   st("p2", 4.4, [0.95, "center"], ["NIMA QILISH KERAK", "teal"], [L("Yumshoq cho'tka, ip va", 64), L("*stomatolog ko'rigi*", 72)], [{"kind": "sparkle", "at": "center"}])]},
  cta("p2", [L("Ko'rik homiladorlikda", 66), L("ham *xavfsiz*", 76)])],
 "instagram": dcap("Homiladorlik paytida milk qonayaptimi? 🤰",
  "Homiladorlikda gormonlar o'zgarishi milkni sezgir qiladi — u qizarib, tez qonashi mumkin. Tishni yumshoq cho'tka bilan kuniga 2 marta yuving, tish ipini unutmang. Stomatolog ko'rigi homiladorlik davrida ham xavfsiz va tavsiya etiladi — shifokoringizga homiladorligingizni ayting.",
  "Bu ma'lumotni kimga ulashasiz?", " #onalar")})
D.append({"id": "e17_sigaret", "series": "Tish sirlari", "title": "Sigaret tish va milkka nima qiladi", "tags": ["stomatologiya"],
 "assets": {"p0": front(yellow=True, plaque=True), "g0": sec(tartar=2, gum="recede", bone_drop=0.35), "p1": front(white=True)},
 "scenes": [hook("p0", [L("Sigaret tishga", 76), L("nima *qiladi*?", 84, "coral")]),
  {"type": "stages", "steps": [
   st("p0", 4.0, [0.95, "center"], ["1 · RANG", "amber"], [L("Tishlar *sarg'ayadi*", 76, "amber"), L("karash ko'payadi", 66)]),
   st("g0", 4.6, [1.3, "crown"], ["2 · MILK", "coral"], [L("Milk kasalligi xavfi", 66), L("*oshadi*, suyak pasayadi", 66, "coral")], [{"kind": "arrow", "from": "tartar_r", "at": "bone", "color": "coral"}]),
   st("g0", 4.2, [1.3, "crown"], ["3 · YASHIRIN", "purple"], [L("Qon tomirlar torayib,", 66), L("muammo *yashirinadi*", 72, "purple")]),
   st("p1", 4.0, [0.95, "center"], ["YECHIM", "teal"], [L("Tashlash — tish uchun", 66), L("*eng yaxshi* qaror", 76)], [{"kind": "sparkle", "at": "center"}])]},
  cta("p1", [L("Chekuvchilar — har", 70), L("*6 oyda* ko'rikka", 76)])],
 "instagram": dcap("Sigaret tish va milkka nima qiladi? 🚭",
  "Chekish tishlarni sarg'aytiradi, karashni ko'paytiradi va milk kasalligi xavfini oshiradi. Nikotin qon tomirlarini toraytiradi — shuning uchun milk kamroq qonaydi va muammo ko'rinmay qoladi. Chekuvchilar stomatolog ko'rigidan muntazam o'tishi muhim.",
  "Yaqiningizga bu videoni yuboring")})
D.append({"id": "e18_chotka", "series": "Tish sirlari", "title": "Tish cho'tkasini qachon almashtirish kerak", "tags": ["stomatologiya", "gigiyena"],
 "assets": {"brush": SPR["brush"], "bact_g": SPR["bact_g"], "bact_p": SPR["bact_p"], "p0": front(plaque=True), "p1": front(white=True)},
 "scenes": [hook("brush", [L("Cho'tkangiz necha", 72), L("*oylik*?", 92, "amber")], center="center", zoom=(1.3, 1.45), pos=(540, 1150)),
  {"type": "cause", "dur": 4.4, "img": "brush", "pos": [540, 1250], "scale": 1.3, "falling": [], "crawlers": ["bact_g", "bact_p", "bact_g"], "eat": False,
   "badge": ["ESKI CHO'TKA", "coral"], "lines": [L("Tuklar *egiladi*,", 76, "coral"), L("bakteriya yig'iladi", 66)]},
  {"type": "stages", "steps": [
   st("p0", 4.2, [0.95, "center"], ["NATIJA", "amber"], [L("Eski cho'tka karashni", 66), L("*yomon* tozalaydi", 76, "amber")], [SCRUB()]),
   st("p1", 4.4, [0.95, "center"], ["QOIDA", "teal"], [L("Har *3–4 oyda*", 84), L("yoki tuklari egilganda", 60)], [{"kind": "sparkle", "at": "center"}])]},
  cta("p1", [L("Kasallikdan keyin ham", 66), L("*yangilang*", 82)])],
 "instagram": dcap("Tish cho'tkangiz necha oylik? 🪥",
  "Vaqt o'tishi bilan cho'tka tuklari egiladi va karashni yomon tozalaydi. Stomatologlar cho'tkani har 3–4 oyda yoki tuklari egilganda almashtirishni tavsiya qiladi.",
  "Cho'tkangizni oxirgi marta qachon almashtirgansiz?")})
D.append({"id": "e19_ftor", "series": "Tish sirlari", "title": "Ftorli pasta nima uchun kerak", "tags": ["stomatologiya", "gigiyena"],
 "assets": {"s1": sec(caries=1), "s0": sec(), "p0": front(white=True), "sugar": SPR["sugar"]},
 "scenes": [hook("s1", [L("Pastadagi *ftor*", 84), L("nima qiladi?", 76)], center="crown", zoom=(1.6, 1.8)),
  {"type": "stages", "steps": [
   st("s1", 4.2, [2.0, "crown"], ["KISLOTA HUJUMI", "coral"], [L("Shakardan keyin", 70), L("emal *yumshaydi*", 76, "coral")], [{"kind": "ring", "at": "car1", "color": "coral", "delay": 0.8}]),
   st("s0", 4.4, [2.0, "crown"], ["FTOR", "teal"], [L("Ftor emalni", 72), L("*mustahkamlaydi*", 80)], [{"kind": "sparkle", "at": "car1", "delay": 0.8}]),
   st("p0", 4.4, [0.95, "center"], ["MIQDOR", "amber"], [L("Kattalarga — *no'xatdek*,", 66, "amber"), L("3 yoshgacha — guruchdek", 60)])]},
  cta("p0", [L("Yuvgach *chaymang* —", 74), L("faqat tupuring", 66)])],
 "instagram": dcap("Tish pastasidagi ftor nima qiladi? 🦷",
  "Shirinlikdan keyin bakteriyalar kislota ishlab chiqaradi va emalni yumshatadi. Ftor emalni mustahkamlaydi va kariesning boshlang'ich bosqichini to'xtatishga yordam beradi. Miqdor: 3 yoshdan katta bolalar va kattalarga no'xatdek, 3 yoshgacha — guruch donasidek. Yuvgandan keyin og'izni suv bilan ko'p chaymang — pastani tupurish kifoya.",
  "Pastangizda ftor bormi? Tekshirib ko'ring")})
D.append({"id": "e20_tish_tushsa", "series": "Tish sirlari", "title": "Tish tushib ketsa nima qilish kerak", "tags": ["stomatologiya", "birinchi_yordam"],
 "assets": {"m0": {"build": "molar", "params": {}}, "e0": sec(no_tooth=True), "s0": sec()},
 "scenes": [hook("m0", [L("Zarbadan tish", 76), L("*tushib ketdi*!", 88, "coral"), L("Nima qilasiz?", 70)], center="crown", zoom=(1.05, 1.2), pos=(540, 1170)),
  {"type": "stages", "steps": [
   st("m0", 4.2, [1.0, "crown"], ["1 · USHLANG", "amber"], [L("*Tojidan* ushlang,", 76, "amber"), L("ildizga tegmang", 66)], [{"kind": "ring", "at": "top", "color": "amber", "delay": 0.7}]),
   st("m0", 4.2, [1.0, "crown"], ["2 · SAQLANG", "blue"], [L("Ishqalamang, *sutga*", 72, "blue"), L("solib qo'ying", 66)]),
   st("e0", 4.4, [1.3, "crown"], ["3 · TEZDA", "coral"], [L("*1 soat* ichida", 84, "coral"), L("stomatologga!", 72)], [{"kind": "ring", "at": "gum", "color": "coral", "delay": 0.8}]),
   st("s0", 4.2, [1.2, "crown"], ["IMKONIYAT", "teal"], [L("Tez kelsangiz, tishni", 66), L("*qaytarish* mumkin", 76)], [{"kind": "sparkle", "at": "crown"}])]},
  cta("s0", [L("Saqlab qo'ying —", 72), L("*kerak bo'lib qoladi*", 74)], center="crown", scale=1.0)],
 "instagram": dcap("Zarbadan doimiy tish tushib ketsa nima qilish kerak? 🚑",
  "1) Tishni tojidan ushlang, ildizga tegmang. 2) Iflos bo'lsa, sut bilan qisqa chayqang, ishqalamang. 3) Tishni sutga solib qo'ying (yoki shifokor ko'rsatmasiga ko'ra joyiga qo'ying). 4) Imkon qadar tezroq — ideal holda 1 soat ichida stomatologga boring. Sut tishini joyiga qo'yish tavsiya etilmaydi.",
  "Bu videoni saqlab qo'ying va yaqinlaringizga ulashing", " #birinchiyordam")})

# ------------------------------------------------------------------ olmaliq
OTAGS = "#olmaliq #almalyk #toshkentviloyati #olmaliqliklar #uzbekistan #3d #ai_olmaliq"
SRC_DEM = "Relyef: Copernicus DEM GLO-30 (loyiha hisob-kitobi), surat: Copernicus Sentinel-2 (2025)"
def ocap(hook, body, q, src=SRC_DEM, extra=""): return f"{hook}\n\n{body}\n\n💬 {q}\n📍 Olmaliq\n\nManba: {src}\n\n{OTAGS}{extra}"
def ohook(img, lines): return {"type": "hook", "dur": 3.6, "img": img, "lines": lines}
def octa(img, lines, zoom=(1.1, 1.2)): return {"type": "cta", "dur": 4.6, "img": img, "zoom": list(zoom), "lines": lines}
S = "Olmaliq sirlari"
O = []
O.append({"id": "o11_balandlik", "series": S, "title": "Olmaliq dengiz sathidan qancha balandda", "tags": ["olmaliq", "geografiya"],
 "assets": {"fly": GEO("olmaliq", 24, 18, 20, FLY(14, 10, 26), pins=PIN("olmaliq", "city")), "city": GEO("olmaliq", 7, 40, 200, pins=PIN("olmaliq", "city")),
            "qur": GEO("qurama", 12, 20, 0, exag=1.8)},
 "scenes": [ohook("fly", [L("Olmaliq dengizdan", 74), L("qancha *balandda*?", 84, "copper")]),
  {"type": "stages", "steps": [
   step("city", 4.2, ["SHAHAR", "teal"], [L("Shahar markazi —", 72), L("*~520 metr*", 92, "teal")], focus="city"),
   step("fly", 4.2, ["VODIY", "blue"], [L("Ohangaron vodiysi", 70), L("*~500 metr*", 88, "blue")], zoom=(1.1, 1.2)),
   step("qur", 4.6, ["TOG'LAR", "copper"], [L("Janubda Qurama —", 70), L("*2260 metrgacha*", 84, "copper")])]},
  octa("city", [L("Siz yashaydigan joy", 66), L("*qancha* balandda?", 80, "copper")])],
 "instagram": ocap("Olmaliq dengiz sathidan qancha balandda? ⛰",
  "Haqiqiy relyef ma'lumotiga ko'ra, Olmaliq markazi dengiz sathidan taxminan 520 metr balandda, Ohangaron vodiysi — ~500 metr. Janubdagi Qurama tog'lari videodagi hududda 2260 metrgacha ko'tariladi.",
  "Qurama tog'larining eng baland nuqtasiga chiqqanmisiz?")})
O.append({"id": "o12_chuqurlik", "series": S, "title": "Qalmoqqir karyeri qanchalik chuqur", "tags": ["olmaliq", "kon"],
 "assets": {"fly": GEO("karyer", 13, 28, 200, FLY(5, 175, 42), exag=1.3), "near": GEO("karyer", 3.5, 35, 140, exag=1.3), "top": GEO("karyer", 5.5, 75, 180, exag=1.3)},
 "scenes": [ohook("fly", [L("Qalmoqqir karyeri", 74), L("qanchalik *chuqur*?", 84, "copper")]),
  {"type": "stages", "steps": [
   step("top", 4.2, ["O'LCHAYMIZ", "teal"], [L("Sun'iy yo'ldosh", 70), L("relyef ma'lumoti bilan", 64)]),
   step("near", 4.4, ["CHUQURLIK", "copper"], [L("Chetidan tubigacha", 70), L("*~500 metr*", 92, "copper")], zoom=(1.0, 1.15)),
   step("near", 4.4, ["TASAVVUR QILING", "coral"], [L("*Eyfel minorasi* (330 m)", 66, "coral"), L("ichida ko'rinmay qoladi", 62)], zoom=(1.15, 1.25))]},
  octa("top", [L("Bu chuqurlik sizni", 66), L("*hayratlantirdimi*?", 80, "copper")])],
 "instagram": ocap("Qalmoqqir karyeri qanchalik chuqur? 🕳",
  "Haqiqiy relyef ma'lumotiga ko'ra, karyer chetidan tubigacha farq taxminan 500 metr. Taqqoslash uchun: Eyfel minorasi ~330 metr — u karyer ichida ko'rinmay qolardi. (Relyef ma'lumoti bir necha yil oldingi holatni ko'rsatadi; karyer chuqurlashib bormoqda.)",
  "Karyerni tepadan ko'rganmisiz?")})
O.append({"id": "o13_vodiy", "series": S, "title": "Ohangaron vodiysi kosmosdan", "tags": ["olmaliq", "geografiya", "tabiat"],
 "assets": {"fly": GEO("ohangaron", 22, 22, 340, FLY(12, 0, 32)), "low": GEO("ohangaron", 5, 30, 200), "top": GEO("ohangaron", 8, 70, 180)},
 "scenes": [ohook("fly", [L("Olmaliqning *yashil*", 80, "green"), L("tasmasi", 76)]),
  {"type": "stages", "steps": [
   step("top", 4.2, ["OHANGARON VODIYSI", "teal"], [L("Daryo bo'ylab", 72), L("*dalalar* va bog'lar", 76, "green")]),
   step("low", 4.4, ["SUV", "blue"], [L("Suv bor joyda —", 72), L("*hayot* bor", 84, "blue")], zoom=(1.0, 1.15)),
   step("fly", 4.4, ["SHAHAR YONIDA", "copper"], [L("Shahar vodiyning", 70), L("*janubiy* chetida", 76, "copper")], zoom=(1.1, 1.2))]},
  octa("top", [L("Vodiyda sizning", 70), L("*bog'ingiz* bormi?", 80, "green")])],
 "instagram": ocap("Kosmosdan Olmaliqning yashil tasmasi ko'rinadi 🌿",
  "Bu — Ohangaron daryosi vodiysi. Sun'iy yo'ldosh suratida dalalar va bog'lar daryo bo'ylab yashil tasma bo'lib cho'zilgan, atrofidagi qir-adirlar esa quruq. Olmaliq shu vodiyning janubiy chetida joylashgan.",
  "Vodiyda bog'ingiz yoki dalangiz bormi?")})
O.append({"id": "o14_qurama", "series": S, "title": "Qurama tog'lari", "tags": ["olmaliq", "tabiat"],
 "assets": {"fly": GEO("qurama", 20, 16, 0, FLY(12, 15, 22), exag=1.8), "ridge": GEO([69.80, 40.735], 8, 18, 300, exag=1.8), "back": GEO("olmaliq", 16, 25, 10, exag=1.6, pins=PIN("olmaliq", "city"))},
 "scenes": [ohook("fly", [L("Olmaliqni janubdan", 72), L("*o'rab turgan* tog'lar", 76, "copper")]),
  {"type": "stages", "steps": [
   step("fly", 4.2, ["QURAMA", "copper"], [L("*Qurama tog'lari*", 82, "copper")], zoom=(1.1, 1.2)),
   step("ridge", 4.4, ["BALANDLIK", "teal"], [L("Videodagi eng baland", 66), L("nuqta — *2260 metr*", 76)]),
   step("back", 4.4, ["BOYLIK", "amber"], [L("Ruda konlari —", 72), L("*shu tog'larda*", 80, "amber")], focus="city")]},
  octa("ridge", [L("Qurama tog'larida", 70), L("*dam olganmisiz*?", 80, "copper")])],
 "instagram": ocap("Olmaliqni janubdan o'rab turgan tog'lar ⛰",
  "Bu — Qurama tog'lari. Haqiqiy relyef ma'lumotiga ko'ra, videodagi hududning eng baland nuqtasi 2260 metr. Olmaliq kombinatining ruda konlari aynan shu tog'larning shimoliy yonbag'rida joylashgan.",
  "Qurama tog'larida qayerda dam olgansiz?")})
O.append({"id": "o15_dumba", "series": S, "title": "Kosmosdan ko'rinadigan ulkan hovuzlar", "tags": ["olmaliq", "kon"],
 "assets": {"fly": GEO("dumba", 16, 28, 200, FLY(8, 185, 45)), "top": GEO("dumba", 6, 75, 180), "ctx": GEO([69.50, 40.80], 14, 30, 210, pins=PIN("olmaliq", "city"))},
 "scenes": [ohook("fly", [L("Kosmosdan ko'rinadigan", 70), L("*ulkan hovuz*", 86, "teal"), L("nima?", 72)]),
  {"type": "stages", "steps": [
   step("top", 4.4, ["CHIQINDI OMBORI", "copper"], [L("Bu — boyitishdan", 70), L("keyingi *chiqindi* ombori", 66, "copper")]),
   step("top", 4.2, ["QANDAY?", "teal"], [L("Metall ajratilgach", 70), L("*maydalangan tosh* qoladi", 66)], zoom=(1.1, 1.2)),
   step("ctx", 4.4, ["NAZORAT", "amber"], [L("Bunday omborlar", 70), L("*maxsus nazoratda* turadi", 66, "amber")])]},
  octa("top", [L("Buni bilarmidingiz?", 76)])],
 "instagram": ocap("Kosmosdan ko'rinadigan ulkan hovuz nima? 🛰",
  "Sun'iy yo'ldosh suratida shahar g'arbida ulkan kulrang maydon va suv ko'rinadi. Bu — boyitish fabrikasidan keyin qoladigan chiqindi (maydalangan tosh va suv aralashmasi) ombori. Rudadan metall ajratib olingach, qolgan jinslar shunday maxsus omborlarda saqlanadi.",
  "Bu joyni ko'rganmisiz?")})
O.append({"id": "o16_kosmos", "series": S, "title": "Olmaliq kosmosdan qanday ko'rinadi", "tags": ["olmaliq", "texnologiya"],
 "assets": {"fly": GEO("olmaliq", 30, 55, 180, FLY(12, 180, 70), pins=PIN("olmaliq", "city")), "top": GEO("olmaliq", 6, 80, 180), "low": GEO("olmaliq", 4, 35, 220)},
 "scenes": [ohook("fly", [L("Olmaliq *kosmosdan*", 84, "teal"), L("qanday ko'rinadi?", 72)]),
  {"type": "stages", "steps": [
   step("top", 4.2, ["SENTINEL-2", "teal"], [L("Yevropaning *Sentinel-2*", 66), L("sun'iy yo'ldoshi", 66)]),
   step("top", 4.2, ["ANIQLIK", "copper"], [L("Bir piksel —", 72), L("*10 × 10 metr*", 86, "copper")], zoom=(1.15, 1.3)),
   step("low", 4.4, ["HAR 5 KUNDA", "amber"], [L("Ikki sun'iy yo'ldosh", 66), L("har *~5 kunda* suratga oladi", 62, "amber")])]},
  octa("top", [L("Uyingizni *topa*", 76), L("olasizmi?", 72)])],
 "instagram": ocap("Olmaliq kosmosdan qanday ko'rinadi? 🛰",
  "Bu videodagi surat — Yevropaning Sentinel-2 sun'iy yo'ldoshlaridan (2025-yil avgust). Har bir piksel yerda 10×10 metrni qamraydi. Ikki sun'iy yo'ldosh birgalikda Yer yuzini taxminan har 5 kunda qayta suratga oladi.",
  "Videoda uyingizni topa oldingizmi?", "Copernicus Sentinel-2 (ESA), Copernicus DEM", " #kosmos")})
O.append({"id": "o17_masofa", "series": S, "title": "Shahardan karyergacha qancha", "tags": ["olmaliq", "geografiya"],
 "assets": {"both": GEO([69.62, 40.836], 16, 40, 200, pins=[{"at": "olmaliq", "name": "city", "marker": True}, {"at": "karyer", "name": "pit", "marker": True}]),
            "fly": GEO([69.62, 40.836], 24, 25, 230, FLY(14, 210, 38)), "kar": GEO("karyer", 5, 40, 160, exag=1.3)},
 "scenes": [ohook("fly", [L("Shahardan karyergacha", 70), L("*qancha* masofa?", 84, "copper")]),
  {"type": "stages", "steps": [
   step("both", 4.4, ["IKKI NUQTA", "teal"], [L("*Shahar* va *karyer*", 76)], fx=[{"kind": "arrow", "from": "city", "at": "pit", "color": "coral", "delay": 1.0}]),
   step("both", 4.2, ["MASOFA", "copper"], [L("To'g'ri chiziqda", 72), L("*~7 km*", 96, "copper")], zoom=(1.1, 1.15)),
   step("kar", 4.4, ["JUDA YAQIN", "amber"], [L("Ruda shahar *yonida*", 72, "amber"), L("qazib olinadi", 66)])]},
  octa("both", [L("Siz karyerdan", 70), L("*qancha* uzoqdasiz?", 80, "copper")])],
 "instagram": ocap("Olmaliq shahridan Qalmoqqir karyerigacha qancha masofa? 📏",
  "Sun'iy yo'ldosh xaritasida o'lchasak, shahar markazidan karyergacha to'g'ri chiziqda taxminan 7 km. Ruda deyarli shahar yonida qazib olinadi.",
  "Uyingizdan karyergacha qancha masofa?")})
O.append({"id": "o18_kasblar", "series": S, "title": "Kombinatda qanday kasblar bor", "tags": ["olmaliq", "kasb"],
 "assets": {"fly": GEO("karyer", 12, 30, 200, FLY(6, 180, 42), exag=1.3), "zav": GEO("zavod", 5, 45, 200), "helmet": SP("helmet"), "truck": SP("truck")},
 "scenes": [ohook("fly", [L("Kombinatda *kim*", 84, "copper"), L("ishlaydi?", 76)]),
  {"type": "stages", "steps": [
   step("fly", 4.0, ["KARYERDA", "copper"], [L("*Konchilar* va", 76, "copper"), L("og'ir texnika haydovchilari", 60)], zoom=(1.1, 1.2)),
   {"img": "truck", "dur": 3.8, "view": [1.5, "center"], "badge": ["TEXNIKA", "amber"], "lines": [L("*Mexaniklar* va", 76, "amber"), L("elektriklar", 70)]},
   step("zav", 4.2, ["FABRIKADA", "teal"], [L("*Metallurglar*, kimyogarlar,", 64), L("laborantlar", 70)]),
   {"img": "helmet", "dur": 4.0, "view": [1.6, "center"], "badge": ["HAR YERDA", "coral"], "lines": [L("*Muhandislar* va", 76, "coral"), L("xavfsizlik mutaxassislari", 60)]}]},
  octa("zav", [L("Siz qaysi *kasb*ni", 74), L("tanlardingiz?", 72)])],
 "instagram": ocap("Olmaliq kombinatida qanday kasblar bor? 👷",
  "Karyerda — konchilar va og'ir texnika haydovchilari, texnikani mexaniklar va elektriklar ta'mirlaydi. Fabrikalarda — metallurglar, kimyogarlar, laborantlar. Har bosqichda muhandislar va xavfsizlik mutaxassislari ishlaydi.",
  "Siz qaysi kasbni tanlardingiz?", SRC_SAT, " #kasb")})
O.append({"id": "o19_oqish", "series": S, "title": "Olmaliqda qayerda o'qish mumkin", "tags": ["olmaliq", "talim"],
 "assets": {"fly": GEO("olmaliq", 18, 30, 200, FLY(9, 215, 45), pins=PIN("olmaliq", "city")), "city": GEO("olmaliq", 5, 45, 230), "kar": GEO("karyer", 6, 45, 160, exag=1.3)},
 "scenes": [ohook("fly", [L("Olmaliqda", 76), L("*oliy ta'lim*", 86, "teal"), L("bormi?", 72)]),
  {"type": "stages", "steps": [
   step("city", 4.2, ["MISIS FILIALI", "teal"], [L("Shaharda *MISIS*", 80), L("filiali faoliyat yuritadi", 62)]),
   step("kar", 4.2, ["YO'NALISH", "copper"], [L("Kon ishi va", 72), L("*metallurgiya*", 84, "copper")]),
   step("fly", 4.4, ["IMKONIYAT", "amber"], [L("O'qish va ish —", 72), L("*bir shaharda*", 80, "amber")], zoom=(1.1, 1.2))]},
  octa("city", [L("Qaysi *yo'nalish*", 76), L("sizga qiziq?", 70)])],
 "instagram": ocap("Olmaliqda oliy ta'lim olish mumkinmi? 🎓",
  "Olmaliqda NITU MISIS filiali faoliyat yuritadi — kon ishi va metallurgiya yo'nalishlarida mutaxassislar tayyorlanadi. Qabul shartlari va yo'nalishlar ro'yxatini filialning rasmiy manbalaridan aniqlang.",
  "Farzandingiz qaysi kasbni tanlashini xohlaysiz?", "docs: OLMALIQ_SSENARIYLAR. " + SRC_SAT, " #talim")})
O.append({"id": "o20_3d_xarita", "series": S, "title": "Bu 3D xarita qanday yasalgan", "tags": ["olmaliq", "texnologiya"],
 "assets": {"fly": GEO("olmaliq", 28, 20, 330, FLY(16, 345, 30), pins=PIN("olmaliq", "city")), "top": GEO("karyer", 9, 85, 180), "side": GEO("karyer", 6, 22, 120, exag=2.0)},
 "scenes": [ohook("fly", [L("Bu *haqiqiy* Olmaliq", 80, "teal"), L("Qanday yasaldi?", 72)]),
  {"type": "stages", "steps": [
   step("top", 4.2, ["1 · SURAT", "teal"], [L("Sentinel-2", 76), L("sun'iy yo'ldosh *surati*", 70)]),
   step("side", 4.4, ["2 · RELYEF", "copper"], [L("Har *30 metr*dagi", 76, "copper"), L("balandlik ma'lumoti", 66)]),
   step("fly", 4.4, ["3 · BLENDER", "amber"], [L("Kompyuterda *3D* qilib", 72, "amber"), L("birlashtiriladi", 66)], zoom=(1.1, 1.2))]},
  octa("top", [L("Keyingi videoda", 70), L("*qayerni* ko'rsatay?", 76, "copper")])],
 "instagram": ocap("Bu videodagi Olmaliq — haqiqiy. Qanday yasalgan? 🛰",
  "1) Sentinel-2 sun'iy yo'ldoshining 10 metrlik surati. 2) Copernicus DEM — har 30 metrdagi balandlik ma'lumoti. 3) Ikkalasi Blender dasturida 3D landshaftga birlashtiriladi va kamera uni aylanib chiqadi.",
  "Keyingi videoda Olmaliqning qaysi joyini ko'rsataylik?", "Copernicus Sentinel-2, Copernicus DEM GLO-30, Blender", " #texnologiya")})

if __name__ == "__main__":
    for lst, d, start in ((D, os.path.join(ROOT, "episodes"), 11), (O, os.path.join(ROOT, "channels", "olmaliq", "episodes"), 11)):
        for k, e in enumerate(lst):
            e["num"] = start + k
            json.dump(e, open(os.path.join(d, e["id"] + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("yozildi:", len(D), "+", len(O))
