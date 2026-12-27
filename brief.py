"""Мини-бриф «Подберём бота»: site/brief/ (ka), site/ru/brief/, site/en/brief/. Импортируется из build.py."""
import json

# q: (id, вопрос, мульти-выбор?, варианты); варианты с кодом в [скобках] используются в подсчёте пакета
BRIEF = {
 "ru": dict(
  title="Подберём бота под вашу задачу — Botumi", chip="Мини-бриф 2–3 минуты",
  h1="Подберём бота под вашу задачу",
  lede="Ответьте на несколько вопросов: я пойму, где бот сэкономит вам время и принесёт больше заявок, и предложу пакет и цену.",
  tags=["WhatsApp", "Instagram", "Telegram", "AI"],
  step="Шаг {} из {}", next="Дальше", back="Назад", restart="Начать заново", multi="Можно выбрать несколько",
  qs=[("biz", "🏢 Чем занимается ваш бизнес?", False, ["Салон красоты", "Клиника / стоматология", "Туризм / трансферы", "Апартаменты / отель", "Недвижимость", "Ресторан / доставка", "Ремонт / стройка", "Магазин", "Другое"]),
      ("ch", "💬 Где вам пишут клиенты?", True, ["WhatsApp", "Instagram", "Telegram", "Facebook", "Сайт"]),
      ("job", "🤖 Что должен делать бот?", True, ["Отвечать на вопросы и цены", "[book]Записывать / бронировать", "[book]Считать стоимость", "Собирать заявки", "[book]Напоминать клиентам", "[book]Принимать заказы"]),
      ("vol", "📈 Сколько сообщений в день?", False, ["До 10", "10–50", "50–200", "[ai]Больше 200"]),
      ("lang", "🌍 На каких языках общаться?", True, ["Грузинский", "Русский", "Английский", "Другие"]),
      ("ai", "🧠 Бот должен понимать обычный текст (ИИ)?", False, ["[ai]Да, как живой администратор", "Нет, хватит кнопок", "Не знаю, посоветуйте"]),
      ("site", "🌐 Нужен ли сайт?", False, ["Нет, только бот", "[site]Да, сайт-визитка + бот", "Сайт уже есть"]),
      ("when", "⏱ Когда нужен запуск?", False, ["Как можно скорее", "В этом месяце", "Пока узнаю"])],
  contact_q="📞 Куда прислать пример и цену?", name="Имя", name_ph="Например, Нино", phone="Телефон или Telegram", phone_ph="+995 …",
  done="Готово", res_h="Вам подойдёт пакет", res_note="Точную цену подтвержу после короткого разговора. Первым трём клиентам — скидка 40%.",
  site_add="+ сайт-визитка: посчитаю отдельно", send="Отправить бриф в WhatsApp", tg="или в Telegram",
  intro="Здравствуйте! Бриф на чат-бота:", plan_l="Рекомендованный пакет", name_l="Имя", phone_l="Контакт", pre="Интересует пакет",
  home="← На главную"),
 "en": dict(
  title="Let's find the right bot for you — Botumi", chip="Mini brief · 2–3 minutes",
  h1="Let's find the right bot for your business",
  lede="Answer a few questions: I'll see where a bot saves you time and brings more leads, and suggest a plan and price.",
  tags=["WhatsApp", "Instagram", "Telegram", "AI"],
  step="Step {} of {}", next="Next", back="Back", restart="Start over", multi="You can pick several",
  qs=[("biz", "🏢 What does your business do?", False, ["Beauty salon", "Clinic / dentistry", "Tours / transfers", "Apartments / hotel", "Real estate", "Restaurant / delivery", "Renovation / construction", "Shop", "Other"]),
      ("ch", "💬 Where do customers message you?", True, ["WhatsApp", "Instagram", "Telegram", "Facebook", "Website"]),
      ("job", "🤖 What should the bot do?", True, ["Answer questions and prices", "[book]Take bookings", "[book]Calculate prices", "Collect leads", "[book]Remind customers", "[book]Take orders"]),
      ("vol", "📈 How many messages a day?", False, ["Up to 10", "10–50", "50–200", "[ai]More than 200"]),
      ("lang", "🌍 Which languages?", True, ["Georgian", "Russian", "English", "Others"]),
      ("ai", "🧠 Should the bot understand free text (AI)?", False, ["[ai]Yes, like a real receptionist", "No, buttons are enough", "Not sure, advise me"]),
      ("site", "🌐 Do you need a website?", False, ["No, just the bot", "[site]Yes, one-page site + bot", "I already have one"]),
      ("when", "⏱ When do you want to launch?", False, ["As soon as possible", "This month", "Just exploring"])],
  contact_q="📞 Where should I send a sample and price?", name="Name", name_ph="e.g. Nino", phone="Phone or Telegram", phone_ph="+995 …",
  done="Done", res_h="Your best fit is", res_note="I'll confirm the exact price after a short call. 40% off for the first three clients.",
  site_add="+ one-page website: quoted separately", send="Send the brief on WhatsApp", tg="or on Telegram",
  intro="Hello! Chatbot brief:", plan_l="Suggested plan", name_l="Name", phone_l="Contact", pre="Interested in plan",
  home="← Home"),
 "ka": dict(
  title="შეგირჩევთ ბოტს თქვენი ამოცანისთვის — Botumi", chip="მინი-ბრიფი 2–3 წუთში",
  h1="შეგირჩევთ ბოტს თქვენი ამოცანისთვის",
  lede="უპასუხეთ რამდენიმე კითხვას: გავიგებ, სად დაგიზოგავთ ბოტი დროს და მოგიტანთ მეტ განაცხადს, და შემოგთავაზებთ პაკეტსა და ფასს.",
  tags=["WhatsApp", "Instagram", "Telegram", "AI"],
  step="ნაბიჯი {} / {}", next="შემდეგი", back="უკან", restart="თავიდან", multi="შეგიძლიათ აირჩიოთ რამდენიმე",
  qs=[("biz", "🏢 რით საქმიანობს თქვენი ბიზნესი?", False, ["სილამაზის სალონი", "კლინიკა / სტომატოლოგია", "ტურიზმი / ტრანსფერი", "აპარტამენტები / სასტუმრო", "უძრავი ქონება", "რესტორანი / მიტანა", "რემონტი / მშენებლობა", "მაღაზია", "სხვა"]),
      ("ch", "💬 სად გწერენ მომხმარებლები?", True, ["WhatsApp", "Instagram", "Telegram", "Facebook", "საიტი"]),
      ("job", "🤖 რა უნდა აკეთოს ბოტმა?", True, ["კითხვებსა და ფასებზე პასუხი", "[book]ჩაწერა / ჯავშანი", "[book]ფასის გამოთვლა", "განაცხადების შეგროვება", "[book]შეხსენება მომხმარებლებს", "[book]შეკვეთების მიღება"]),
      ("vol", "📈 რამდენი შეტყობინება დღეში?", False, ["10-მდე", "10–50", "50–200", "[ai]200-ზე მეტი"]),
      ("lang", "🌍 რომელ ენებზე?", True, ["ქართული", "რუსული", "ინგლისური", "სხვა"]),
      ("ai", "🧠 უნდა ესმოდეს ბოტს ჩვეულებრივი ტექსტი (AI)?", False, ["[ai]დიახ, როგორც ნამდვილ ადმინისტრატორს", "არა, ღილაკები საკმარისია", "არ ვიცი, მირჩიეთ"]),
      ("site", "🌐 გჭირდებათ საიტი?", False, ["არა, მხოლოდ ბოტი", "[site]დიახ, საიტი-ვიზიტკა + ბოტი", "საიტი უკვე მაქვს"]),
      ("when", "⏱ როდის გინდათ გაშვება?", False, ["რაც შეიძლება მალე", "ამ თვეში", "ჯერ ვიგებ"])],
  contact_q="📞 სად გამოგიგზავნოთ მაგალითი და ფასი?", name="სახელი", name_ph="მაგ., ნინო", phone="ტელეფონი ან Telegram", phone_ph="+995 …",
  done="მზადაა", res_h="თქვენ მოგერგებათ პაკეტი", res_note="ზუსტ ფასს მოკლე საუბრის შემდეგ დაგიდასტურებთ. პირველ სამ კლიენტს 40% ფასდაკლება.",
  site_add="+ საიტი-ვიზიტკა: ცალკე დავითვლი", send="ბრიფის გაგზავნა WhatsApp-ში", tg="ან Telegram-ში",
  intro="გამარჯობა! ჩატბოტის ბრიფი:", plan_l="რეკომენდებული პაკეტი", name_l="სახელი", phone_l="კონტაქტი", pre="მაინტერესებს პაკეტი",
  home="← მთავარზე"),
}

