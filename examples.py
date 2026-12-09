#!/usr/bin/env python3
"""Генерирует примеры сайтов-визиток: site/examples/ (галерея) + salon/, dent/, tour/.
Все компании вымышленные. Язык переключается на странице (KA основной, RU, EN)."""
import json, os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site", "examples")
WA = "995557606495"

COMMON = {
    "ka": {"services": "მომსახურება", "about": "ჩვენ შესახებ", "contacts": "კონტაქტი", "book": "ჩაწერა WhatsApp-ით",
           "hours": "სამუშაო საათები", "addr": "მისამართი", "chat": "ჩატი 24/7", "from": "დან",
           "demo": "ეს არის საიტის მაგალითი Botumi-სგან. გინდათ ასეთი?", "order": "შეკვეთა", "why": "რატომ ჩვენ"},
    "ru": {"services": "Услуги", "about": "О нас", "contacts": "Контакты", "book": "Записаться в WhatsApp",
           "hours": "Часы работы", "addr": "Адрес", "chat": "Чат 24/7", "from": "от",
           "demo": "Это пример сайта от Botumi. Хотите такой же?", "order": "Заказать", "why": "Почему мы"},
    "en": {"services": "Services", "about": "About", "contacts": "Contacts", "book": "Book on WhatsApp",
           "hours": "Opening hours", "addr": "Address", "chat": "Chat 24/7", "from": "from",
           "demo": "This is a sample website by Botumi. Want one like it?", "order": "Order", "why": "Why us"},
}