BCSS = """
*{box-sizing:border-box;min-width:0}
[hidden]{display:none!important}
body{margin:0;min-height:100vh;font:17px/1.55 Inter,"Noto Sans Georgian",system-ui,sans-serif;color:#eef1ff;
background:radial-gradient(800px 600px at 85% 20%,rgba(61,90,254,.28),transparent 60%),radial-gradient(700px 600px at 100% 100%,rgba(34,195,243,.18),transparent 60%),linear-gradient(135deg,#0f1324,#151a2e 60%,#11162a)}
a{color:#9fb4ff}
.w{max-width:1240px;margin:0 auto;padding:28px 24px 60px}
.top{display:flex;justify-content:space-between;align-items:center;gap:12px}
.logo{display:flex;align-items:center;gap:10px;color:#fff;text-decoration:none;font:800 22px Manrope,"Noto Sans Georgian",sans-serif}
.logo svg{width:44px;height:44px}
.top a.h{font-size:15px;text-decoration:none}
.grid{display:grid;grid-template-columns:1fr 1.05fr;gap:56px;align-items:center;margin-top:56px}
.chip{display:inline-block;border:1px solid rgba(120,140,255,.55);background:rgba(61,90,254,.12);border-radius:999px;padding:12px 24px;font-weight:600}
h1{margin:28px 0 20px;font:600 clamp(38px,5vw,68px)/1.04 Manrope,"Noto Sans Georgian",sans-serif;letter-spacing:-.03em;text-wrap:balance}
:lang(ka) h1{font-size:clamp(32px,3.6vw,48px)}
.lede{font-size:19px;color:#c4cae0;max-width:540px;margin:0}
.tags{display:flex;flex-wrap:wrap;gap:10px;margin-top:28px}
.tags span{background:linear-gradient(95deg,#4a5cff,#22c3f3);border-radius:999px;padding:10px 20px;font-weight:700}
.card{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);border-radius:32px;padding:34px;backdrop-filter:blur(18px);box-shadow:0 40px 80px -40px rgba(0,0,0,.7)}
.pg{display:flex;justify-content:space-between;font-size:14px;font-weight:600;color:#b9c0d8}
.bar{height:6px;border-radius:6px;background:rgba(255,255,255,.12);margin:12px 0 26px;overflow:hidden}
.bar i{display:block;height:100%;width:0;background:linear-gradient(90deg,#4a5cff,#22c3f3);transition:width .4s}
.q{background:#fff;color:#12162a;border-radius:22px;padding:22px 26px;font:700 22px/1.3 Manrope,"Noto Sans Georgian",sans-serif}
.hint{font-size:14px;color:#b9c0d8;margin:12px 4px 0}
.opts{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:18px}
.opt{font:inherit;font-weight:600;font-size:16px;text-align:left;color:#eef1ff;background:rgba(10,13,26,.55);border:1px solid rgba(255,255,255,.16);border-radius:16px;padding:15px 18px;cursor:pointer;transition:border-color .2s,background .2s,transform .15s}
.opt:hover{border-color:#7f93ff;transform:translateY(-1px)}
.opt[aria-pressed=true]{background:linear-gradient(95deg,#4a5cff,#2f8bff);border-color:transparent}
.fields{display:flex;flex-direction:column;gap:8px;margin-top:18px}
label{font-weight:600;font-size:15px;margin-top:8px}
input{font:inherit;padding:15px 18px;border-radius:14px;border:1px solid rgba(255,255,255,.18);background:rgba(10,13,26,.55);color:#fff}
input:focus{outline:2px solid #7f93ff}
.nav{display:flex;justify-content:space-between;align-items:center;gap:10px;margin-top:26px;flex-wrap:wrap}
.sm{font:inherit;font-size:14px;color:#d7dcf0;background:none;border:1px solid rgba(255,255,255,.25);border-radius:999px;padding:10px 18px;cursor:pointer}
.sm:hover{border-color:#fff}
.go{font:inherit;font-weight:700;text-transform:uppercase;letter-spacing:.03em;font-size:15px;color:#fff;border:0;border-radius:999px;padding:15px 30px;cursor:pointer;background:linear-gradient(95deg,#4a5cff,#2f8bff 55%,#22c3f3);text-decoration:none;display:inline-flex;justify-content:center}
.go:disabled{opacity:.4;cursor:default}
.res h2{margin:6px 0 4px;font:700 18px Manrope,"Noto Sans Georgian",sans-serif;color:#b9c0d8}
.plan{font:700 40px/1.1 Manrope,"Noto Sans Georgian",sans-serif;margin:6px 0}
.plan span{background:linear-gradient(95deg,#7f93ff,#22c3f3);-webkit-background-clip:text;background-clip:text;color:transparent}
.res ul{margin:14px 0;padding-left:20px;color:#c4cae0}
.res p{color:#c4cae0}
.res .go{width:100%;margin-top:10px}
.tgl{display:block;text-align:center;margin-top:12px}
:focus-visible{outline:3px solid #ff6f59;outline-offset:2px}
@media(max-width:900px){.grid{grid-template-columns:1fr;gap:32px;margin-top:32px}.card{padding:22px}.opts{grid-template-columns:1fr}.q{font-size:19px}}
"""

BJS = r"""
var B=__DATA__,st=0,ans={},N=B.qs.length;
var plan=new URLSearchParams(location.search).get('plan');
var $=function(id){return document.getElementById(id)};
function clean(o){return o.replace(/^\[\w+\]/,'')}
function tag(o){var m=o.match(/^\[(\w+)\]/);return m?m[1]:''}
function render(){
  var total=N+1,pct=Math.round(st/total*100);
  $('pg').textContent=B.step.replace('{}',Math.min(st+1,total)).replace('{}',total);$('pct').textContent=pct+'%';$('bar').style.width=pct+'%';
  var body=$('body');body.innerHTML='';
  if(st<N){var q=B.qs[st],id=q[0],multi=q[2],cur=ans[id]||[];
    $('q').textContent=q[1];$('q').hidden=false;
    if(multi){var h=document.createElement('p');h.className='hint';h.textContent=B.multi;body.appendChild(h)}
    var box=document.createElement('div');box.className='opts';
    q[3].forEach(function(o){var b=document.createElement('button');b.type='button';b.className='opt';b.textContent=clean(o);
      b.setAttribute('aria-pressed',cur.indexOf(o)>=0);
      b.onclick=function(){if(multi){var i=cur.indexOf(o);i>=0?cur.splice(i,1):cur.push(o);ans[id]=cur;b.setAttribute('aria-pressed',cur.indexOf(o)>=0);$('next').disabled=!cur.length}
        else{ans[id]=[o];st++;render()}};box.appendChild(b)});
    body.appendChild(box);
    $('next').hidden=!multi;$('next').disabled=!cur.length;$('next').textContent=B.next;
  } else if(st==N){
    $('q').textContent=B.contact_q;$('q').hidden=false;
    body.innerHTML='<div class="fields"><label for="n">'+B.name+' *</label><input id="n" autocomplete="name" placeholder="'+B.name_ph+'"><label for="p">'+B.phone+' *</label><input id="p" autocomplete="tel" placeholder="'+B.phone_ph+'"></div>';
    var chk=function(){$('next').disabled=!($('n').value.trim()&&$('p').value.trim())};
    $('n').oninput=chk;$('p').oninput=chk;$('n').value=ans.n||'';$('p').value=ans.p||'';chk();
    $('next').hidden=false;$('next').textContent=B.done;
  } else {
    $('q').hidden=true;$('next').hidden=true;$('pct').textContent='100%';$('bar').style.width='100%';$('pg').textContent=B.done;
    var tags=[].concat.apply([],Object.keys(ans).filter(function(k){return Array.isArray(ans[k])}).map(function(k){return ans[k].map(tag)}));
    var ch=(ans.ch||[]).length,p=B.packs[0];
    if(tags.indexOf('ai')>=0)p=B.packs[2];else if(tags.indexOf('book')>=0||ch>1)p=B.packs[1];
    var site=tags.indexOf('site')>=0;
    var lines=[B.intro];B.qs.forEach(function(q){if(ans[q[0]])lines.push(q[1].replace(/^\S+\s/,'')+' '+ans[q[0]].map(clean).join(', '))});
    if(plan)lines.push(B.pre+': '+plan);
    lines.push(B.plan_l+': '+p[0]+' ('+p[1]+')'+(site?' '+B.site_add:''));lines.push(B.name_l+': '+ans.n);lines.push(B.phone_l+': '+ans.p);
    var txt=encodeURIComponent(lines.join('\n')),mob=/Android|iPhone|iPad|iPod/i.test(navigator.userAgent);var url=mob?'https://wa.me/'+B.wa+'?text='+txt:'https://web.whatsapp.com/send?phone='+B.wa+'&text='+txt;
    body.innerHTML='<div class="res"><h2>'+B.res_h+'</h2><div class="plan"><span>'+p[0]+'</span> · '+p[1]+'</div>'+(site?'<p>'+B.site_add+'</p>':'')+
      '<ul>'+p[3].map(function(x){return '<li>'+x+'</li>'}).join('')+'</ul><p>'+B.res_note+'</p>'+
      '<a class="go" target="_blank" rel="noopener" href="'+url+'">'+B.send+'</a><a class="tgl" target="_blank" rel="noopener" href="https://t.me/'+B.tg_user+'">'+B.tg+' @'+B.tg_user+'</a></div>';
  }
  $('back').hidden=st==0;
}
$('next').onclick=function(){if(st==N){ans.n=$('n').value.trim();ans.p=$('p').value.trim()}st++;render()};
$('back').onclick=function(){if(st>0){st--;render()}};
$('restart').onclick=function(){ans={};st=0;render()};
render();
"""