SITES = {
 "salon": {
  "name": "Luna Beauty", "c1": "#3b1f2b", "c2": "#f6d6d8", "acc": "#c9765e", "bg": "#fff8f5",
  "art": "salon",
  "ka": {"tag": "სილამაზის სალონი ბათუმში", "h": "ლამაზი ფრჩხილები და თმა — ერთ ადგილას",
         "sub": "მანიკური, პედიკური, თმის შეჭრა და შეღებვა. ჩაეწერეთ 1 წუთში, 24/7.",
         "sv": [["მანიკური + გელ-ლაქი", "45 ₾"], ["პედიკური", "60 ₾"], ["ქალის თმის შეჭრა", "40 ₾"], ["თმის შეღებვა", "120 ₾"], ["წარბების მოდელირება", "25 ₾"], ["წამწამების ლამინირება", "70 ₾"]],
         "ab": "ჩვენი ოსტატები 8 წელზე მეტია მუშაობენ. ვიყენებთ მხოლოდ სერტიფიცირებულ მასალებს და ერთჯერად ინსტრუმენტებს.",
         "why": ["სტერილური ინსტრუმენტები", "ოსტატები 8+ წლის გამოცდილებით", "ონლაინ ჩაწერა 24/7"],
         "hr": "ყოველდღე 10:00–20:00", "ad": "ბათუმი, ჭავჭავაძის ქ. (მაგალითი)"},
  "ru": {"tag": "Салон красоты в Батуми", "h": "Красивые ногти и волосы — в одном месте",
         "sub": "Маникюр, педикюр, стрижки и окрашивание. Запись за 1 минуту, 24/7.",
         "sv": [["Маникюр + гель-лак", "45 ₾"], ["Педикюр", "60 ₾"], ["Женская стрижка", "40 ₾"], ["Окрашивание", "120 ₾"], ["Коррекция бровей", "25 ₾"], ["Ламинирование ресниц", "70 ₾"]],
         "ab": "Наши мастера работают больше 8 лет. Используем только сертифицированные материалы и одноразовые инструменты.",
         "why": ["Стерильные инструменты", "Мастера с опытом 8+ лет", "Онлайн-запись 24/7"],
         "hr": "Ежедневно 10:00–20:00", "ad": "Батуми, ул. Чавчавадзе (пример)"},
  "en": {"tag": "Beauty salon in Batumi", "h": "Beautiful nails and hair — in one place",
         "sub": "Manicure, pedicure, haircuts and coloring. Book in 1 minute, 24/7.",
         "sv": [["Manicure + gel polish", "45 ₾"], ["Pedicure", "60 ₾"], ["Women's haircut", "40 ₾"], ["Hair coloring", "120 ₾"], ["Brow shaping", "25 ₾"], ["Lash lamination", "70 ₾"]],
         "ab": "Our masters have 8+ years of experience. We use only certified products and single-use tools.",
         "why": ["Sterile tools", "Masters with 8+ years of experience", "Online booking 24/7"],
         "hr": "Daily 10:00–20:00", "ad": "Batumi, Chavchavadze St. (sample)"},
 },
 "dent": {
  "name": "Smile Clinic", "c1": "#0b3954", "c2": "#d7eef5", "acc": "#1fa2b8", "bg": "#f7fbfc",
  "art": "dent",
  "ka": {"tag": "სტომატოლოგიური კლინიკა ბათუმში", "h": "ჯანსაღი ღიმილი ტკივილის გარეშე",
         "sub": "კონსულტაცია, მკურნალობა, იმპლანტები და გათეთრება. ვსაუბრობთ ქართულად, რუსულად და ინგლისურად.",
         "sv": [["კონსულტაცია", "უფასო"], ["პროფესიული წმენდა", "90 ₾"], ["კარიესის მკურნალობა", "120 ₾"], ["გათეთრება", "350 ₾"], ["იმპლანტი", "1 400 ₾"], ["ბავშვთა სტომატოლოგია", "60 ₾"]],
         "ab": "თანამედროვე აღჭურვილობა, ციფრული რენტგენი და გამოცდილი ექიმები. მკურნალობის გეგმა და ფასი — პირველივე ვიზიტზე.",
         "why": ["უფასო პირველი კონსულტაცია", "ციფრული რენტგენი", "ფასი წინასწარ, სიურპრიზების გარეშე"],
         "hr": "ორშ–შაბ 09:00–19:00", "ad": "ბათუმი, რუსთაველის ქ. (მაგალითი)"},
  "ru": {"tag": "Стоматология в Батуми", "h": "Здоровая улыбка без боли",
         "sub": "Консультация, лечение, импланты и отбеливание. Говорим на грузинском, русском и английском.",
         "sv": [["Консультация", "бесплатно"], ["Профчистка", "90 ₾"], ["Лечение кариеса", "120 ₾"], ["Отбеливание", "350 ₾"], ["Имплант", "1 400 ₾"], ["Детская стоматология", "60 ₾"]],
         "ab": "Современное оборудование, цифровой рентген и опытные врачи. План лечения и цена — на первом визите.",
         "why": ["Бесплатная первая консультация", "Цифровой рентген", "Цена заранее, без сюрпризов"],
         "hr": "Пн–Сб 09:00–19:00", "ad": "Батуми, ул. Руставели (пример)"},
  "en": {"tag": "Dental clinic in Batumi", "h": "A healthy smile without pain",
         "sub": "Consultations, treatment, implants and whitening. We speak Georgian, Russian and English.",
         "sv": [["Consultation", "free"], ["Professional cleaning", "90 ₾"], ["Cavity treatment", "120 ₾"], ["Whitening", "350 ₾"], ["Implant", "1,400 ₾"], ["Kids' dentistry", "60 ₾"]],
         "ab": "Modern equipment, digital X-ray and experienced doctors. Treatment plan and price at the first visit.",
         "why": ["Free first consultation", "Digital X-ray", "Price upfront, no surprises"],
         "hr": "Mon–Sat 09:00–19:00", "ad": "Batumi, Rustaveli St. (sample)"},
 },
 "tour": {
  "name": "Adjara Trips", "c1": "#123524", "c2": "#dcefd9", "acc": "#f29f05", "bg": "#fbfaf4",
  "art": "tour",
  "ka": {"tag": "ექსკურსიები ბათუმიდან", "h": "აჭარის მთები, ჩანჩქერები და ზღვა",
         "sub": "ინდივიდუალური და ჯგუფური ტურები კომფორტული მანქანით. ჩაგიყვანთ და წამოგიყვანთ სასტუმროდან.",
         "sv": [["მახუნცეთის ჩანჩქერი", "60 ₾"], ["მთიანი აჭარა (მთელი დღე)", "120 ₾"], ["გონიოს ციხე + ბოტანიკური ბაღი", "70 ₾"], ["ღვინის ტური", "150 ₾"], ["ბათუმის საღამოს ტური", "40 ₾"], ["ინდივიდუალური მარშრუტი", "220 ₾-დან"]],
         "ab": "ადგილობრივი გიდები, რომლებიც თავიანთ რეგიონს კარგად იცნობენ. მცირე ჯგუფები და მოქნილი გრაფიკი.",
         "why": ["ტრანსფერი სასტუმროდან", "გიდი 3 ენაზე", "მცირე ჯგუფები"],
         "hr": "ყოველდღე 08:00–22:00", "ad": "ბათუმი (გამოსვლა თქვენი სასტუმროდან)"},
  "ru": {"tag": "Экскурсии из Батуми", "h": "Горы Аджарии, водопады и море",
         "sub": "Индивидуальные и групповые туры на комфортной машине. Заберём и привезём к отелю.",
         "sv": [["Водопад Махунцети", "60 ₾"], ["Горная Аджария (весь день)", "120 ₾"], ["Крепость Гонио + Ботсад", "70 ₾"], ["Винный тур", "150 ₾"], ["Вечерний Батуми", "40 ₾"], ["Индивидуальный маршрут", "от 220 ₾"]],
         "ab": "Местные гиды, которые хорошо знают свой регион. Небольшие группы и гибкий график.",
         "why": ["Трансфер от отеля", "Гид на 3 языках", "Небольшие группы"],
         "hr": "Ежедневно 08:00–22:00", "ad": "Батуми (выезд от вашего отеля)"},
  "en": {"tag": "Tours from Batumi", "h": "Adjara mountains, waterfalls and the sea",
         "sub": "Private and group tours in a comfortable car. Pick-up and drop-off at your hotel.",
         "sv": [["Makhuntseti waterfall", "60 ₾"], ["Mountain Adjara (full day)", "120 ₾"], ["Gonio fortress + Botanical garden", "70 ₾"], ["Wine tour", "150 ₾"], ["Batumi by night", "40 ₾"], ["Private route", "from 220 ₾"]],
         "ab": "Local guides who know their region well. Small groups and a flexible schedule.",
         "why": ["Hotel pick-up", "Guide in 3 languages", "Small groups"],
         "hr": "Daily 08:00–22:00", "ad": "Batumi (pick-up from your hotel)"},
 },
}