def brief_page(k, T, ROBOT, WA, TG, up, e):
    b = dict(BRIEF[k])
    d = T[k]
    data = dict(b, packs=[[n, pr, tm, items[:4]] for n, pr, tm, items in d["packs"]], wa=WA, tg_user=TG)
    canon = "https://botumi.arrive.com.ge/" + ("" if k == "ka" else k + "/") + "brief/"
    tags = "".join(f"<span>{e(x)}</span>" for x in b["tags"])
    js = BJS.replace("__DATA__", json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))
    return f"""<!DOCTYPE html>
<html lang="{d['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(b['title'])}</title>
<meta name="description" content="{e(b['lede'])}">
<meta name="theme-color" content="#0f1324">
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="canonical" href="{canon}"><meta property="og:image" content="https://botumi.arrive.com.ge/og.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@600;700;800&family=Inter:wght@400;600;700&family=Noto+Sans+Georgian:wght@400;600;700&display=swap" rel="stylesheet">
<style>{BCSS}</style>
</head>
<body>
<div class="w">
<div class="top"><a class="logo" href="{up}"><svg viewBox="160 70 400 400" aria-hidden="true">{ROBOT}</svg>Botumi</a><a class="h" href="{up}">{e(b['home'])}</a></div>
<div class="grid">
<div><span class="chip">{e(b['chip'])}</span><h1>{e(b['h1'])}</h1><p class="lede">{e(b['lede'])}</p><div class="tags">{tags}</div></div>
<div class="card" aria-live="polite">
<div class="pg"><span id="pg"></span><span id="pct">0%</span></div><div class="bar"><i id="bar"></i></div>
<div class="q" id="q"></div><div id="body"></div>
<div class="nav"><div><button class="sm" id="back" type="button">← {e(b['back'])}</button></div><div style="display:flex;gap:10px;align-items:center"><button class="sm" id="restart" type="button">{e(b['restart'])}</button><button class="go" id="next" type="button">{e(b['next'])}</button></div></div>
</div>
</div>
</div>
<script>{js}</script>
</body>
</html>
"""