ART = {
 "salon": '<svg viewBox="0 0 400 400" aria-hidden="true"><circle cx="200" cy="200" r="170" fill="var(--c2)"/><rect x="176" y="70" width="48" height="90" rx="10" fill="var(--c1)"/><rect x="130" y="150" width="140" height="170" rx="34" fill="var(--acc)"/><rect x="150" y="175" width="22" height="110" rx="11" fill="#fff" opacity=".35"/><path d="M300 100l7 16 16 7-16 7-7 16-7-16-16-7 16-7z" fill="#fff"/><path d="M95 250l5 11 11 5-11 5-5 11-5-11-11-5 11-5z" fill="var(--c1)"/><circle cx="310" cy="280" r="14" fill="var(--acc)" opacity=".5"/></svg>',
 "dent": '<svg viewBox="0 0 400 400" aria-hidden="true"><circle cx="200" cy="200" r="170" fill="var(--c2)"/><path d="M140 120c30-25 55-5 60-5s30-20 60 5c30 25 15 80 5 110-10 35-15 90-35 90-18 0-15-60-30-60s-12 60-30 60c-20 0-25-55-35-90-10-30-25-85 5-110z" fill="#fff" stroke="var(--c1)" stroke-width="8" stroke-linejoin="round"/><path d="M290 90l8 18 18 8-18 8-8 18-8-18-18-8 18-8z" fill="var(--acc)"/><path d="M100 280l5 11 11 5-11 5-5 11-5-11-11-5 11-5z" fill="var(--acc)"/></svg>',
 "tour": '<svg viewBox="0 0 400 400" aria-hidden="true"><defs><clipPath id="cc"><circle cx="200" cy="200" r="170"/></clipPath></defs><g clip-path="url(#cc)"><rect width="400" height="400" fill="var(--c2)"/><circle cx="280" cy="130" r="34" fill="var(--acc)"/><path d="M0 300l110-140 70 80 60-60 160 150v70H0z" fill="var(--c1)"/><path d="M110 160l25 32-25-8-25 10z" fill="#fff" opacity=".9"/><path d="M0 330q100-30 200 0t200 0v70H0z" fill="#3a86c8"/></g></svg>',
}

CSS = """*{box-sizing:border-box;margin:0}body{font-family:'Noto Sans Georgian','Inter',system-ui,sans-serif;background:var(--bg);color:var(--c1);line-height:1.55}
a{color:inherit}.w{max-width:1080px;margin:0 auto;padding:0 20px}
.demo{background:#111;color:#fff;font-size:14px;text-align:center;padding:9px 12px}.demo a{color:#e6f5c8;font-weight:700;margin-left:6px}
header{display:flex;justify-content:space-between;align-items:center;padding:18px 20px;max-width:1080px;margin:0 auto}
.logo{font-weight:800;font-size:22px;letter-spacing:-.5px;text-decoration:none}.logo span{color:var(--acc)}
.lg{display:flex;gap:4px}.lg button{border:1px solid var(--c1);background:none;color:var(--c1);border-radius:20px;padding:4px 10px;font:inherit;font-size:13px;cursor:pointer}
.lg button.on{background:var(--c1);color:var(--bg)}
.hero{display:grid;grid-template-columns:1.1fr .9fr;gap:30px;align-items:center;padding:30px 20px 60px;max-width:1080px;margin:0 auto}
.tag{display:inline-block;background:var(--c2);padding:6px 14px;border-radius:30px;font-size:14px;font-weight:600}
h1{font-size:clamp(32px,5vw,54px);line-height:1.1;margin:16px 0;letter-spacing:-1px}.sub{font-size:18px;opacity:.85;max-width:520px}
.btn{display:inline-flex;align-items:center;gap:8px;background:var(--acc);color:#fff;text-decoration:none;font-weight:700;padding:15px 24px;border-radius:14px;margin-top:26px;transition:.2s}
.btn:hover{transform:translateY(-2px);background:var(--c1)}.hero svg{width:100%;max-width:400px;justify-self:center}
section{padding:56px 0}h2{font-size:32px;margin-bottom:24px;letter-spacing:-.5px}
.sv{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:12px}
.sv div{display:flex;justify-content:space-between;gap:12px;background:#fff;border-radius:14px;padding:18px 20px;box-shadow:0 1px 0 rgba(0,0,0,.06)}
.sv b{color:var(--acc);white-space:nowrap}
.why{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:22px}.why div{background:var(--c2);border-radius:14px;padding:18px;font-weight:700}
.ab{font-size:18px;max-width:720px}.alt{background:#fff}
.ct{display:grid;grid-template-columns:1fr 1fr;gap:20px}.ct p{margin-bottom:12px}.ct small{display:block;opacity:.6;font-size:13px}
iframe{width:100%;height:260px;border:0;border-radius:14px}
footer{text-align:center;padding:30px;font-size:14px;opacity:.7}
.chat{position:fixed;right:18px;bottom:18px;background:var(--c1);color:#fff;text-decoration:none;padding:13px 18px;border-radius:30px;font-weight:700;box-shadow:0 6px 20px rgba(0,0,0,.25)}
@media(max-width:760px){.hero{grid-template-columns:1fr}.hero svg{max-width:260px;order:-1}.why,.ct{grid-template-columns:1fr}}"""

def page(key, s):
    data = {l: {**COMMON[l], **s[l]} for l in ("ka", "ru", "en")}
    return f"""<!DOCTYPE html><html lang="ka"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{s['name']} — Botumi</title><meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&family=Noto+Sans+Georgian:wght@400;600;800&display=swap" rel="stylesheet">
<style>:root{{--c1:{s['c1']};--c2:{s['c2']};--acc:{s['acc']};--bg:{s['bg']}}}{CSS}</style></head><body>
<div class="demo"><span data-t="demo"></span><a href="https://wa.me/{WA}" data-t="order"></a></div>
<header><a class="logo" href="#">{s['name'].split()[0]} <span>{s['name'].split()[1]}</span></a>
<div class="lg"><button data-l="ka">GE</button><button data-l="ru">RU</button><button data-l="en">EN</button></div></header>
<div class="hero"><div><span class="tag" data-t="tag"></span><h1 data-t="h"></h1><p class="sub" data-t="sub"></p>
<a class="btn" href="https://wa.me/{WA}" data-t="book"></a></div>{ART[s['art']]}</div>
<section class="alt"><div class="w"><h2 data-t="services"></h2><div class="sv" id="sv"></div></div></section>
<section><div class="w"><h2 data-t="about"></h2><p class="ab" data-t="ab"></p><div class="why" id="why"></div></div></section>
<section class="alt"><div class="w"><h2 data-t="contacts"></h2><div class="ct"><div>
<p><small data-t="addr"></small><span data-t="ad"></span></p><p><small data-t="hours"></small><span data-t="hr"></span></p>
<p><small>WhatsApp</small><a href="https://wa.me/{WA}">+995 557 60 64 95</a></p></div>
<iframe loading="lazy" title="map" src="https://maps.google.com/maps?q=Batumi&z=13&output=embed"></iframe></div></div></section>
<footer>© {s['name']} · made by <a href="https://botumi.arrive.com.ge/">Botumi</a></footer>
<a class="chat" href="../../demo/" data-t="chat"></a>
<script>const D={json.dumps(data, ensure_ascii=False)};
function set(l){{const d=D[l];document.documentElement.lang=l;
document.querySelectorAll('[data-t]').forEach(e=>e.textContent=d[e.dataset.t]);
document.getElementById('sv').innerHTML=d.sv.map(x=>`<div><span>${{x[0]}}</span><b>${{x[1]}}</b></div>`).join('');
document.getElementById('why').innerHTML=d.why.map(x=>`<div>✓ ${{x}}</div>`).join('');
document.querySelectorAll('.lg button').forEach(b=>b.classList.toggle('on',b.dataset.l==l));
try{{localStorage.setItem('lang',l)}}catch(e){{}}}}
document.querySelectorAll('.lg button').forEach(b=>b.onclick=()=>set(b.dataset.l));
let l='ka';try{{l=localStorage.getItem('lang')||(navigator.language||'').slice(0,2)}}catch(e){{}}set(D[l]?l:'ka');</script>
</body></html>"""

def gallery():
    cards = "".join(f'<a class="c" href="{k}/" style="--c1:{s["c1"]};--c2:{s["c2"]};--acc:{s["acc"]}">{ART[s["art"]]}<b>{s["name"]}</b><span>{s["ru"]["tag"]}</span></a>' for k, s in SITES.items())
    return f"""<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Примеры сайтов-визиток — Botumi</title>
<style>*{{box-sizing:border-box;margin:0}}body{{font-family:Inter,system-ui,sans-serif;background:#f4f7f2;color:#00463c;padding:40px 20px}}
.w{{max-width:1000px;margin:0 auto}}h1{{font-size:36px;letter-spacing:-1px}}p{{margin:10px 0 30px;font-size:18px}}
.g{{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px}}
.c{{background:#fff;border-radius:20px;padding:22px;text-decoration:none;color:var(--c1);display:flex;flex-direction:column;gap:6px;transition:.2s}}
.c:hover{{transform:translateY(-4px);box-shadow:0 10px 30px rgba(0,0,0,.1)}}.c svg{{width:100%;max-width:220px;align-self:center}}.c b{{font-size:22px}}
a.back{{color:#00463c;font-weight:700}}.btn{{display:inline-block;background:#00463c;color:#fff;padding:14px 22px;border-radius:14px;text-decoration:none;font-weight:700;margin-top:30px}}</style></head>
<body><div class="w"><a class="back" href="../">← Botumi</a><h1 style="margin-top:20px">Примеры сайтов-визиток</h1>
<p>Одна страница на 3 языках (GE / RU / EN), цены, кнопка WhatsApp, карта и чат-бот. Готово за 2–3 дня.</p>
<div class="g">{cards}</div><a class="btn" href="https://wa.me/{WA}">Заказать сайт в WhatsApp</a></div></body></html>"""

if __name__ == "__main__":
    for k, s in SITES.items():
        os.makedirs(os.path.join(OUT, k), exist_ok=True)
        open(os.path.join(OUT, k, "index.html"), "w").write(page(k, s))
    open(os.path.join(OUT, "index.html"), "w").write(gallery())
    print("ok", list(SITES))
